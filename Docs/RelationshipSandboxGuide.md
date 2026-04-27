## Relationship Sandbox & Relationship State – Scripting Guide

This guide explains how to **use and extend** the relationship-state system and the **relationship sandbox** in this Ren’Py project.

It is written for:

- **Writers/designers** who want to test “what if” relationship scenarios.
- **Scripters** who want to hook story beats into the relationship model.

The goal is to keep things **interpretable, authorable, and thesis-aligned**: repair is not a bar you fill; it is a trajectory shaped by rupture, repair attempts, constraints, and follow-through over time.

---

## 1. High-level concept: what the system does

- Each important relationship (e.g. `alex`) has a **RelationshipState** object:
  - Axes: `trust`, `warmth`, `boundary_respect`, `motive_intelligibility`, `shared_reality`.
  - Stable **outcome_state**: `renewed_trust`, `cautious_trust`, `functional_cooperation`, `distance`, `termination` (if supported).
  - **Process mode**: how they are currently “doing the relationship” (e.g. `normal`, `co_reflection`, `co_avoidance`).
  - **Scars / constraints**: caps (`trust_cap`, `warmth_cap`), `locked_outcomes`, `hard_break_flags`, `active_boundaries`, `scar_tags`.
  - **Temporal / follow-through**: `probation_until`, `consistency_streaks`, `unresolved_ruptures`, `repair_attempts_since_last_rupture`, `days_since_last_boundary_violation`, `proof_of_change_score`.
  - **Recent events**: a small window of recent rupture/repair events with tags and deltas.

Key principles:

- **Per-playthrough only** – state lives in `default` store variables and is saved/loaded with the slot. No cross-run bleed unless intentionally added later.
- **Interpretation-first** – content calls `interpret_action(...)`, not “add +10 trust.”
- **Scars and time matter** – some damage permanently caps or redirects what “repair” can mean; follow-through over time is part of the model.

---

## 2. Files involved

- `game/Scripts/RelationshipState.rpy`
  - Defines `RelationshipState`, `OutcomeState`, `ProcessMode`.
  - Holds the runtime container: `default relationships = {}`.
  - Provides helpers like `get_relationship_state(rel_id)`, `is_outcome(rel_id, outcome)`, `has_unresolved_ruptures(rel_id)`.

- `game/Scripts/RelationshipProfiles.rpy`
  - Defines `RelationshipProfile` archetypes and per-character profiles.
  - Helper: `get_relationship_profile(character_id)` for interpretation helpers.

- `game/Scripts/RelationshipEventClassification.rpy`
  - Defines `EventClassification` and `classify_event(...)` to map `action_id` + tags into rupture or repair categories with base severity/quality.

- `game/Scripts/RelationshipResponseResolver.rpy`
  - Defines `resolve_response_key(rel_id, last_event_tags)` which returns a label key based on the latest event tags and the relationship condition band.

- `game/Scripts/RelationshipTraceLogging.rpy`
  - Optional trace utilities: `log_relationship_event(...)`, `get_trace_events()`, `clear_trace_events()` for debugging trajectories.

- `game/Scripts/RelationshipOutcomeRules.rpy`
  - Functions:
    - `resolve_outcome_state(rel_id)` – updates `outcome_state` based on axes, caps, scars, and constraints.
    - `recompute_relational_condition(rel_id)` – derives a simple `condition_band` (e.g. healthy/strained/mixed) from the richer state.

- `game/Scripts/RelationshipInterpretationAPI.rpy`
  - Script-facing entry:
    - `interpret_action(rel_id, action_id, action_tags=None, context_tags=None)`
  - Internal helpers:
    - `_classify_and_interpret_action(...)` – where you author how a particular action is read.
    - `_apply_effect(...)` – applies resolved deltas, scars, and temporal updates; maintains `recent_events`.

- `game/script.rpy`
  - Adds a dev menu at start:
    - `"Prologue (M1)"` – calls `label prologue_m1` (skimmer crash prologue), then returns to the start menu.
    - `"Play intro"` – runs the short sample intro.
    - `"Relationship sandbox"` – jumps to `label relationship_sandbox` for mechanic testing.

- `game/Scripts/PrologueDefinitions.rpy` / `game/Scripts/PrologueM1.rpy`
  - Prologue characters, placeholder art/audio wiring, and the `prologue_m1` label.

---

## 3. Using the relationship sandbox (for testing)

### 3.1. Entering the sandbox

Run the game. On the very first screen:

