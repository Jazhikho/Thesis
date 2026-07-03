# AI Provenance Log

Use this log for significant AI-assisted artifacts in this repository.

## Entry Template

### YYYY-MM-DD - Tool / Model

- Task Purpose:
- Input Materials Used:
- AI Produced:
- Human Actions / Input (Accepted / Rejected / Changed):
- Validation Method:
- Final Approver (if approved):
- Commit Hash (added after commit following human review)

## Entries

### 2026-07-03 - Cursor (Composer)

- **Task Purpose:** Finalize release attribution, main-menu presentation, and audio cue consistency.
- **Input Materials Used:** User direction on music/sound credits; Kevin MacLeod track list; Freesound CC0 source filenames in `Docs/Assets.md`; existing `game/Scripts/Credits.rpy`, `game/options.rpy`, and `game/script.rpy`.
- **AI Produced:** Updated rolling credits with Kevin MacLeod and per-creator Freesound CC0 attributions; rebuilt `Docs/Assets.md` attribution tables; set `config.main_menu_music` to `ending_functional_music.ogg`; added `stop music` at `label start`; normalized cautious-trust ending music filename in `Endings.rpy`; main-menu cover art asset reference in `gui.rpy`.
- **Human Actions / Input (Accepted / Rejected / Changed):** User supplied music and sound credit requirements and requested main-menu music plus fade on game start.
- **Validation Method:** File review against in-game audio references and credits roll content.
- **Final Approver:** (pending)
- **Commit Hash:** (pending)

### 2026-07-03 - Codex

- **Task Purpose:** Prepare version 1 release materials and release builds from the current Ren'Py source-of-truth scripts.
- **Input Materials Used:** User release request; `CLAUDE.md`; current `game/Scripts/*.rpy`; `game/script.rpy`; `Docs/BranchMap.md`; `Docs/GDD.md`; existing master script and GDD `.docx` files; Ren'Py lint/compile output; pytest output.
- **AI Produced:** Regenerated both master script `.docx` files from current Ren'Py scripts with a story-flow chart and canonical source appendix; updated `Docs/GDD.md` and `Docs/WhatWeLeftThereGDD.docx`; set release metadata to version 1.0; removed an obsolete GUI image-manipulator warning; converted the credits to a timed scrolling roll over the end credits track; created a zoomed-out 16:9 main-menu cover background from the existing cover art; normalized cautious-trust ending music filename/script reference; prepared release notes.
- **Human Actions / Input (Accepted / Rejected / Changed):** User requested source-of-truth document sync, last-minute release checks, clean commit, and Butler upload to itch.io for Windows and Web. Human review and final approval remain pending until release verification.
- **Validation Method:** Ren'Py lint, Ren'Py compile, Python relationship outcome tests, document structural validation, and release build/upload checks.
- **Final Approver:** (pending)
- **Commit Hash:** (pending)

### 2026-07-03 - Codex

- **Task Purpose:** Apply the no-editorial-narration standard to `Endings.rpy` so ending outcomes are shown through dialogue, blocking, documents, and visible behavior.
- **Input Materials Used:** User follow-up request; `CLAUDE.md`; `game/Scripts/Endings.rpy`; `game/Scripts/Day4Hearing.rpy`; `VERSION.md`; `game/options.rpy`.
- **AI Produced:** Removed relationship-state summary narration from the ending epilogue; preserved institutional determination and search-status facts; updated version metadata.
- **Human Actions / Input (Accepted / Rejected / Changed):** User requested the ending be held to the same standards as the Day 4 hearing. Human review, acceptance, rejection, and final approval remain pending.
- **Validation Method:** Ren'Py validation and Python test suite after edits.
- **Final Approver:** (pending)
- **Commit Hash:** (pending)

### 2026-07-03 - Codex

- **Task Purpose:** Check `Day4Hearing.rpy` against `Day1Briefing.rpy` for branch continuity, fill incomplete hearing dialogue, and remove narrative glosses/recaps from the Day 4 hearing scene.
- **Input Materials Used:** User request; `CLAUDE.md`; `game/Scripts/Day1Briefing.rpy`; `game/Scripts/Day4Hearing.rpy`; `game/Scripts/Day3Evening.rpy`; `game/Scripts/Endings.rpy`; `game/Scripts/SceneDefinitions.rpy`; `VERSION.md`.
- **AI Produced:** Revised Day 4 hearing dialogue and record checks for Day 1 briefing branches/subchoices; completed incomplete uncertainty-branch dialogue; replaced recap/editorial narration with observable behavior/action and formal hearing questions; updated version metadata.
- **Human Actions / Input (Accepted / Rejected / Changed):** User requested the consistency check and prose cleanup. Human review, acceptance, rejection, and final approval remain pending.
- **Validation Method:** Ren'Py validation and Python test suite after edits.
- **Final Approver:** (pending)
- **Commit Hash:** (pending)

