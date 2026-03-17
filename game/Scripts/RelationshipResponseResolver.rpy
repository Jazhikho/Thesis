init python:

    _RESPONSE_TABLE = {
        ("alex", "rupture_boundary", "healthy"): "alex_boundary_rupture_healthy",
        ("alex", "rupture_boundary", "strained"): "alex_boundary_rupture_strained",
        ("alex", "rupture_boundary", "mixed"): "alex_boundary_rupture_mixed",
        ("alex", "repair_accountable_apology", "cautious_trust"): "alex_apology_cautious",
        ("alex", "care_maintenance_labor", "mixed"): "alex_care_maintenance_mixed",
    }


    def resolve_response_key(rel_id, last_event_tags):
        state = get_relationship_state(rel_id)
        condition = state.condition_band

        for tag in last_event_tags:
            key = (rel_id, tag, condition)
            label = _RESPONSE_TABLE.get(key)
            if label is not None:
                return label

        generic_key = (rel_id, "generic", condition)
        generic_label = _RESPONSE_TABLE.get(generic_key)
        if generic_label is not None:
            return generic_label

        return None