- Choose **“Relationship sandbox”** from the menu.

This jumps to:

- `label relationship_sandbox:` (in `game/script.rpy`)
  - Sets `_sandbox_rel_id = "alex"`.
  - Gets the current state: `state = get_relationship_state(_sandbox_rel_id)`.
  - Enters `label relationship_sandbox_menu:` which:
    - Shows a summary of the relationship axes and outcome.
    - Presents a menu of test actions.

You can return to this label any time (e.g. by a debug jump) to experiment.

### 3.2. What you see

Per loop, the sandbox displays something like:

- Axes – trust / warmth / boundary / motive / shared.
- Outcome and `condition_band`.
- Caps (trust_cap, warmth_cap).
- Counts for unresolved ruptures and proof-of-change score.

This is the “dashboard” for seeing how a choice sequence is shaping the relationship.

### 3.3. Built-in sandbox actions

The current sandbox offers several test actions (menu items):

- **Apply mild supportive action**
  - Calls:
    - `interpret_action("alex", "supportive_check_in", action_tags=["care_maintenance"], context_tags=["low_stakes"])`
  - Intended to model a small supportive / care labor moment.

- **Apply boundary violation**
  - Calls:
    - `interpret_action("alex", "boundary_violation", action_tags=["rupture_boundary"], context_tags=["high_impact"])`
  - Intended to model a significant boundary rupture.

- **Mark repair attempt**
  - Calls:
    - `interpret_action("alex", "accountable_apology", action_tags=["repair_accountable_apology"], context_tags=["after_boundary_break"])`
  - A classic “accountable apology after harm” pattern.

- **Reset relationship**
  - Replaces the state with a fresh `RelationshipState("alex")`.
  - Lets you start a new scenario without reloading the whole game.

- **Exit sandbox**
  - Returns to Ren’Py’s default behavior (end of label / main menu).

Each selection:

- Runs `interpret_action(...)`.
- Re-fetches state from `get_relationship_state(...)`.
- Loops back to show updated values.

Use this to test:

- Sequences of rupture → attempted repair → follow-through.
- Whether caps and scars are behaving as expected.
- How outcome_state and condition_band move (or **refuse** to move).

---

## 4. How to hook story choices into the system

### 4.1. The main function you’ll call

From normal Ren’Py story labels, **you almost always want**:

```renpy
$ interpret_action("alex", "some_action_id", action_tags=[...], context_tags=[...])
```

- **`rel_id`** (e.g. `"alex"`) – which relationship this affects.
- **`action_id`** – a short, stable identifier for this choice/event (e.g. `"forgot_birthday"`, `"stayed_with_them_in_hospital"`).
- **`action_tags`** – what *type* of thing this is, in terms of rupture/repair taxonomy or behavior (e.g. `"rupture_boundary"`, `"repair_accountable_apology"`, `"care_maintenance_labor"`).
- **`context_tags`** – how/when it happens, or what else is true (e.g. `"after_previous_breach"`, `"low_stakes"`, `"high_cost"`, `"public"`, `"pattern_forming"`).

You **do not** directly tweak `state.trust`, `state.warmth`, etc. The interpretation layer is where this event is turned into deltas, scars, and temporal updates.

### 4.2. Typical pattern in a label

```renpy
menu:
    "Stay late to help them fix the problem (quiet, unadvertised help).":
        "You stay and work through it together."
        $ interpret_action("alex", "quiet_support_session",
                           action_tags=["care_maintenance"],
                           context_tags=["low_visibility", "high_effort"])

    "Send a short, low-effort apology text and go home.":
        "You send a quick message and leave."
        $ interpret_action("alex", "low_effort_apology",
                           action_tags=["repair_attempt"],
                           context_tags=["low_effort", "impression_management"])
```

After that call:

- The state is updated internally (axes within caps, scars, temporal trackers).
- `resolve_outcome_state` and `recompute_relational_condition` are called.
- You can then gate content using helpers:

```renpy
$ alex_state = get_relationship_state("alex")

if is_outcome("alex", OutcomeState.RENEWED_TRUST):
    "They lean in, trusting you again."
elif is_outcome("alex", OutcomeState.CAUTIOUS_TRUST):
    "They nod, but there's a watchful distance in their eyes."
elif is_outcome("alex", OutcomeState.DISTANCE):
    "They keep the conversation short and excuse themselves early."
```

---

## 5. Authoring interpretation: where meaning happens

Inside `RelationshipInterpretationAPI.rpy` is a function:

