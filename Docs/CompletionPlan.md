# What We Left There — Completion Plan

## Scope and constraints

- **Deadline:** ~2 weeks from 2026-04-14
- **Route:** Jack only (Iria route deferred)
- **Outputs:** Revised master script sections + playable .rpy files, produced in parallel
- **System:** All story choices wired to the existing relationship system via `interpret_action`
- **Endings:** Four stable outcomes reachable: renewed_trust, cautious_trust, functional_cooperation, distance
- **Art:** Placeholder sprites/BGs continue (no art pipeline dependency)

## What the thesis needs the prototype to demonstrate

These are the GDD's MVP conditions. Every decision below is measured against them:

1. **Repair, not approval** — no affection meter; change driven by rupture type, repair strategy, interpretation
2. **Interpretation in the loop** — same action lands differently by context, history, and profile
3. **Non-restorative outcomes exist and are legible** — cautious_trust, functional_cooperation, distance are valid endings
4. **Multi-axis state** — five axes driving narrative gating, not a single score
5. **Indirect feedback only** — change communicated through tone, willingness, scene availability, ending texture
6. **Bounded scope** — one relationship in depth, mostly linear, stateful variation
7. **Authorability** — content organized by tags, state bands, fallbacks — not combinatorial explosion

---

## Dramatic structure: 5 acts compressed from the 6-day storyboard

The master script currently covers the Prologue through Day 3. The storyboard packet (S1–S12) lays out a 6-day arc. For thesis scope and a 2-week build, the story compresses to **5 acts** that hit every structural beat in the storyboard while cutting Days 5-6 into a single final act.

| Act | In-game time | Storyboard scenes | Status | What it does for the thesis |
|-----|-------------|-------------------|--------|----------------------------|
| **Prologue** | Evening, Day 0 | S1 (crash/rupture) | .rpy exists (PrologueM1.rpy) — needs system wiring | Establishes the rupture. Seeds all five axes. |
| **Act 1** | Day 1 | S2 (briefing collision), plus morning framing with Asuka | Master script exists — needs revision + .rpy conversion | First interpretation pass. Player characterizes Jack's reading of Iria. |
| **Act 2** | Day 2 | S3/S4 (interstitials), S5 (support-pressure with Yuki) | Master script exists — needs revision + .rpy conversion | First repair attempts or avoidance. System state starts diverging. |
| **Act 3** | Day 3 | S6 (seminar = forced reckoning) | Master script exists — needs .rpy conversion | The crisis point. Shared worksheet forces mutual acknowledgment. |
| **Act 4** | Day 4–5 | S7 (hearing), S8 (care-labor), S9 (account shift), S10 (late crisis), S11 (aftermath), S12 (ending) | **NEW — needs writing** | Resolution arc. Trajectory becomes visible. Outcomes lock. |

### Why this compression works

- Acts 1–3 already exist in the master script and carry the full rupture → interpretation → repair-attempt arc
- The Day 3 seminar is the natural hinge: after it, the relationship has a visible trajectory
- Act 4 compresses 3 storyboard days into a single day of institutional pressure (hearing) + action pressure (crisis) + outcome stabilization
- Four endings are still reachable: the hearing and crisis scenes gate differently based on accumulated state

---

## Phase breakdown

### Phase 0: Foundation fixes (Days 1–2 of work)

**Goal:** Make the existing code run clean and prepare the system for real story content.

| Task | Detail |
|------|--------|
| Fix script.rpy syntax errors | Menu blocks need narrator lines before them per Ren'Py 8.5.2. Already diagnosed in errors.txt. |
| Register Jack and Iria relationship profiles | Replace the placeholder "alex" profile. Jack maps to a new archetype or a modified guarded_survivor. Iria maps to a modified open_idealist (per her behavior in the master script). |
| Create scene definitions file | `game/Scripts/SceneDefinitions.rpy` — character defines for Asuka, Yuki, Raven, Eli, Cooper, the seminar instructor, the pilot. Background/sprite placeholders for all new locations. |
| Wire Prologue choices to the system | The three existing choice flags (`prologue_tone`, `prologue_priority`, `rupture_tone`) need to call `interpret_action` against the Jack–Iria relationship, setting initial axis pressure and interpretation tags. |

