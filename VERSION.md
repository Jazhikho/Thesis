# Version history

## 1.0

- **release:** Version 1.0 release preparation.
  - Final release version is `1.0`.
  - Updated the release title metadata from `Thesis` to `What We Left There`.
  - Removed the `Development Build` label from the start menu.
  - Added itch project metadata for `jazhikho/what-we-left-there`.
  - Excluded source docs, `.docx` files, and generated distribution folders from release packages.
  - Restored or added loadable audio cues required by scripted scenes: records/hangar ambience, radio crackle, cautious-trust ending music, chair scrape, shuttle arrival, warning alarm, and post-crash ringing.
  - Added a minimal relationship runtime compatibility layer so story calls to `interpret_action`, `ensure_relationship_state`, and outcome resolution no longer crash after the prototype relationship source files were orphaned.
  - Added dedicated ending background art for all final outcome scenes.
  - Added `game/images/bg_ending_walkway.png` for the renewed trust and cautious trust endings: first clear morning on the covered walkway, drying post-rain puddles, open composition for character sprites.
  - Added `game/images/bg_ending_quiet_room.png` for the functional cooperation ending: neutral records-desk corridor with bureaucratic Academy atmosphere.
  - Added `game/images/bg_ending_transit_platform.png` for the distance ending: empty intra-campus transit platform with spatial separation and maintenance detail.
  - Updated `SceneDefinitions.rpy` so ending backgrounds use the dedicated art instead of placeholder aliases.
  - Synced `game/options.rpy` version to `1.0`.
  - Removed null-byte padding from `Day1Briefing.rpy` so the briefing scene can return cleanly into the later story sequence.
  - Updated `Day4Hearing.rpy` so the formal review responds to the specific Day 1 briefing record, including generous, defer, shared-split, contained, procedural, and uncertainty subpaths.
  - Filled incomplete uncertainty-branch dialogue in the hearing.
  - Removed narrative glosses and recap summaries from `Day4Hearing.rpy` and `Endings.rpy`; relationship outcomes are carried by dialogue, blocking, records, and visible behavior.
  - Regenerated `Docs/What_We_Left_There_Master_Script.docx` and `Docs/What_We_Left_There_Master_Script_Updated.docx` from the current Ren'Py source scripts, including a story-flow chart from `Docs/BranchMap.md`.
  - Updated `Docs/GDD.md` and `Docs/WhatWeLeftThereGDD.docx` to reflect the current release implementation, source-of-truth scripts, release targets, and mechanical MVP.
  - Replaced obsolete `im.Crop` / `im.Scale` main-menu background code with a `Transform` crop/scale so Ren'Py lint is clean.
  - Replaced the static credits cards with a timed scrolling credit roll over `audio/end_credits.ogg`.
  - Added a zoomed-out 16:9 main-menu cover background derived from `cover_art.png`.
  - Normalized the cautious-trust ending music filename and ending script reference so all four endings load their respective music cues.
  - Updated rolling credits with Kevin MacLeod music attribution and Freesound CC0 sound credits; synced `Docs/Assets.md`.
  - Set main-menu music to `ending_functional_music.ogg` and fade it out when a new game starts.

## 1.1.0.0

- **revision:** Character voice pass across all 11 scene files, driven by character data document.
  - **Jack**: Dryer, more clipped. Retreats into procedure under pressure. His relationship pattern (attention → withdrawal) is now visible in the prologue — he notices himself not pulling away from Iria and doesn't know what that means. Rupture argument rewritten: he says "I didn't know what else to do" instead of calibrated justifications. Internal narration messier — half-formed thoughts, sentences he can't finish.
  - **Iria**: Rawer, shorter sentences, swears, reads rooms for power rather than making elegant arguments. Prologue teasing has more bite. Briefing lines cut from rhetorical ("the sequence is that he made himself the wall") to blunt ("he was standing in my way"). Mars survival instincts visible in how she handles institutional pressure.
  - **Asuka**: Pushier, physically demonstrative (grabs his coffee, punches his shoulder, kicks his chair). Talks over him. Says insensitive things that come from love. Gets emotional about Mira mid-sentence and powers through it. Bullshit-calls Jack's deflections directly.
  - **Yuki**: Softer, more hesitant. Arrives and stands silently before speaking. Trails off mid-sentence. Forgot she was bringing tea for Jack and drank it herself. Comfort through presence before words. Self-conscious delivery of the peer mentor detail.
  - **Raven**: More jokes, more deflection. Hides real observations inside humor ("that's what fun means when adults are involved"). Longer runway to get to the point.
  - **Cooper**: More maternal instinct showing through institutional composure ("What I don't have is a version of this that makes sense").
  - **Endings**: Renewed trust dialogue less polished — Iria starts a sentence she hasn't finished building; both almost laugh and don't. Cautious trust has Jack failing to construct the sentence he wants. Distance ending is 19-year-old confusion, not elegant philosophical acceptance.
  - **Prologue rupture**: Completely rewritten. Jack's procedural reflex ("I didn't know what else to do") replaces calibrated arguments. Iria swears, calls him on his math ("I'm a number now"), and leaves with a gut-level motivation ("I'm going to go find him") rather than a thesis statement. Narration is rawer — Jack's body turns back to the cabin before the rest of him catches up.

