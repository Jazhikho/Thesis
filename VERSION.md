# Version history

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
