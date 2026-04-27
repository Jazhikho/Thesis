init python:

    _RESPONSE_TABLE = {
        # Iria — rupture responses by condition band
        ("iria", "rupture_boundary", "healthy"): "iria_boundary_rupture_healthy",
        ("iria", "rupture_boundary", "strained"): "iria_boundary_rupture_strained",
        ("iria", "rupture_boundary", "mixed"): "iria_boundary_rupture_mixed",
        ("iria", "rupture_value_conflict", "healthy"): "iria_value_conflict_healthy",
        ("iria", "rupture_value_conflict", "strained"): "iria_value_conflict_strained",
        ("iria", "rupture_value_conflict", "mixed"): "iria_value_conflict_mixed",
        ("iria", "rupture_neglect", "strained"): "iria_neglect_strained",
        ("iria", "rupture_neglect", "mixed"): "iria_neglect_mixed",

        # Iria — repair responses by condition band
        ("iria", "repair_accountable_apology", "healthy"): "iria_apology_healthy",
        ("iria", "repair_accountable_apology", "strained"): "iria_apology_strained",
        ("iria", "repair_accountable_apology", "mixed"): "iria_apology_mixed",
        ("iria", "repair_changed_behavior", "strained"): "iria_changed_behavior_strained",
        ("iria", "repair_changed_behavior", "mixed"): "iria_changed_behavior_mixed",
        ("iria", "repair_truth_disclosure", "strained"): "iria_truth_disclosure_strained",
        ("iria", "repair_truth_disclosure", "mixed"): "iria_truth_disclosure_mixed",
        ("iria", "repair_boundary_renegotiation", "mixed"): "iria_boundary_renegotiation_mixed",
        ("iria", "care_maintenance_labor", "strained"): "iria_care_maintenance_strained",
        ("iria", "care_maintenance_labor", "mixed"): "iria_care_maintenance_mixed",

        # Iria — generic fallbacks by condition band
        ("iria", "generic", "healthy"): "iria_generic_healthy",
        ("iria", "generic", "strained"): "iria_generic_strained",
        ("iria", "generic", "mixed"): "iria_generic_mixed",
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