## 1.0.0.0

- **feat:** Phase 4 — Act 4 (Day 4 Hearing + Care-Labor + Crisis + Endings). Game is playable end-to-end.
  - Added `game/Scripts/Day4Hearing.rpy` — formal conduct review with Rachel Cooper. One player choice (what Jack would do differently). Iria's responses are state-gated: high shared_reality yields her acknowledging his authority; low trust yields flat refusal to soften. Corridor closing varies by warmth.
  - Added `game/Scripts/Day4CareLabor.rpy` — three paths for the afternoon: work alongside Iria without talking about it (care_maintenance, includes a silent moment of physical proximity gated by warmth), prepare what to say (boundary_renegotiation, Jack discovers the right words do not exist yet), or maintain distance (time_space, rain as metaphor for the gap between restraint and retreat).
  - Added `game/Scripts/Day4Crisis.rpy` — emergency extraction request recreates the prologue's pressure. Four fully distinct state-gated variants:
    - **Coordinated** (trust >= 0.45, shared_reality >= 0.4): instinctive teamwork, she builds the route, he builds the fallback, no checking required.
    - **Cautious** (trust >= 0.3): they coordinate with deliberate verification pauses — functional but watchful.
    - **Functional** (trust >= 0.15, warmth >= 0.2): parallel work merged by institutional pressure; adequate, cold.
    - **Distant** (else): cannot coordinate; separate plans that do not connect; officer forces a merge.
    Aftermath narration mirrors the prologue: same kind of pressure, different internal response. Growth beat per committee feedback.
  - Added `game/Scripts/Endings.rpy` — four endings gated by final OutcomeState:
    - **Renewed Trust**: walkway conversation; the relationship is heavier than before and has scar tissue, but it holds.
    - **Cautious Trust**: relay-parts handoff; "not fighting and not finished"; threshold, not closing.
    - **Functional Cooperation**: hallway exchange; efficient, respectful, slightly empty; "what they had built."
    - **Distance**: transit platform; twenty meters of silence; "the shape of the rupture had been larger than the time and tools they had to repair it."
    All endings include Mira's continued absence and the search continuing.
  - Added `radio` and `faculty_officer` character defines to `SceneDefinitions.rpy`.
  - Updated `game/script.rpy`: full game chain from Prologue through endings. Game now plays to completion.

## 0.4.0.0

- **feat:** Phase 3 — Act 3 (Day 3 Route Reconstruction Seminar).
  - Added `game/Scripts/Day3Seminar.rpy` — the dramatic hinge of the game. Joint incident worksheet forces Jack and Iria to reconstruct the crash sequence together.
  - Four conditional openings based on `day3_seminar_approach` flag from Act 2 (listening/clarifying/task-first/braced).
  - Full worksheet sequence: corridor entry → impact → breach → headcount → information failure → conduct failure. Both characters make admissions ("I made the hold sound finished" / "I left without making room for anyone else to move with me").
  - Choice 1: Jack's response to Iria's admission (validates urgency / reasserts safety / understates / accuses). The "validates urgency" branch includes a growth beat where Jack recognizes his framing has shifted since Day 1.
  - Choice 2: The joint line — the most consequential decision in the game. Four options from shared-picture (strongest softening) through unsigned (persistent fracture). Produces the largest `interpret_action` state movements.
  - Conditional closing based on accumulated trust and shared_reality: warm handoff / functional handoff / cold turn.
  - Final growth beat: Jack's internal narration registers that his version of the crash "has lost a wall somewhere" — the first moment of genuine self-surprise per committee feedback.
  - Game flow updated: full continuous play from Prologue through Day 3.

## 0.3.0.0

