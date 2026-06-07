# Minimal relationship runtime used by story scripts.
# The fuller prototype files are not present as source in this build; keep this
# layer small and predictable so relationship calls cannot break scene flow.

init -20 python:

    class OutcomeState:
        RENEWED_TRUST = "RENEWED_TRUST"
        CAUTIOUS_TRUST = "CAUTIOUS_TRUST"
        FUNCTIONAL_COOPERATION = "FUNCTIONAL_COOPERATION"
        DISTANCE = "DISTANCE"


    class RelationshipState:
        def __init__(self, rel_id):
            self.rel_id = rel_id
            self.trust = 0.5
            self.warmth = 0.5
            self.boundary_respect = 0.7
            self.motive_intelligibility = 0.5
            self.shared_reality = 0.75
            self.outcome_state = OutcomeState.RENEWED_TRUST
            self.condition_band = "healthy"
            self.trust_cap = 1.0
            self.warmth_cap = 1.0
            self.unresolved_ruptures = []
            self.proof_of_change_score = 0.0
            self.recent_events = []


    def _clamp(value, low=0.0, high=1.0):
        return max(low, min(high, value))


    def ensure_relationship_state(rel_id):
        if rel_id not in relationships:
            relationships[rel_id] = RelationshipState(rel_id)
        return relationships[rel_id]


    def get_relationship_state(rel_id):
        return ensure_relationship_state(rel_id)


    def interpret_action(rel_id, event_id, action_tags=None, context_tags=None):
        state = ensure_relationship_state(rel_id)
        action_tags = action_tags or []
        context_tags = context_tags or []

        impact = 1.0
        if "high_impact" in context_tags:
            impact += 0.5
        if "high_effort" in context_tags or "costly" in context_tags:
            impact += 0.25
        if "public" in context_tags:
            impact += 0.1

        for tag in action_tags:
            if tag.startswith("rupture_"):
                state.trust -= 0.08 * impact
                state.warmth -= 0.06 * impact
                state.shared_reality -= 0.05 * impact
                if tag == "rupture_boundary":
                    state.boundary_respect -= 0.1 * impact
                elif tag == "rupture_value_conflict":
                    state.motive_intelligibility -= 0.08 * impact
                elif tag == "rupture_neglect":
                    state.warmth -= 0.04 * impact
                state.unresolved_ruptures.append(event_id)

            elif tag in ("care_maintenance", "repair_truth_disclosure", "repair_boundary_renegotiation", "repair_time_space", "repair_accountable_apology"):
                state.proof_of_change_score += 0.1 * impact
                if tag == "care_maintenance":
                    state.warmth += 0.06 * impact
                    state.trust += 0.03 * impact
                elif tag == "repair_truth_disclosure":
                    state.shared_reality += 0.08 * impact
                    state.motive_intelligibility += 0.06 * impact
                    state.trust += 0.04 * impact
                elif tag == "repair_boundary_renegotiation":
                    state.boundary_respect += 0.08 * impact
                    state.trust += 0.04 * impact
                elif tag == "repair_time_space":
                    state.boundary_respect += 0.04 * impact
                elif tag == "repair_accountable_apology":
                    state.motive_intelligibility += 0.06 * impact
                    state.trust += 0.04 * impact
                if state.unresolved_ruptures:
                    state.unresolved_ruptures.pop(0)

        state.trust = _clamp(state.trust, 0.0, state.trust_cap)
        state.warmth = _clamp(state.warmth, 0.0, state.warmth_cap)
        state.boundary_respect = _clamp(state.boundary_respect)
        state.motive_intelligibility = _clamp(state.motive_intelligibility)
        state.shared_reality = _clamp(state.shared_reality)
        state.proof_of_change_score = _clamp(state.proof_of_change_score)

        state.recent_events.append({
            "id": event_id,
            "tags": list(action_tags),
            "context": list(context_tags),
        })
        state.recent_events = state.recent_events[-10:]

        recompute_relational_condition(rel_id)
        resolve_outcome_state(rel_id)
        return state


    def recompute_relational_condition(rel_id):
        state = ensure_relationship_state(rel_id)
        if state.trust >= 0.45 and state.shared_reality >= 0.4:
            state.condition_band = "healthy"
        elif state.trust >= 0.2:
            state.condition_band = "strained"
        else:
            state.condition_band = "fractured"
        return state.condition_band


    def resolve_outcome_state(rel_id):
        state = ensure_relationship_state(rel_id)
        if state.trust >= 0.5 and state.warmth >= 0.4 and state.shared_reality >= 0.45:
            state.outcome_state = OutcomeState.RENEWED_TRUST
        elif state.trust >= 0.35:
            state.outcome_state = OutcomeState.CAUTIOUS_TRUST
        elif state.trust >= 0.18 and state.warmth >= 0.18:
            state.outcome_state = OutcomeState.FUNCTIONAL_COOPERATION
        else:
            state.outcome_state = OutcomeState.DISTANCE
        return state.outcome_state


    def resolve_response_key(rel_id, last_event_tags=None):
        state = ensure_relationship_state(rel_id)
        last_event_tags = last_event_tags or []
        if any(tag.startswith("rupture_") for tag in last_event_tags):
            return "rupture_" + state.condition_band
        if last_event_tags:
            return "repair_" + state.condition_band
        return "neutral_" + state.condition_band


default relationships = {}