### 2026-06-07 - Codex

- **Task Purpose:** Fix release-blocking runtime crashes caused by missing relationship-system API definitions during playthrough.
- **Input Materials Used:** User-provided traceback screenshots; current Ren'Py scripts; local Ren'Py lint/compile/test output; orphaned `Relationship*.rpyc.bak` files as evidence that relationship-system bytecode had been removed from active loading.
- **AI Produced:** Added `game/Scripts/RelationshipRuntimeCompat.rpy`, a minimal compatibility layer defining `RelationshipState`, `OutcomeState`, `relationships`, `ensure_relationship_state`, `get_relationship_state`, `interpret_action`, `resolve_outcome_state`, `recompute_relational_condition`, and `resolve_response_key`. The layer preserves story flow and state-gated scene structure without restoring the full prototype system.
- **Human Actions / Input (Accepted / Rejected / Changed):** User requested minimal fixes that keep the story intact and remove/non-use broken machinery where appropriate. Human review and approval remain pending.
- **Validation Method:** Ren'Py compile; Ren'Py lint; temporary Ren'Py testcase executed the compatibility API successfully, then the test file and generated bytecode were removed.
- **Final Approver:** (pending)
- **Commit Hash:** (pending)

### 2026-06-07 - Codex Runtime Hotfix

- **Task Purpose:** Fix a Day 1 briefing crash reported from the 1.0 build after the scene attempted to return into the later story sequence.
- **Input Materials Used:** User-provided Ren'Py traceback screenshot; `game/Scripts/Day1Briefing.rpy`; release package copy under `ReleaseUpload/WhatWeLeftThere-1.0-win/`.
- **AI Produced:** Removed trailing null-byte padding from `Day1Briefing.rpy` in source and release package copies; updated release notes.
- **Human Actions / Input (Accepted / Rejected / Changed):** User reported the crash and asked whether it might affect all post-briefing scenes. Human review and final release approval remain pending.
- **Validation Method:** Scanned all `.rpy` files for embedded null bytes; ran Ren'Py compile and lint on source; ran packaged lint on the release folder; pushed patched build to itch.io with Butler.
- **Final Approver:** (pending)
- **Commit Hash:** (pending)

### 2026-06-07 - Codex Built-In Image Generation

- **Task Purpose:** Create dedicated final-scene background art for the three missing ending locations so all four endings have appropriate scene-specific visuals.
- **Input Materials Used:** User request; existing background art in `game/images/` for style matching; `Docs/RenpyAudit.md` ending-background requirements; `game/Scripts/Endings.rpy` scene context; `game/Scripts/SceneDefinitions.rpy` background definitions.
- **AI Produced:** Three 1536x1024 RGB PNG visual novel backgrounds: `game/images/bg_ending_walkway.png` (clear post-rain covered walkway for renewed/cautious trust), `game/images/bg_ending_quiet_room.png` (records-desk administrative corridor for functional cooperation), and `game/images/bg_ending_transit_platform.png` (empty intra-campus transit platform for distance). Also updated `SceneDefinitions.rpy`, `VERSION.md`, `game/options.rpy`, and `Docs/Assets.md` to reference and document the new assets.
- **Human Actions / Input (Accepted / Rejected / Changed):** User requested the three missing ending backgrounds and specified they should match existing background art and fit the scenes. Human review, acceptance, rejection, and release/licensing approval remain pending.
- **Validation Method:** Compared against existing background style via contact sheets; verified all three final PNGs are 1536x1024 RGB and stored under `game/images/` with filenames referenced by the ending scene definitions.
- **Final Approver:** (pending)
- **Commit Hash:** (pending)

### 2026-03-29 - Cursor (Agent)