- **feat:** Phase 2 — Act 2 scenes (Day 2 Pressure Callback + Interstitials + Support-Pressure).
  - Added `game/Scripts/Day2Callback.rpy` — Raven scene. Presents four interstitial options (truth/care/boundary/silence) after reflecting on the briefing aftermath. Sets `day2_interstitial_choice` flag for branching.
  - Added `game/Scripts/Day2Interstitial.rpy` — Four self-contained scenelets, one per repair strategy:
    - **Truth**: crash-site reinspection with Raven (repair_truth_disclosure)
    - **Care**: infirmary overflow labor, brief encounter with Iria (care_maintenance)
    - **Boundary**: statement amendment delivered to Iria (repair_boundary_renegotiation)
    - **Silence**: courtyard restraint with brief Yuki exchange (repair_time_space)
    Each path calls `interpret_action` with distinct tags. The care path includes a silent encounter with Iria that varies the emotional texture without forcing dialogue.
  - Added `game/Scripts/Day2SupportPressure.rpy` — Yuki scene, substantially revised per committee feedback:
    - Yuki has her own stake: she was Mira's assigned peer mentor (unsigned form detail grounds her grief in something specific and small).
    - Yuki gets one wrong read per interstitial branch: misreads the site visit as ammunition-gathering (truth), underestimates how much Iria noticed the care labor (care), reads the statement correction as strategic rather than genuine (boundary), reads silence as avoidance rather than restraint (silence). Jack's internal narration registers the gap between her read and his intent without correcting her.
    - Aphoristic language replaced with concrete, personal observations.
    - Delivers the seminar assignment and the final choice: how Jack intends to enter the Day 3 room (listening/clarifying/task-first/braced). Sets `day3_seminar_approach` flag.
  - Added `day3_seminar_approach` default flag to `SceneDefinitions.rpy`.
  - Updated `game/script.rpy` game flow to chain all Act 2 scenes.

## 0.2.0.0