```python
def _classify_and_interpret_action(state, action_id, action_tags, context_tags):
    deltas = {}
    tags = []
    scar_updates = {}
    temporal_updates = {}
    unresolved_rupture_change = None

    return {
        "deltas": deltas,
        "tags": tags,
        "scar_updates": scar_updates,
        "temporal_updates": temporal_updates,
        "unresolved_rupture_change": unresolved_rupture_change,
    }
```

This is your **authoring hook** for:

- Mapping `action_id` + tags into:
  - Axis deltas (`deltas["trust"] = ...`, etc.)
  - Interpretation tags (e.g. `["words_are_cheap"]`, `["costly_signal"]`).
  - Scar updates (e.g. add `no_renewed_trust`, lower `trust_cap`, set `active_boundaries`).
  - Temporal updates (e.g. increment streaks, reset days since boundary violation, adjust probation).
  - Marking unresolved ruptures as added/cleared.

Conceptually:

- **Same category, different landing** – two events might both be “apology,” but one is high-cost, congruent with prior care, and lands as credible repair; the other is late, low-effort, and reads as impression management.
- You encode those differences here, not by sprinkling random +/− numbers in scripts.

For early development:

- Keep this function simple but **explicitly authored**.
- Prefer short, named rules:
  - “If `action_tags` includes `rupture_boundary` and context is `high_impact`, do X.”
  - “If this is the first major rupture vs. part of a clear pattern, do Y.”

---

## 6. Outcome and condition: how to read the relationship

You rarely call outcome/condition functions directly; they are already called from `interpret_action`. Instead, you typically **read**:

- **Outcome:**

```renpy
if is_outcome("alex", OutcomeState.CAUTIOUS_TRUST):
    # Gate a probation-flavored scene
```

- **Condition band:**

```renpy
$ alex_state = get_relationship_state("alex")
if alex_state.condition_band == "healthy":
    # Use warmer variant
elif alex_state.condition_band == "strained":
    # Use colder / tense variant
```

Design notes:

- Outcome is a **stable** endpoint (e.g. `renewed_trust`, `distance`).
- `condition_band` is a **short-hand for runtime feel** (healthy/strained/mixed).
- Under the hood, both are derived from axes, scars, caps, history, and (eventually) interpretation tags and temporal trackers.

---

## 7. How to extend the sandbox for your own experiments

You can add your own options to `label relationship_sandbox_menu` in `game/script.rpy`.

Example: add a “big betrayal” scenario:

```renpy
    menu:
        "Apply mild supportive action":
            # existing code...

        "Apply major betrayal (test hard cap + distance)":
            $ interpret_action(_sandbox_rel_id, "major_betrayal",
                               action_tags=["rupture_betrayal"],
                               context_tags=["high_impact", "public", "pattern_forming"])
            $ state = get_relationship_state(_sandbox_rel_id)
            jump relationship_sandbox_menu
```

Then, in `_classify_and_interpret_action`, author what “major_betrayal” means:

```python
if action_id == "major_betrayal":
    deltas["trust"] = -0.6
    deltas["warmth"] = -0.5
    scar_updates["trust_cap"] = 0.5
    scar_updates.setdefault("hard_break_flags", set()).add("no_renewed_trust")
    unresolved_rupture_change = "add"
```

Now you can:

- Trigger this repeatedly in the sandbox.
- Watch axes, caps, outcome, and unresolved_ruptures change.
- Confirm that renewed_trust is no longer reachable once the scar is applied.

---

## 8. Practical tips and constraints

- **Do not use `persistent`** for relationship state unless you are intentionally adding meta-layer behavior (e.g. “they remember previous runs”). For this thesis prototype, relationship state should be **per playthrough**.
- **Keep tags bounded.** Interpretation tags should be a **small, well-defined vocabulary**, not a grab-bag of one-off flags. Long-lived meaning belongs in scars, caps, and history.
- **Use the sandbox as a microscope.** Before writing a big story sequence, try a small version in the sandbox:
  - Simulate the rupture/repair pattern.
  - Check whether the outcome / condition feel right.
  - Adjust interpretation rules *before* pouring prose over them.
- **Treat non-restorative outcomes as valid.** `cautious_trust`, `functional_cooperation`, and `distance` are not “failure states” to be patched over; they are intended endpoints.

If you stay within these constraints, the relationship system remains explainable, tunable, and consistent with the thesis: **repair is a trajectory, not a hidden approval bar in disguise.**