- **Task Purpose:** Integrate user-authored Ren'Py prologue script (`label prologue_m1`) into the Thesis game with valid syntax, audio routing, and start-menu access.
- **Input Materials Used:** User-provided scene script (dialogue, menus, scene/show/sound directives); existing `game/script.rpy`, `game/options.rpy`, Ren'Py project layout; `Docs/RelationshipSandboxGuide.md`, `VERSION.md`, `Docs/Assets.md`.
- **AI Produced:** `game/Scripts/PrologueM1.rpy` (flattened invalid nested menus; narrator lines for choice framing; `silence_beat` / `other_students` character tags; `audio/` path prefixes; `play sound` / `play ambience`); `game/Scripts/PrologueDefinitions.rpy` (characters, `ambience` channel registration, transforms `offscreenleft`/`offscreenright`, solid placeholders, prologue `default` flags); silent placeholder `.ogg` files under `game/audio/` via ffmpeg; `game/script.rpy` start menu wiring (`call prologue_m1` + `jump start`) and sample intro uses `scene black`; documentation and version bumps (`config.version` 0.0.6.0, `VERSION.md`, `RelationshipSandboxGuide.md`, `Assets.md`).
- **Human Actions / Input:** User supplied the full prologue text and structure; final art/audio replacement and relationship-system hooks to prologue choices remain for the human team.
- **Validation Method:** Static review of Ren'Py syntax and paths; runtime verification recommended via Ren'Py launcher (project not compiled in this environment).
- **Final Approver:** (pending)
- **Commit Hash:** (pending)

### 2025-03-15 - Cursor (Agent)