- **feat:** Phase 1 — Act 1 scenes (Day 1 Morning + Briefing Collision).
  - Added `game/Scripts/Day1Morning.rpy` — Jack + Asuka morning scene with two major choice points (how Jack reads Iria's decision, how he thinks she reads him). Revised per committee feedback: Asuka has a personal connection to Mira (practicum group), gets one wrong read on Iria (projects her own loyalty framework), speaks in concrete personal terms rather than thematic aphorisms. Jack's narration pulled toward confusion and partial understanding. All 8 branches wired to `interpret_action`.
  - Added `game/Scripts/Day1Briefing.rpy` — formal preliminary review with Director Vale and Safety Officer. Jack and Iria give accounts of the crash in the same room for the first time. Two choice points: how Jack describes Iria's departure (4 options), whether he would make the same call (4 options). All 8 branches wired to `interpret_action` with public context tags.
  - Added Director Vale and Safety Officer character defines to `SceneDefinitions.rpy`.
  - Updated `game/script.rpy` with `game_start` label that chains Prologue → Day 1 Morning → Day 1 Briefing for continuous play.

## 0.1.0.0

- **feat:** Phase 0 — foundation for full game build (completion plan execution).
  - Fixed `game/script.rpy` menu syntax errors (added narrator lines before menu blocks, un-nested `relationship_sandbox_menu` label). Removed dead Eileen character and unused intro label.
  - Registered Iria relationship profile: new `proud_boundary_keeper` archetype in `RelationshipProfiles.rpy` with overrides for Iria's post-crash interpretation tendencies (high boundary_violation sensitivity, words_are_cheap bias, changed_behavior receptivity). Replaced placeholder "alex" character.
  - Expanded `RelationshipResponseResolver.rpy` from 5 entries to 23 entries keyed to "iria" — covers rupture tags (boundary, value_conflict, neglect) and repair tags (apology, changed_behavior, truth_disclosure, boundary_renegotiation, care_maintenance) across all three condition bands, plus generic fallbacks.
  - Added `game/Scripts/SceneDefinitions.rpy` with character defines (Asuka, Yuki, Raven, Cooper, seminar instructor, Eli, Ginji), game-wide story flags, placeholder sprites and expressions for all Act 1-4 characters, and placeholder backgrounds for all locations (academy interiors, field, endings).
  - Wired all three Prologue choice points to the relationship system via `interpret_action`: prologue_tone (tease/direct/deflect), prologue_priority (iria/cabin/others), rupture_tone (calm/order/plead), plus the core value_conflict rupture event when Iria leaves.
  - Initialized Jack-Iria relationship at healthy baseline (trust 0.7, warmth 0.75, boundary_respect 0.7, motive_intelligibility 0.6, shared_reality 0.65) at Prologue start.
  - Sandbox now targets "iria" relationship instead of "alex".
  - Added `Docs/CompletionPlan.md` — full build plan for thesis prototype completion.

## 0.0.6.0

- **feat:** Prologue M1 (skimmer crash) integrated as playable script.
  - Added `game/Scripts/PrologueM1.rpy` (`label prologue_m1`) with Ren'Py-correct menus and audio paths under `game/audio/`.
  - Added `game/Scripts/PrologueDefinitions.rpy` for characters, ambience channel registration, transforms, and solid-color placeholder sprites/backgrounds until final art is imported.
  - Registered the `ambience` audio channel; placeholder silent `.ogg` clips generated for all referenced cues so the scene runs without missing-file errors.
  - Updated `game/script.rpy` start menu to call the prologue and adjusted the sample intro to use `scene black` (no missing placeholder art).
  - Synced `config.version`, `Docs/RelationshipSandboxGuide.md`, and `Docs/Assets.md`.

## 0.0.5.1

- **fix:** Wire trace logging into interpretation and sync docs.
  - Hooked `log_relationship_event(...)` into `interpret_action` in `RelationshipInterpretationAPI.rpy` so each interpreted action records before/after state and tags.
  - Synced `Docs/GDD.md` platform line with actual target platforms and ensured version history reflects previous feature commits.

## 0.0.5.0

- **feat:** Response resolution helpers and trace logging utilities.
  - Added `game/Scripts/RelationshipResponseResolver.rpy` with `resolve_response_key(rel_id, last_event_tags)` and a starter response table keyed by relationship id, interpretation tag, and condition band.
  - Wired the relationship sandbox in `game/script.rpy` to call `resolve_response_key` after sample actions and display the last response key for inspection.
  - Added `game/Scripts/RelationshipTraceLogging.rpy` with `log_relationship_event(...)`, `get_trace_events()`, and `clear_trace_events()`; hooked logging into `interpret_action` so each interpreted event records before/after state and tags.
  - Updated `Docs/RelationshipSandboxGuide.md` to document the response resolver and trace logging utilities.

## 0.0.4.0

- **feat:** Event classification and profile-aware interpretation helpers.

- **feat:** Event classification and profile-aware interpretation helpers.
  - Added `game/Scripts/RelationshipEventClassification.rpy` with `EventClassification` and `classify_event(...)` to turn action tags into rupture/repair categories plus base severity/quality.
  - Extended `RelationshipInterpretationAPI.rpy` so `interpret_action` calls `classify_event` and `get_relationship_profile`, then routes through `_apply_rupture_effects` and `_apply_repair_effects` to produce axis deltas, interpretation tags, scar/temporal updates.
  - Updated `Docs/RelationshipSandboxGuide.md` to document the classification module.

## 0.0.2.0

- **feat:** Relationship profile and archetype scaffold for interpretation.
  - Implemented `RelationshipProfile` archetype and per-character profile definitions in `game/Scripts/RelationshipProfiles.rpy`.
  - Added `get_relationship_profile(character_id)` helper used by interpretation helpers to read axis weights, rupture sensitivities, and repair receptivities.
  - Updated `Docs/RelationshipSandboxGuide.md` to include the profiles module in the file overview.

## 0.0.1.0

- **feat:** Relationship state scaffold and sandbox for testing.
  - Implemented `RelationshipState` data model (axes, outcome_state, process_mode, scars/caps, temporal trackers, recent_events) and helpers in `game/Scripts/RelationshipState.rpy`.
  - Added outcome and condition resolvers in `game/Scripts/RelationshipOutcomeRules.rpy`.
  - Created interpretive entrypoint `interpret_action` and internal `_apply_effect` scaffold in `game/Scripts/RelationshipInterpretationAPI.rpy`.
  - Updated `game/script.rpy` to offer a start-menu choice between the original intro and a `relationship_sandbox` label that displays key state fields and triggers sample actions.
  - Added `Docs/RelationshipSandboxGuide.md` to document how to use and extend the sandbox and relationship-state layer.

## 0.0.0.2

- **docs:** GDD reframed for Ren'Py-native implementation; minimal-additions rule; provenance.
  - Mechanics section: three buckets (Ren'Py-native, small extensions, deferred). Removed engine-agnostic/heavyweight “systems” framing; dialogue, gating, save/load as native + light helpers; relationship state object, event/interpretation helpers, profile table, response resolver as small Python layer; history compression, dev tools, separate trackers deferred.
  - Design taxonomy: rupture MVP minimum (four families, betrayal optional); disrespect as severity/context modifier; restitution optional/case-dependent; stable outcomes vs runtime condition bands (healthy/strained); naming fixed to PascalCase/snake_case per Ren'Py.
  - Implementation rule added to GDD and `.cursor/rules/renpy-standards.mdc`: native first, small helpers where needed, new subsystems only when necessary.
  - AI-Provenance-Log: entry for GDD/standards revision (user feedback: structural overbuilding, GDScript mismatch).

## 0.0.0.1

- **docs:** GDD mechanics section, MVP section, audit alignment, provenance entries.
  - Mechanics: explicit/implicit systems, enums, script outline, dependencies.
  - Overview, pillars, features filled with thesis design intent.
  - Care/maintenance labor in repair taxonomy; interpretation tag families tightened.
  - Feedback policy, scope/authoring constraints, validation and instrumentation.
  - MVP: conceptual conditions (minimum for thesis/framework), mechanical placeholder.
  - AI-Provenance-Log: audit feedback, GDD update, MVP section entries.

## 0.0.0.0

- Initial project setup (Ren'Py structure, GDD template, docs).
