init python:

    _TRACE_ENABLED = True
    _TRACE_EVENTS = []


    def log_relationship_event(rel_id, action_id, resolved_deltas, resolved_tags, before_state, after_state):
        if not _TRACE_ENABLED:
            return

        entry = {
            "rel_id": rel_id,
            "action_id": action_id,
            "deltas": resolved_deltas,
            "tags": list(resolved_tags),
            "before": {
                "trust": before_state.trust,
                "warmth": before_state.warmth,
                "boundary_respect": before_state.boundary_respect,
                "motive_intelligibility": before_state.motive_intelligibility,
                "shared_reality": before_state.shared_reality,
                "outcome_state": before_state.outcome_state,
                "condition_band": before_state.condition_band,
            },
            "after": {
                "trust": after_state.trust,
                "warmth": after_state.warmth,
                "boundary_respect": after_state.boundary_respect,
                "motive_intelligibility": after_state.motive_intelligibility,
                "shared_reality": after_state.shared_reality,
                "outcome_state": after_state.outcome_state,
                "condition_band": after_state.condition_band,
            },
        }

        _TRACE_EVENTS.append(entry)
        if len(_TRACE_EVENTS) > 100:
            _TRACE_EVENTS.pop(0)


    def get_trace_events():
        return list(_TRACE_EVENTS)


    def clear_trace_events():
        _TRACE_EVENTS[:] = []