- **Task Purpose:** Set up the Thesis folder for a Ren'Py game using Cursor project rules adapted for Ren'Py.
- **Input Materials Used:** User rules (project layout, file/folder naming, docs, git, testing); existing `game/` contents and `.gitignore`; Ren'Py conventions (Feniks/organizing, official docs).
- **AI Produced:** Folder structure (`game/Scripts/`, `game/Resources/`, `Docs/`, `Tests/` with .gitkeep where empty); `.gitattributes` for binary assets (images, audio); `.cursor/rules/renpy-standards.mdc` (Ren'Py coding standards); `README.md`; `Docs/GDD.md`, `Docs/Assets.md`; `LICENSE` placeholder; `.gitignore` updated with `.vscode/`, `.idea/`.
- **Human Actions / Input:** Rejected creation of Resources folder (audio and images act as Ren'pY native resource folders), rejected gitattributes (LFS to be avoided). Modified renpy-standards to reflect this, and to add the prinicple of minimal edits to the standards. Modified file structure, added language support and distribution sections. GDD accepted as a template. 
- **Validation Method:** Manual review of created paths and file contents; Ren'Py project still launches from existing `game/` core files.
- **Final Approver:** Christopher B. Del Gesso
- **Commit Hash**: 961b7614c67ccdd39ff553309128b20e17c2b3a0

### 2026-03-15 - Cursor (Agent)

- **Task Purpose:** Draft a GDD section that identifies mechanics required by the prototype GDD framework: explicit systems from the framework, implicit systems needed to support them, basic script descriptions (enumerations and functions), and script dependencies. No commit requested; log in provenance only.
- **Input Materials Used:** `Docs/ThesisDraft.md` (framework: state model, rupture types, repair affordances, outcomes, interpretation engine, feedback policy, authoring strategy); `Docs/RelationshipRepairSystemSpecs.md` (architecture, core systems, data model, enums, cross-system flows, response cascades); existing `Docs/GDD.md`.
- **AI Produced:** New section “Mechanics Required by the Prototype GDD Framework” in `Docs/GDD.md`: tables of explicit systems (State Machine, Event Mapper, Interpretation Engine, History/Pattern Tracker, Process Mode Tracker, Repair Affordance, Response Resolver, Narrative Gate Evaluator, Character Profile Store, Save/Load, Debug/Authoring) and implicit systems (game/narrative interface, scene/variant selection, content/archetype registry, rupture–repair compatibility, state derivation/outcome rules); outline of shared enums (RuptureType, RepairStrategy, OutcomeState, ProcessMode, InterpretationTag, state vector axes) and per-script responsibilities/functions; dependency summary and data-flow paragraph. Reference in GDD updated to `RelationshipRepairSystemSpecs.md` and `ThesisDraft.md`.
- **Human Actions / Input:** Not yet committed; user requested no commit. Pending: human review and approval of GDD section and provenance entry.
- **Validation Method:** Manual review of GDD against thesis draft and system spec; consistency of system names and flow with RelationshipRepairSystemSpecs §4–§7.
- **Final Approver:** Christopher B. Del Gesso
- **Commit Hash:** abcfb0e5fc784609f492853c57d00f2216a4947c

### 2026-03-15 - Cursor (Agent) — GDD update from audit feedback

- **Task Purpose:** Address audit feedback so the GDD captures full thesis design intent: fill top-level framing, add missing repair affordance, add feedback policy and scope/validation sections, tighten interpretation tags. Mark audit as user-provided feedback in provenance; add a new entry documenting this update.
- **Input Materials Used:** User-provided audit summary (above); `Docs/GDD.md`; thesis design intent from `Docs/ThesisDraft.md`.
- **AI Produced:** (1) **Overview:** Replaced placeholders with thesis-aligned summary (eudaimonic play, anti-optimization, stateful variation, non-restorative outcomes, authorability). (2) **Core pillars:** Four explicit pillars—repair over approval, interpretation over right answers, non-restorative outcomes valid, authorable stateful variation. (3) **Features:** Bullet list of relationship state model, rupture/repair taxonomy (including care/maintenance labor), interpretation layer, repair affordances and response resolution, narrative gating and scene variants, scope constraints. (4) **Care/maintenance labor:** Added to RepairStrategy enum (`care_maintenance_labor`) and to Repair Affordance System table and features. (5) **Interpretation tags:** InterpretationTag enum and Interpretation Engine table now explicitly name thesis tag families (voluntariness, perceived_accountability, congruence_with_prior_behavior, shared_reality_increase/decrease). (6) **Feedback policy:** New subsection specifying no visible meters/percentages/right-answer loops; permitted channels (tone, cooperation, scene availability, silence/friction, ending texture). (7) **Scope and authoring constraints:** New subsection (one or two relationships, mostly linear, bounded tags, persistent outcomes, reconverging scene families). (8) **Validation and instrumentation:** New subsection (evaluation dimensions: distinguish attempt vs outcome, legible non-restorative endings, reduced obvious optimization, manageable content; self-report + trace data). (9) **Provenance:** User-provided feedback audit entry and this update entry.
- **Human Actions / Input:** User provided audit; requested feedback marked as user-provided (no review needed for that entry) and a new entry noting update details.
- **Validation Method:** Cross-check GDD against audit checklist; ensure care_maintenance_labor, feedback policy, scope, validation, and tag families are present and aligned with thesis language.
- **Final Approver:** N/A (draft; no review required for this entry)
- **Commit Hash:** abcfb0e5fc784609f492853c57d00f2216a4947c

### 2026-03-15 - Cursor (Agent) — GDD MVP section and provenance

- **Task Purpose:** Add an MVP section to the GDD with a conceptual subsection (minimum conditions for thesis/framework) and a mechanical subsection left blank; add a provenance entry. End state is draft; no review needed for this entry.
- **Input Materials Used:** User request; `Docs/GDD.md`; thesis/framework conditions implied by pillars and scope.
- **AI Produced:** GDD: new section “MVP (minimum viable prototype)” with (1) **Conceptual:** seven conditions that must hold at minimum (repair not approval, interpretation in the loop, non-restorative outcomes legible, multi-axis state, feedback policy, bounded scope, authorability) and a closing sentence that the prototype does not minimally satisfy the thesis if any fail; (2) **Mechanical MVP:** placeholder “To be completed in the first development meeting.” Provenance: this entry.
- **Human Actions / Input:** User requested MVP section (conceptual + mechanical blank), provenance entry, draft state, no review needed; verification = first development meeting; placeholder for hash.
- **Validation Method:** Completing the GDD (including mechanical MVP) in the first development meeting. Commit hash when verified: [fill when GDD completed in first development meeting]
- **Final Approver:** N/A (draft; no review required for this entry)
- **Commit Hash:** abcfb0e5fc784609f492853c57d00f2216a4947c

### 2026-03-15 - Cursor (Agent) — GDD Ren'Py reframe and minimal-additions alignment

- **Task Purpose:** Reframe GDD implementation for Ren'Py and minimal-additions discipline per user feedback: fix GDScript naming mismatch, collapse heavyweight “systems” into three buckets (native / small extensions / deferred), tighten taxonomy (rupture families, restitution optional, stable outcomes vs condition bands), add implementation rule to GDD and renpy-standards.
- **Input Materials Used:** User-provided feedback (structural overbuilding, engine-agnostic framing, GDScript leftover; three-bucket recommendation; disrespect as modifier; restitution optional; outcome bands; implementation-rule phrasing); `Docs/GDD.md`; `.cursor/rules/renpy-standards.mdc`.
- **AI Produced:** GDD: replaced Explicit/Implicit systems and per-script subsections with “Implementation rule (Ren'Py-native, minimal additions)” and “Implementation in three buckets” (1. Ren'Py-native: dialogue, menus, gating, scene variants, save/load as labels/variables/conditions; 2. Small extensions: relationship state object, event classification + interpretation helpers, profile/archetype table, response resolver; 3. Deferred: history compression, simulators/visualizers/trace viewers, separate registry/trackers). Design taxonomy: RuptureType MVP minimum + disrespect as modifier; RepairStrategy with restitution optional/case-dependent; stable outcomes vs runtime condition bands (healthy/strained); naming PascalCase/snake_case per Ren'Py. “How the pieces fit together” simplified to native flow + helpers. Ren'Py standards: new “Implementation discipline (minimal additions)” section with same rule.
- **Human Actions / Input:** User supplied audit-style feedback; requested version and provenance update and doc-only commit.
- **Validation Method:** Consistency with minimal-edits standard and Ren'Py-native framing; taxonomy aligned with thesis (four rupture families, optional betrayal/restitution, distinct endpoints).
- **Final Approver:** (pending)
- **Finalization Hash:** [To be filled in when GDD is finalized by human devs]
- **Commit Hash:** 0c1008bfb0456683d2e3a3c615676abf66aa7aa5

### 2026-03-16 - Cursor (Agent) — Relationship state system scaffold, profiles, classification, interpretation, response resolution, trace logging, and sandbox

- **Task Purpose:** Implement a first-pass scaffold of the thesis-aligned relationship state system in Ren'Py (runtime-only state, scars/caps, temporal trackers, outcome/condition resolvers), add a relationship sandbox entry point for mechanic-focused “what if” testing, and extend the system with profile/archetype data, event classification, and interpretation helpers to support thesis-aligned repair trajectories.
- **Input Materials Used:** `Docs/GDD.md` (Mechanics / Implementation in three buckets / taxonomy sections); `Docs/RelationshipRepairSystemSpecs.md` (relationship state, interpretation, outcomes, constraints); `Docs/ThesisDraft.md` where relevant; plan file `relationship-state-system-design_fd378762.plan.md`.
- **AI Produced:** New scripts in `game/Scripts/`: `RelationshipState.rpy` (RelationshipState data model with axes, outcome_state, process_mode, caps, locked_outcomes, hard_break_flags, active_boundaries, scar_tags, temporal proof-of-change fields, recent_events; helpers like get_relationship_state, is_outcome, has_unresolved_ruptures; `default relationships = {}`); `RelationshipInterpretationAPI.rpy` (`interpret_action` entrypoint that now calls `classify_event` and `get_relationship_profile`, `_classify_and_interpret_action` that routes through `_apply_rupture_effects` and `_apply_repair_effects`, internal `_apply_effect` that mutates axes within caps, applies scars/temporal updates, maintains unresolved_ruptures and recent_events, then calls outcome/condition resolvers, and `log_relationship_event(...)`); `RelationshipOutcomeRules.rpy` (`resolve_outcome_state` and `recompute_relational_condition` using axis bands, caps, hard_break/probation flags, and locked outcomes, plus `_axis_band`); `RelationshipProfiles.rpy` (`RelationshipProfile` archetype definitions, character profile inheritance from archetypes, `get_relationship_profile(character_id)` helper and default profile for `"alex"`); `RelationshipEventClassification.rpy` (`EventClassification` and `classify_event(...)` to turn action tags and context into rupture/repair categories with base severity/quality); `RelationshipResponseResolver.rpy` (`resolve_response_key(rel_id, last_event_tags)` and a starter response table keyed by relationship id, interpretation tag, and condition band); `RelationshipTraceLogging.rpy` (`log_relationship_event(...)`, `get_trace_events()`, `clear_trace_events()` with bounded in-memory trace storage). Updated `game/script.rpy` so `label start` offers a choice between `play_intro` (original Ren'Py sample intro) and `relationship_sandbox`, implemented `relationship_sandbox` as a menu-driven testing label for a sample relationship `"alex"` that displays key state fields, calls `interpret_action`, shows the last response key via `resolve_response_key`, and supports reset. Updated `Docs/RelationshipSandboxGuide.md` to describe the relationship files, including profiles, classification, response resolution, and trace logging modules.
- **Human Actions / Input:** User requested implementation of the relationship state system per attached plan and emphasized per-playthrough state (no `persistent`), interpretive entrypoints (no direct numeric mutators), scars/caps/constraints, temporal proof-of-change, and a sandbox/debug layer for isolated mechanics testing. Human review and tuning still required for `_classify_and_interpret_action` logic, per-character outcome rules, thresholds, and narrative integration.
- **Validation Method:** Project loads with new scripts; Ren'Py start menu routes correctly to intro or sandbox; basic state fields update in sandbox without errors. Further validation to come from manual sandbox experiments and later story integration tests.
- **Final Approver:** (pending)
- **Commit Hash:** d4022427801cb64c63c05327ed63f7507111c59a
