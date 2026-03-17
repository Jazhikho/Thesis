init python:

    def resolve_outcome_state(rel_id):
        state = get_relationship_state(rel_id)

        if OutcomeState.TERMINATION in state.locked_outcomes:
            state.outcome_state = OutcomeState.TERMINATION
            return

        trust_band = _axis_band(state.trust)
        warmth_band = _axis_band(state.warmth)
        boundary_band = _axis_band(state.boundary_respect)

        has_hard_break = "no_renewed_trust" in state.hard_break_flags
        on_probation = state.probation_until is not None

        if trust_band == "high" and warmth_band == "high" and boundary_band != "low" and not has_hard_break and not on_probation:
            if OutcomeState.RENEWED_TRUST not in state.locked_outcomes:
                state.outcome_state = OutcomeState.RENEWED_TRUST
                return

        if trust_band == "medium" or on_probation:
            state.outcome_state = OutcomeState.CAUTIOUS_TRUST
            return

        if trust_band == "low" and warmth_band == "low":
            state.outcome_state = OutcomeState.DISTANCE
            return

        state.outcome_state = OutcomeState.FUNCTIONAL_COOPERATION


    def recompute_relational_condition(rel_id):
        state = get_relationship_state(rel_id)

        trust_band = _axis_band(state.trust)
        warmth_band = _axis_band(state.warmth)

        if trust_band == "high" and warmth_band == "high":
            state.condition_band = "healthy"
        elif trust_band == "low" and warmth_band == "low":
            state.condition_band = "strained"
        else:
            state.condition_band = "mixed"


    def _axis_band(value):
        if value >= 0.7:
            return "high"
        if value <= 0.3:
            return "low"
        return "medium"

