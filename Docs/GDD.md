# Game Design Document (GDD)

This document defines the thesis prototype: a narrative game whose relationship system is built around **repair** (rupture, interpretation, trajectory, and persistent outcomes) rather than approval or affection meters. The design aims at **meaningful (eudaimonic) play**—reflection, consequence, and emotionally complex engagement—while remaining **authorable at thesis scale** through bounded variation, state-aware content, and foldback structures.

## Overview

- **Title:** What We Left There  
- **Genre:** Narrative / relationship-focused (Ren'Py).  
- **Release targets:** Windows and Web via Ren'Py/itch.io.
- **Release version:** 1.0.
- **Source of truth:** The current Ren'Py scripts under `game/Scripts/` and `game/script.rpy`. Earlier outline documents are secondary references only.

The game uses a **mostly linear macro-structure** with **stateful relational variation** at the scene, dialogue, and affordance level. Relationships are modeled as trajectories that can stabilize into renewed trust, cautious trust, functional cooperation without intimacy, distance, or termination—not only “repaired” or “failed.” The system resists optimization: the player cannot reliably solve for a single “best” relationship outcome via obvious right answers or meter farming.

## Core pillars

1. **Repair over approval** — Relationship change is driven by rupture type, repair strategy, interpretation, and proof-of-change over time, not by accumulating approval or picking the correct dialogue option.
2. **Interpretation over right answers** — Actions do not have fixed relational effects. Their impact depends on voluntariness, perceived accountability, congruence with prior behavior, and shared reality; the same action can land differently across context and history.
3. **Non-restorative outcomes are valid** — Cautious trust, functional cooperation without intimacy, distance, and (where scope allows) termination are coherent, meaningful endpoints, not failed progress bars.
4. **Authorable stateful variation** — Depth comes from keyed variants, scene families, foldback, and state-aware content—not from combinatorial branch explosion. The system compresses runtime situations into interpretation tags and relational states so content remains manageable.

## Features

- **Relationship state model** — Five axes (trust/safety, warmth/affection, boundary respect, motive intelligibility, shared reality); persistent outcome states; rupture and repair history; process modes (e.g. co-reflection, co-avoidance).
- **Rupture and repair taxonomy** — Closed sets of rupture types and repair strategies (including care/maintenance labor); mapping from game events to categories; interpretation-mediated effects.
- **Interpretation layer** — Bounded tags (voluntariness, accountability, impression management, congruence with prior behavior, shared-reality change) so the same action can be read differently by character and history.
- **Repair affordances and response resolution** — Which repair actions are available; response selection by tags and state (cascade: character → archetype → generic); no visible approval meter or “right answer” feedback.
- **Narrative gating and scene variants** — Scene/quest availability and variant selection keyed by relationship state, outcome, and process mode; reconverging spine with stateful texture.
- **Scope constraints** — One or two central relationships; mostly linear structure; bounded interpretive tags; persistent outcomes; scene families that reconverge. No social-sim sprawl.

## Current release implementation

The release build is a complete Ren'Py narrative prototype centered on Jack Covier and Iria Rodriguez in the four days after the transport crash and Mira Santos's disappearance. The current playable sequence is:

1. `PrologueM1.rpy` — crash, triage, and the breach rupture.
2. `Day1Morning.rpy` — Jack and Asuka; Jack's posture is set for the briefing.
3. `Day1Briefing.rpy` — Jack, Iria, and Director Vale establish the preliminary record.
4. `Day2Callback.rpy` and `Day2Interstitial.rpy` — Raven scene and one repair attempt path: truth, care, boundary, or silence.
5. `Day3Evening.rpy` — Yuki strategy scene; Jack decides what he believes and how he will enter the hearing.
6. `Day4Hearing.rpy` — formal conduct review with Director Vale and route safety officers; the public record determines institutional and relational consequences.
7. `Endings.rpy` — renewed trust, cautious trust, functional cooperation, or distance, with Mira unresolved and the search continuing.
8. `Credits.rpy` — scrolling closing credits with the end credits music cue.

### Implemented story flow

```text
START
  |
  v
Prologue crash -> breach response (calm / order / plead / move)
  |
  v
Day 1 Morning posture -> Day 1 Briefing framing
  |
  v
Day 2 path: truth / care / boundary / silence
  |
  v
Day 3 strategy: right / wrong / uncertain + hearing approach
  |
  v
Day 4 Hearing
  |-- CP1: defend / reasoned defend / uncertain / minimum
  |-- Judgment of Iria: violation / split / endorse / decline
  |-- Amendment or closing revision when applicable
  v
Outcome scoring + record cap
  |-- renewed_trust
  |-- cautious_trust
  |-- functional_cooperation
  `-- distance
```

### Implemented outcome logic

The final outcome is resolved from the relationship axes through `RelationshipRuntimeCompat.rpy` and `RelationshipOutcomeLogic.py`. The hearing adds a public-record cap: renewed trust requires Jack to put Iria's reasoning on record through a split judgment or a coherent endorsement. If the axes would otherwise produce renewed trust but the public record leaves Iria's reasoning unsupported, the ending resolves to cautious trust instead.

The four release endings are all valid outcomes:

- **Renewed trust** — Public acknowledgment plus sufficient relational repair.
- **Cautious trust** — Some repair holds, but not enough to restore full confidence.
- **Functional cooperation** — Jack and Iria can work together without restored closeness.
- **Distance** — The rupture stabilizes into separation, usually through illegibility, inconsistency, or hard relational damage.

## Mechanics Required by the Prototype GDD Framework

This section identifies how the repair-centered framework (thesis draft, `RelationshipRepairSystemSpecs.md`) is implemented in this project. The prototype is a mostly linear narrative with stateful relational variation; mechanics support interpretation, trajectory, and non-restorative outcomes without a single approval meter.

### Implementation rule (Ren'Py-native, minimal additions)

Use Ren'Py-native labels, menus, conditions, variables, and save behavior wherever possible. Add small Python helpers only where native script becomes repetitive or unclear. Build new subsystems only when neither native Ren'Py flow nor a modest extension can support the required thesis mechanic without distortion.

This aligns with the minimal-edits standard already established for the Ren'Py setup: the thesis justifies persistent state, interpretation, process sensitivity, and foldback authoring, but the GDD should not spin these into a miniature middleware stack. Prefer native Ren'Py flow plus a small Python layer.

### Implementation in three buckets

#### 1. Ren'Py-native (no bespoke “systems” in MVP)

Dialogue presentation, menu choices, conditional gating, scene availability, foldback structure, ending texture, and save/load are **native Ren'Py behavior** with light helper code where needed. They do not require separate heavyweight systems:

- **Dialogue and menus** — Labels, `menu`, `if`/`elif` on relationship state or flags. Source of player choices and display of NPC lines.
- **Scene availability and variant selection** — `if` conditions on outcome state, state-vector bands, or process mode; `jump`/`call` to the appropriate label or branch. Scene families are authored as label trees with conditional jumps, not a dedicated “Narrative Gate Evaluator” subsystem.
- **Save/load** — Ren'Py’s built-in save/load; persist relationship state (e.g. a Python object or dict registered for persistence) so it is included in save data. No custom “Save/Load and Compression” system required for MVP; standard persistence plus a small amount of state is sufficient.

The thesis requires conditional gating, foldback, and stateful variation; Ren'Py’s labels, variables, and control flow deliver that without a separate game/narrative interface or scene/variant “system” in name.

#### 2. Small extensions of native behavior (minimal Python layer)

These are **modest extensions**, not standalone middleware:

- **Relationship state** — A single relationship state object or dictionary per tracked relationship: state vector (trust, warmth, boundary_respect, motive_intelligibility, shared_reality), current **stable outcome** (see taxonomy below), optional process mode and a small recent-history window. Updated when rupture or repair is applied; read by labels and menus for conditions. No “Relationship State Machine” as a separate heavyweight system—just a clear data shape and a few update/query helpers.
- **Event classification** — A small set of Python helpers that map a game event (e.g. choice id, label name, or flag) to a rupture or repair category and base severity/quality. Closed categorical set (see taxonomy). Used when the player takes an action that the script needs to interpret; output feeds into interpretation.
- **Interpretation** — A small set of Python helpers that take rupture/repair category + context (and optionally character profile, recent history) and return effective magnitude and interpretation tags. Tag families: voluntariness, perceived accountability (vs impression management), congruence with prior behavior, shared-reality increase/decrease. The thesis asks for **authored mediation**, not a black-box psychology simulator; a bounded resolver function is enough.
- **Profile/archetype table** — A compact table (e.g. dict or small module) of character (or archetype) interpretation tendencies: attribution style, axis weights, rupture sensitivities, repair receptivities. Used by the interpretation helpers. No separate “Character Profile Store” as a named system; just data that the helpers read.
- **Response resolver** — A single function (or small set) that, given interpretation result, outcome state, process mode, and character id, returns which dialogue variant or tone to use. Can implement a simple cascade (character+tag → archetype+tag → generic → fallback). Dialogue is still authored in Ren'Py script; the resolver picks the label or variant key, and script branches on it.

Together, these give the interpretive loop the thesis requires without a cathedral of abstractions.

#### 3. Deferred unless proven necessary (not first-pass MVP)

The following are **not** required for the MVP conditions (repair-not-approval, interpretation in the loop, non-restorative outcomes, multi-axis state, indirect feedback, bounded scope, authorability):

- **History compression** — Aggregating older history into counts or follow-through scores. Defer until persistence or authoring demands it.
- **Scenario simulators, timeline visualizers, interpretation trace viewers** — Valuable for a larger project or deep tuning; not day-one requirements for a thesis prototype.
- **Separate “content/archetype registry” as a named system** — Archetype and response data can live in a compact table or module used by the resolver; no need to formalize as a standalone registry for MVP.
- **Dedicated “Process Mode Tracker” or “History and Pattern Tracker” as separate subsystems** — Process mode and recent history can be fields on the relationship state object and updated by the same small helpers that apply rupture/repair effects. Add dedicated trackers only if native flow plus state object proves insufficient.

### Design taxonomy (enums and outcome bands)

Naming follows project conventions: **PascalCase for script files** (e.g. `RelationshipState.rpy`), **snake_case for labels and Python** (see `.cursor/rules/renpy-standards.mdc`). Enumerations and data shapes below are the closed sets the implementation uses.

#### Rupture types

- **RuptureType (MVP minimum per thesis):** misunderstanding, boundary_violation, neglect, value_conflict. **Optional if scope allows:** betrayal.
- **Disrespect:** For a Ren'Py MVP under minimal additions, consider treating **disrespect** as a **severity or context modifier** attached to other rupture types (e.g. boundary_violation + disrespect, neglect + disrespect) rather than a sixth full rupture family. That keeps the authored matrix smaller; promote to its own family only if content demands it.

#### Repair strategies

- **RepairStrategy:** accountable_apology, truth_disclosure, changed_behavior, boundary_renegotiation, time_space, mediation, **care_maintenance_labor**. **Restitution** is **optional / case-dependent** per thesis (fiction-dependent; not mandatory in every case). Include in the enum only where the story supports it; do not harden into “every rupture supports every affordance.” Differentiated meaning and conditional success matter more than exhaustive symmetry.

#### Stable outcomes vs runtime condition bands

The thesis’s **stable outcome states** (persistent endpoints) are: **renewed_trust**, **cautious_trust** (probation), **functional_cooperation** (without restored intimacy), **distance** (limited contact), and **termination** (if scope supports it). These are what gates and ending texture should key on.

**Healthy** and **strained** are useful as **runtime condition bands** (transient or non-terminal states), not as the same kind of persistent endpoint as cautious trust or distance. In the implementation, keep them distinct: e.g. an `OutcomeState` enum for stable outcomes only, and separate state-vector bands or condition labels (e.g. “healthy band,” “strained band”) for mid-flow logic. That avoids muddying “reconciled” vs “cautious” vs “distant” as endpoints.

#### Process mode and interpretation tags

- **ProcessMode:** normal, co_reflection, co_brooding, co_avoidance, unilateral_processing, guarded_functionality. Can be a field on the relationship state; no separate tracker required for MVP unless needed.
- **InterpretationTag** — Implementation-critical families: **voluntariness**, **perceived_accountability** (vs impression_management), **congruence_with_prior_behavior**, **shared_reality_increase** / **shared_reality_decrease**. Broader vocabulary for response resolution: sincerity/effort (genuine, words_are_cheap, costly_signal), attribution/risk (situational, who_they_are, confirms_suspicion), pattern (first_time, pattern_forming, clear_pattern, broke_pattern), timing, understanding, context. Keep bounded and stable.

State vector axes: **trust**, **warmth**, **boundary_respect**, **motive_intelligibility**, **shared_reality** (five axes per thesis revision).

### How the pieces fit together

- **Ren'Py script** (labels, menus, `if` on state) drives flow and presents choices; when the player takes an action that affects a relationship, script calls the **event classification** helper, then the **interpretation** helper (which may read **profile/archetype** data and recent state).
- **Interpretation** output is applied to the **relationship state object** (update state vector, outcome, optional process mode and recent window). No separate “State Machine” process—just update functions that keep the state object consistent.
- **Response resolver** is called when dialogue or tone must vary by state; it returns a key or label, and script branches accordingly. **Scene and variant selection** are conditional jumps in script based on outcome state and state bands, not a separate evaluator service.
- **Save/load** includes the relationship state object via Ren'Py’s persistence; no custom compression layer required for MVP.

### Feedback policy (how the player perceives change)

The prototype must **not** expose visible approval meters, affection percentages, or explicit “right answer” feedback. Relationship change is communicated **indirectly** so the system does not become an optimizer’s playground. Permitted channels:

- **Dialogue tone** — Warmth, caution, flatness, coldness, hesitation.
- **Willingness to cooperate** — Availability of help, disclosure, or joint action.
- **Scene availability** — Which scenes or beats are offered or blocked by relationship state.
- **Silence and friction** — Refusal to engage, clipped responses, tension.
- **Ending texture** — How the relationship is framed in conclusions (renewed closeness, cautious coexistence, distance, etc.).

Limited explicit feedback may be used only where needed for legibility (e.g. that something “changed”), and must indicate **changed relational conditions** rather than numerical gain. The thesis is explicit: once the player can clearly optimize for affection or approval, the repair framework collapses into performance.

### Scope and authoring constraints

The prototype is deliberately bounded to stay buildable and to avoid social-sim sprawl. These are **design constraints**, not suggestions:

- **Relationship count** — One or two central relationships. Depth over breadth.
- **Macro-structure** — Mostly linear. Shared major beats; reconverging chapter structure; variation at scene, dialogue, and affordance level.
- **Interpretive layer** — Bounded tag set. Authors write against tags and state bands, not the full combinatorial space.
- **Outcomes** — Persistent, stable outcome states (renewed trust, cautious trust, functional cooperation, distance, termination where supported). No “in progress” sprawl; outcomes are coherent endpoints.
- **Content structure** — Scene families and keyed variants that **reconverge**. One spine beat → small set of variants keyed by state/outcome/process mode, not unique branches per combination.

### Validation and instrumentation (thesis-bound success criteria)

After implementation, success is judged by whether the **system** produces legible repair trajectories and supports **reflective engagement**, not by whether one route is “best.” The thesis specifies:

**Evaluation dimensions**

- Players can **distinguish repair attempts from repair outcomes** (attempts are actions; outcomes are stable relational states).
- **Non-restorative endings** (cautious trust, functional cooperation, distance) feel **legible and meaningful**, not arbitrary or punitive.
- **Interpretation** makes choices less obviously optimizable (no single clear “right” path).
- **Authored content** remains manageable (authorability sustained).

**Instrumentation**

- **Self-report** — Qualitative player feedback on reflection, consequence, and meaning.
- **Trace data** — Rupture events, repair attempts, state transitions, reversals, outcome stability over time. Used to check that trajectories are coherent and that the system behaves as designed.

---

## MVP (minimum viable prototype)

### Conceptual: conditions that must hold at minimum

For the prototype to count as addressing the thesis and framework, the following must be true at minimum:

- **Repair, not approval** — Relationship change is driven by rupture type, repair strategy, and interpretation (or equivalent mediation), not by a single approval or affection meter that the player can fill.
- **Interpretation in the loop** — At least one layer mediates between player action and relational effect (e.g. tags, character priors, or history) so that the same action can land differently in different contexts.
- **Non-restorative outcomes exist and are legible** — At least one stable outcome other than “fully reconciled” (e.g. cautious trust, functional cooperation, or distance) is reachable and presented as a coherent endpoint, not a failure.
- **Multi-axis state** — Relationship state is represented by more than one axis (e.g. trust and warmth, or the full five axes); no single composite score is the sole driver of narrative or gating.
- **Feedback policy** — The player does not see an explicit approval/affection meter or “right answer” signal; change is communicated through tone, availability, or outcome texture.
- **Bounded scope** — At least one central relationship is modeled in depth; the experience is mostly linear with stateful variation, not an open social sim.
- **Authorability** — Content is structured so that authors write against a bounded set of states/tags/variants (e.g. scene families, keyed variants, or fallbacks), not against unbounded branching.

If any of these conditions fail, the prototype no longer minimally satisfies the thesis and framework.

### Mechanical MVP

The release build satisfies the mechanical MVP through the current Ren'Py implementation:

- **Playable spine:** `game/script.rpy` calls the full game in order from prologue through credits.
- **Central relationship:** Jack/Iria is tracked through five axes: trust, warmth, boundary_respect, motive_intelligibility, and shared_reality.
- **Stateful choice memory:** Key choices set stable flags across the full route: prologue tone/action/rupture, Day 1 briefing framing and subchoices, Day 2 repair path, Day 3 self-assessment/hearing approach, and Day 4 hearing record.
- **Interpretive effects:** `RelationshipRuntimeCompat.rpy` applies branch-specific axis changes and interprets choices by context rather than by universal approval values.
- **Outcome resolution:** `RelationshipOutcomeLogic.py` scores the final axis state into renewed_trust, cautious_trust, functional_cooperation, or distance; `Endings.rpy` applies the public-record cap.
- **Indirect feedback:** The player sees no visible approval meter. Relationship state is expressed through dialogue, access, institutional consequences, and final scene texture.
- **Release credits:** `Credits.rpy` provides a timed scrolling credit roll over `audio/end_credits.ogg`.
- **Release documentation:** `Docs/What_We_Left_There_Master_Script_Updated.docx` is regenerated from the Ren'Py scripts and includes a general story-flow chart from `Docs/BranchMap.md`.

---

## References

- Design and system details: see `RelationshipRepairSystemSpecs.md` and the thesis draft (`ThesisDraft.md`) where applicable.