**Deliverables:** Game launches clean. Sandbox works. Prologue plays and writes to relationship state.

---

### Phase 1: Act 1 — Morning + briefing collision (Days 2–4 of work)

**Goal:** Convert the Day 1 master script to playable .rpy with committee-feedback revisions.

#### Scene list (Jack route only)

**1a. Day 1 Morning — Jack + Asuka (revision + .rpy)**

Master script source: Day 1 V1, Jack Route Variant (lines 445–900 of master script).

**Revision targets (committee feedback):**

- **Give Asuka a personal stake.** She was also affected by the crash (she heard about it overnight, she's worried about Mira, she's angry on Jack's behalf but also on her own). At least 3–4 lines where Asuka's own feelings are visible, not just her diagnostic questions about Jack.
- **Let Asuka be wrong once.** She should land on a slightly off-target reading of Iria's motives that Jack has to internally correct or leave uncorrected. This makes her feel like a person projecting her own loyalty framework rather than a chorus.
- **Tighten Jack's internal narration.** Currently the narration explains Jack's feelings with a precision he wouldn't have 12 hours after the crash. Pull 2–3 narration lines toward confusion or partial understanding.

**System wiring:**
- Choice 1 (how Jack reads Iria's decision) → `interpret_action("iria", ..., action_tags=["interpretation_frame"], context_tags=[flag-specific])`
- Choice 2 (how Jack thinks Iria reads him) → sets interpretation context for later scenes; stored as a flag that modifies context_tags in future calls

**1b. Day 1 Briefing Collision — Jack + Iria (conversion + .rpy)**

Master script source: Day 1 B3 (lines ~1374–2393).

This is the first time Jack and Iria are in the same room since the crash. The scene is largely shared (both routes present). Convert the Jack-perspective framing. Wire choices to `interpret_action`.

**Deliverables:** Two playable .rpy scenes. Relationship state moves off its starting values. Player has made 4–6 meaningful choices.

---

### Phase 2: Act 2 — Interstitials + support pressure (Days 4–7 of work)

**Goal:** Convert Day 2 to .rpy. This is where the system's interpretation layer first becomes visible — player choices from Day 1 should produce different NPC responses.

#### Scene list

**2a. Day 2 Pressure Callback — Jack route variant (conversion + .rpy)**

Master script source: Day 2 V2 (lines ~2395–2997).

**2b. Day 2 First Open Interstitial — Jack route (conversion + .rpy)**

Master script source: Day 2 A1 (lines ~2999–3565).

This is the first scene where the player chooses *what kind of repair to attempt* (or whether to attempt repair at all). The master script offers several interstitial options: field investigation (truth-seeking), infirmary care labor, corridor encounter, records amendment.

**Key design decision:** For thesis scope, offer 3 of these as a choice menu, then reconverge. Each maps to a different repair strategy:

| Interstitial | Repair strategy tag | Primary axis pressure |
|-------------|--------------------|-----------------------|
| Search the crash site for evidence of Mira | truth_disclosure / care_maintenance | shared_reality, motive_intelligibility |
| Work infirmary overflow shift | care_maintenance_labor | warmth, trust |
| Amend the incident statement | boundary_renegotiation | boundary_respect, shared_reality |

**2c. Day 2 Support-Pressure Scene — Jack + Yuki (revision + .rpy)**

Master script source: Day 2 V3, Jack Route Variant (lines ~4382–4803).

**Revision targets (committee feedback):**

- **Give Yuki a personal stake in the crisis.** She is a student too. She should have at least one moment where her own feelings about Mira's disappearance or the institutional response are visible. Currently she enters, asks the right questions, and exits.
- **Let Yuki be slightly wrong.** She should offer Jack a framing that is useful but incomplete. Jack's internal reaction to this — whether he accepts it, modifies it, or rejects it — becomes another characterization beat.
- **Cut 2–3 aphorisms.** Replace with more concrete, personal language. "Facts stop being facts the second someone swings them for advantage" → something more grounded in Yuki's actual situation as a student watching two friends damage each other.

**Deliverables:** Three playable scenes. The interstitial choice produces a visible system effect. Yuki scene varies based on which interstitial was chosen (conditional branches already exist in the master script).

---

### Phase 3: Act 3 — Route reconstruction seminar (Days 7–9 of work)

**Goal:** Convert the Day 3 seminar to .rpy. This is the dramatic hinge of the game.

**Master script source:** Day 3 M3 (lines ~5291–6227).

This scene is the strongest in the master script and needs the least revision. Jack and Iria are forced to complete a joint incident worksheet. The worksheet structure creates natural choice points that map directly to relationship axes.

**System wiring is critical here:** The seminar scene should produce the largest state movements in the game. The "joint line" choice at the end is the single most consequential decision — it determines whether the trajectory bends toward improvement, functional stability, or worsening distance.

| Joint line choice | Primary effect | Outcome tendency |
|------------------|---------------|-----------------|
| "We failed to establish a shared picture..." | shared_reality + motive_intelligibility | strongest softening → renewed_trust possible |
| "We lacked a second coordinated response path..." | boundary_respect + trust | functional improvement → cautious_trust likely |
| "Urgency and control split the room..." | mixed warmth + shared_reality | cautious improvement → cautious_trust or functional_cooperation |
| Leave unsigned | distance + rupture_persistence | worsening → distance likely |

**Growth beat (committee feedback):** This is where Jack should surprise himself. The master script almost gets there — he and Iria co-write a sentence about their failure. Add one internal narration moment where Jack recognizes that his framing of the crash has shifted since Day 1 — he no longer fully believes the version he told Asuka.

**Deliverables:** Playable seminar scene. Relationship state reaches a clear trajectory band. The game's midpoint is established.

---

### Phase 4: Act 4 — Resolution arc (Days 9–12 of work)

**Goal:** Write new content that carries the story from the seminar to four stable endings. This is the only phase that requires net-new writing (not conversion).

#### Design principles for Act 4

1. **Shorter scenes, higher state-sensitivity.** Act 4 scenes should be 40–60% the length of earlier scenes, with more conditional variants and less new shared dialogue.
2. **The relationship system does its heaviest lifting here.** Scene availability, NPC tone, willingness to cooperate — all gated by accumulated state.
3. **No new characters.** Asuka and Yuki may appear briefly but the focus is Jack + Iria.
4. **Mira stays missing.** The story is about the aftermath of not being able to solve it.

#### Scene list

**4a. Day 4 Morning — Hearing/Review (NEW)**

Maps to storyboard S7. Rachel Cooper (or equivalent institutional figure) conducts a formal review of the crash response. Jack and Iria must give accounts in the same room.

**Mechanical purpose:** This scene forces a public interpretation of the rupture. The player's earlier interpretation choices (how Jack reads Iria, how he thinks she reads him) are now tested against an institutional frame. The hearing outcome varies by state:

- If shared_reality is high: they can give a coherent joint account
- If trust is low but functional: they give separate accounts that don't contradict
- If distance is dominant: their accounts conflict, and the hearing becomes adversarial

**4b. Day 4 Afternoon — Care-Labor Scene (NEW)**

Maps to storyboard S8. This is the quiet scene the storyboard flags as highest-priority for emotional art. After the hearing, there's practical work to be done — equipment to repair, reports to file, crash survivors still in infirmary overflow.

**Mechanical purpose:** This is the last scene where repair through action (not speech) is possible. The player chooses how Jack uses the time:

| Choice | Repair strategy | What it tests |
|--------|----------------|---------------|
| Work alongside Iria without talking about it | care_maintenance_labor | warmth, trust through conduct |
| Use the time to prepare a direct conversation | boundary_renegotiation setup | motive_intelligibility, shared_reality |
| Work separately and maintain distance | time_space | no axis movement; preserves current trajectory |

**4c. Day 4 Evening — Late Crisis (NEW)**

Maps to storyboard S10. A second emergency — could be weather, could be a report about Mira's possible location, could be an equipment failure that puts students at risk. The specific crisis is less important than what it tests: whether Jack and Iria can coordinate under pressure *now*, given everything that has happened.

**This is the system's showcase scene.** The same crisis plays differently depending on accumulated state:

- **renewed_trust trajectory:** They coordinate instinctively. The crisis confirms what the seminar began.
- **cautious_trust trajectory:** They coordinate, but with visible checking and deliberation. Functional but watchful.
- **functional_cooperation trajectory:** They divide tasks efficiently but impersonally. It works. It's cold.
- **distance trajectory:** They cannot coordinate. One of them has to defer to the other or to an outside authority.

**4d. Endings — Final Conversation or Non-Conversation (NEW)**

Maps to storyboard S12. After the crisis resolves, the game has one final scene. Its shape depends entirely on the stable outcome the system has derived.

**Ending: Renewed Trust**
- Jack and Iria talk. Not about the crash directly — about what comes after. The conversation is imperfect but real. They have not erased what happened. They have built something that holds the weight of it. The tone is warm but honest. There is visible scar tissue.

**Ending: Cautious Trust**
- They talk, but carefully. Each is still watching for the thing that might go wrong. The conversation has moments of warmth interrupted by reflexive caution. It ends with something small — a shared task, a returned object, a nod — that signals willingness to continue but not certainty.

**Ending: Functional Cooperation**
- They don't have "the conversation." They have a professional exchange that is efficient and respectful and slightly empty. Neither pretends it's more than it is. The narrator frames this as a real outcome — not failure, but the shape a relationship takes when repair was partial and both parties chose to protect themselves.

**Ending: Distance**
- They don't talk. Or they try and it doesn't reach. Jack sees Iria across a space (hallway, walkway, transit platform) and neither moves toward the other. The narrator does not moralize. Distance is what this relationship became. It is livable. It is not what either of them wanted.

**Deliverables:** Four new scenes. Four ending variants. The full game is playable end to end.

---

### Phase 5: Polish and validation (Days 12–14 of work)

| Task | Detail |
|------|--------|
| Playtest all 4 outcome paths | Run the game making choices that deliberately target each outcome. Verify the system produces the correct stable state. |
| Trace logging validation | Use `get_trace_events()` to verify each choice produces the expected deltas and tags. |
| Response resolver expansion | Fill in the response table for key scenes where NPC tone needs to vary by condition band. |
| Conditional text pass | Verify that all `if`/`elif` gating on outcome_state and condition_band produces appropriate dialogue variants. |
| Fix any Ren'Py syntax issues | Run the game through Ren'Py's lint. Address all warnings. |
| Update VERSION.md and AI-Provenance-Log | Document what was built and how AI was used in this phase. |

---

## System work required (cross-cutting)

These tasks happen alongside the scene work, not as a separate phase:

### Character profiles

```
Jack–Iria relationship profile:
  archetype_base: "open_idealist" (Iria's interpretation tendencies)
  overrides:
    rupture_sensitivity.value_conflict: 1.3  (she felt the crash decision as a values rupture)
    repair_receptivity.changed_behavior: 1.2  (she responds to proof-of-change over words)
    repair_receptivity.accountable_apology: 0.9  (words-are-cheap tendency post-rupture)
    interpretation_bias.impression_management: 1.2  (suspicious of performed care)
    interpretation_bias.costly_signal: 0.8  (slow to credit effort)
```

The relationship ID should be `"iria"` (since Jack is the protagonist and the relationship is "Jack's relationship with Iria").

### Response resolver expansion

The current table has 5 entries for "alex." It needs ~20–30 entries for "iria" covering the key tag + condition combinations that actually appear in scenes:

- rupture tags (boundary, value_conflict, neglect) × condition bands (healthy, strained, mixed)
- repair tags (accountable_apology, care_maintenance, truth_disclosure, changed_behavior) × condition bands
- A generic fallback row per condition band

Each entry maps to a Ren'Py label. The labels contain the dialogue variants.

### Outcome gating

Act 4 scenes need to gate on `outcome_state` and `condition_band`. The implementation pattern:

```renpy
$ iria_state = get_relationship_state("iria")

if is_outcome("iria", OutcomeState.RENEWED_TRUST) or (iria_state.trust >= 0.6 and iria_state.shared_reality >= 0.5):
    jump day4_crisis_coordinated
elif is_outcome("iria", OutcomeState.CAUTIOUS_TRUST):
    jump day4_crisis_cautious
elif is_outcome("iria", OutcomeState.FUNCTIONAL_COOPERATION):
    jump day4_crisis_functional
else:
    jump day4_crisis_distant
```

---

## Addressing committee feedback (integrated into phases)

The dialogue revisions described in Phases 1 and 2 address the committee's two concerns:

### Yuki and Asuka naturalism

| Problem | Fix | Where |
|---------|-----|-------|
| Greek chorus behavior — always ask the right thematic question | Give each a personal reaction to the crisis that isn't about Jack | Phase 1 (Asuka), Phase 2 (Yuki) |
| Gnomic non-answer answers | Replace 2–3 aphorisms per scene with concrete, personal language | Phase 1, Phase 2 |
| Never wrong | Add one moment per scene where their read is slightly off-target | Phase 1, Phase 2 |

### Jack and Iria growth

| Problem | Fix | Where |
|---------|-----|-------|
| Start overly mature, no room to grow | Pull early narration toward confusion/partial understanding | Phase 1 |
| No self-surprise | Add one moment per act where Jack recognizes his framing has shifted | Phase 1 (Day 1 → Day 2 shift), Phase 3 (seminar realization), Phase 4 (crisis response) |
| Same state at start and end | Ensure the ending narration explicitly contrasts with the prologue narration — same situation (pressure, cooperation, someone in danger) but different internal response | Phase 4 endings |

---

## File structure (new files this plan creates)

```
game/Scripts/
  SceneDefinitions.rpy        — All new character defines, placeholders, transforms
  Day1Morning.rpy             — Act 1a: Jack + Asuka
  Day1Briefing.rpy            — Act 1b: Jack + Iria briefing collision
  Day2Callback.rpy            — Act 2a: pressure callback
  Day2Interstitial.rpy        — Act 2b: first open interstitial (3 options)
  Day2SupportPressure.rpy     — Act 2c: Jack + Yuki
  Day3Seminar.rpy             — Act 3: route reconstruction seminar
  Day4Hearing.rpy             — Act 4a: formal review
  Day4CarLabor.rpy            — Act 4b: quiet care-labor scene
  Day4Crisis.rpy              — Act 4c: late crisis (4 state-gated variants)
  Endings.rpy                 — Act 4d: four ending variants
```

Each file follows the PascalCase naming convention per `.cursor/rules/renpy-standards.mdc`. Labels inside use snake_case.

---

## Risks and contingency

| Risk | Mitigation |
|------|-----------|
| Act 4 writing takes longer than planned | The hearing scene (4a) can be cut if needed. The crisis (4c) and endings (4d) are mandatory; the care-labor scene (4b) is high-value but cuttable. |
| Response resolver becomes a bottleneck | Use fallback cascade aggressively. Generic responses keyed by condition_band cover 80% of cases. Character-specific entries only where tone difference is critical. |
| Playtest reveals broken trajectories | Trace logging exists. Use the sandbox to simulate choice sequences before writing scene variants. |
| Time runs out before polish | The thesis can present a prototype with known rough edges as long as the system demonstrably works. Document limitations honestly. |
