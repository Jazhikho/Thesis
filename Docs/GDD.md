# Game Design Document (GDD)

This document defines the thesis prototype: a narrative game whose relationship system is built around **repair** (rupture, interpretation, trajectory, and persistent outcomes) rather than approval or affection meters. The design aims at **meaningful (eudaimonic) play**—reflection, consequence, and emotionally complex engagement—while remaining **authorable at thesis scale** through bounded variation, state-aware content, and foldback structures.

## Overview

- **Working title:** Thesis  
- **Genre:** Narrative / relationship-focused (Ren'Py).  
- **Platform:** PC (Ren'Py).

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

## Mechanics Required by the Prototype GDD Framework

This section identifies the systems, scripts, and dependencies required to implement the repair-centered relationship framework described in the thesis draft and specified in `RelationshipRepairSystemSpecs.md`. The prototype is a mostly linear narrative with stateful relational variation; mechanics support interpretation, trajectory, and non-restorative outcomes without a single approval meter.

### Explicit Systems (from the framework)

These systems are named and specified in the thesis framework and system spec:

| System | Purpose |
|--------|--------|
| **Relationship State Machine** | Owns and updates runtime state per relationship: state vector (trust, warmth, boundary respect, motive intelligibility, shared reality), rupture/repair history, current outcome state, process mode, trust ceiling, probation, repair fatigue. Applies interpreted rupture/repair effects; derives stable outcome state; exposes queries to narrative. |
| **Event Mapper** | Maps game-layer actions to rupture or repair categories with base severity/quality and context (voluntariness, cost, affected relationships). Outputs closed categorical types, not one-off events. |
| **Interpretation Engine** | Mediates between observable action and relational meaning. Consumes rupture/repair category + context; outputs perceived sincerity, accountability, effectiveness, and machine-readable interpretation tags. **Tag families that must be supported:** voluntariness, perceived accountability (vs impression management), congruence with prior behavior, shared-reality increase/decrease. Same action can land differently by attribution, prior, timing, process mode. |
| **History and Pattern Tracker** | Tracks recurrence, follow-through, drift: repeated rupture types, severity trends, broken promises vs demonstrated change, “words are cheap” signals. Supplies recent-window summaries to interpretation. |
| **Process Mode Tracker** | Tracks ambient post-rupture interaction pattern (normal, co-reflection, co-brooding, co-avoidance, unilateral processing, guarded functionality). Feeds slow drift and receptivity into state and interpretation. |
| **Repair Affordance System** | Decides which repair-oriented actions are currently available (apology, disclosure, restitution, proof-of-change, renegotiation, space, mediation, **care/maintenance labor**). Uses soft narrowing, not full pre-solving. |
| **Response Resolver** | Maps interpretation result + relationship state + process mode + tags to authored dialogue node, behavior, tone. Uses cascades (character → archetype → generic) and slot-filled templates. |
| **Narrative Gate Evaluator** | Evaluates conditions for scene/quest availability (e.g. outcome at least cautious, trust above threshold, no unresolved betrayal). Queries state configurations, not a single number. |
| **Character Profile Store** | Holds NPC interpretation tendencies and priorities: attribution style, axis weights, rupture sensitivities, repair receptivities, thresholds, default process tendency. Layered: global defaults → archetype templates → character overrides. |
| **Save/Load and Compression** | Persists state vector, outcome state, process mode, unresolved ruptures, recent window, trust ceiling, repair fatigue, probation, summary counts. Compresses older history into aggregates (counts by rupture type, follow-through score, etc.). |
| **Debug and Authoring Tools** | Profile validator, event-mapping validator, scenario simulator, state timeline visualizer, interpretation trace viewer, response/gate debuggers. |

### Implicit Systems (required to support the above)

These are not called out as named “systems” in the framework but are needed for the prototype to function:

| Implicit system | Role |
|-----------------|------|
| **Game / narrative interface** | Dialogue presentation, quest triggers, world state, player action hooks, time progression. Source of events for Event Mapper and consumer of Response Resolver and Narrative Gate outputs. |
| **Scene and variant selection** | Chooses which scene variant or dialogue branch to show from scene families keyed by rupture type, outcome band, process mode, state bands, narrative flags. Depends on Narrative Gate and state. |
| **Content and archetype registry** | Stores archetype templates, character overrides, response nodes, tone layers, slot definitions. Used by Response Resolver and Character Profile Store; writers author against tags and states, not raw combinatorics. |
| **Rupture–repair compatibility** | Defines which repair strategies are valid or plausible for which rupture types (e.g. apology vs disclosure vs proof-of-change). Informs Event Mapper and Repair Affordance System. |
| **State derivation / outcome rules** | Rules that map state vector + history + process mode to a stable outcome state (healthy, strained, reconciled, cautious, functional cooperation, distant, terminated). Used by State Machine and gates. |

### Scripts: Enumerations and Functions (outline)

Scripts are described at the level of **enumerations** (closed sets the system uses) and **main responsibilities** (functions/capabilities). Naming follows project conventions (PascalCase files, snake_case in GDScript). Exact signatures and file splits can be refined during implementation.

#### Enumerations (shared data / constants)

- **RuptureType**: misunderstanding, boundary_violation, betrayal, neglect, disrespect, value_conflict.
- **RepairStrategy**: accountable_apology, restitution, truth_disclosure, changed_behavior, boundary_renegotiation, time_space, mediation, **care_maintenance_labor**.
- **OutcomeState**: healthy, strained, reconciled, cautious, functional_cooperation, distant, terminated.
- **ProcessMode**: normal, co_reflection, co_brooding, co_avoidance, unilateral_processing, guarded_functionality.
- **InterpretationTag** — The thesis calls out these tag families as implementation-critical: **voluntariness** (e.g. voluntary vs forced), **perceived_accountability** (vs impression_management), **congruence_with_prior_behavior**, **shared_reality_increase** / **shared_reality_decrease**. Broader vocabulary: sincerity/effort (genuine, impression_management, words_are_cheap, costly_signal), attribution/risk (situational, who_they_are, confirms_suspicion), pattern (first_time, pattern_forming, clear_pattern, broke_pattern), timing, understanding, context. Keep bounded and stable.

State vector axes are **trust**, **warmth**, **boundary_respect**, **motive_intelligibility**, **shared_reality** (five axes per thesis revision).

#### Event Mapper

- **Enums / config**: RuptureType, RepairStrategy; mapping table from game event IDs or tags to rupture/repair category and base severity/quality.
- **Functions**: `classify_event(game_event) -> (RuptureType | RepairStrategy, severity_or_quality, context)`, `get_affected_relationships(event)`, `infer_voluntariness(event)`, `infer_visible_cost(event)`.

#### Interpretation Engine

- **Inputs**: Rupture or repair category, raw severity/quality, target rupture if repair, interpretation context, recent history summary.
- **Functions**: `interpret_rupture(rupture_type, severity, context, history) -> (effective_damage, tags)`, `interpret_repair(repair_strategy, quality, target_rupture, context, history) -> (effectiveness, backfire_risk, tags)`. Outputs feed State Machine and Response Resolver.

#### Relationship State Machine (per-relationship instance)

- **Owns**: state vector (five axes), rupture/repair history, current outcome state, process mode, trust ceiling, probation flags, repair fatigue, compressed stats.
- **Functions**: `apply_rupture_effect(interpreted_damage, tags)`, `apply_repair_effect(interpreted_effect, tags)`, `derive_outcome_state() -> OutcomeState`, `get_state_for_query()`, `get_trust_ceiling()`, `get_probation_state()`.

#### History and Pattern Tracker

- **Functions**: `record_rupture(relationship_id, rupture_type, severity, time)`, `record_repair(relationship_id, strategy, outcome, time)`, `get_recent_summary(relationship_id, window)`, `get_pattern_signals(relationship_id)` (e.g. words_are_cheap, broke_pattern).

#### Process Mode Tracker

- **Functions**: `update_process_mode(relationship_id, interaction_signals)`, `get_process_mode(relationship_id) -> ProcessMode`, `get_drift_effects(mode)` for warmth/motive_clarity/receptivity.

#### Repair Affordance System

- **Functions**: `get_available_repair_actions(relationship_id, current_context) -> list of RepairStrategy`. Uses state, unresolved ruptures, and rupture–repair compatibility; soft narrowing only.

#### Response Resolver

- **Inputs**: interpretation result, outcome state, process mode, state vector bands, rupture type if relevant, character/archetype id.
- **Functions**: `resolve_response(interpretation, state, mode, character_id) -> (dialogue_node_id, behavior_set, tone_layer)`. Implements cascade (character+tag → archetype+tag → generic → fallback) and slot-filled templates.

#### Narrative Gate Evaluator

- **Functions**: `evaluate_gate(gate_definition, relationship_id) -> pass | fail | barely_pass`, `select_scene_variant(beat_id, relationship_state)`. Gates inspect state configurations (e.g. outcome, trust threshold, unresolved betrayal).

#### Character Profile Store

- **Data**: attribution style, axis weights, rupture sensitivities, repair receptivities, thresholds, default process tendency; layered defaults → archetype → character.
- **Functions**: `get_profile(character_id)`, `get_archetype(archetype_id)`, `get_effective_weights(character_id)`.

#### Save/Load and Compression

- **Functions**: `serialize_relationship(relationship_id)`, `deserialize_relationship(data)`, `compress_history(relationship_id)` to aggregates. Save includes state vector, outcome, process mode, unresolved ruptures, recent window, trust ceiling, repair fatigue, probation, summary counts.

### How Scripts Rely on One Another

- **Game layer** produces events and calls **Event Mapper**; receives scene/dialogue choices from **Scene/variant selection**, which uses **Narrative Gate Evaluator** and **Response Resolver**.
- **Event Mapper** outputs (rupture or repair category + context) to **Interpretation Engine**. Interpretation uses **Character Profile Store** and **History and Pattern Tracker** (and optionally **Process Mode Tracker**) to produce tags and effective magnitude.
- **Interpretation Engine** output goes to **Relationship State Machine**, which updates state and derives **OutcomeState**. State Machine reads/writes **History and Pattern Tracker** and **Process Mode Tracker**.
- **Repair Affordance System** reads State Machine (state, unresolved ruptures) and rupture–repair compatibility to expose available repair actions to the game layer.
- **Response Resolver** reads Interpretation result, State Machine (outcome, process mode, state bands), **Character Profile Store**, and content/archetype registry to pick dialogue and tone.
- **Narrative Gate Evaluator** reads State Machine (and optionally History) to allow/block scenes and select variants.
- **Save/Load** reads State Machine, History, and Process Mode to persist and restore; **Debug/authoring tools** read across State Machine, Event Mapper, Interpretation Engine, and Response Resolver for validation and inspection.

Data flow summary: **Game → Event Mapper → Interpretation Engine ← (Character Profile, History, Process Mode) → State Machine ← History/Process Mode**. **State Machine** is the central state owner; **Response Resolver** and **Narrative Gate Evaluator** are the main consumers for narrative presentation and gating.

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

*(To be completed in the first development meeting.)*

---

## References

- Design and system details: see `RelationshipRepairSystemSpecs.md` and the thesis draft (`ThesisDraft.md`) where applicable.
