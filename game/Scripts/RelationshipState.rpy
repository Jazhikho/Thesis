init python:

    class OutcomeState(object):
        RENEWED_TRUST = "renewed_trust"
        CAUTIOUS_TRUST = "cautious_trust"
        FUNCTIONAL_COOPERATION = "functional_cooperation"
        DISTANCE = "distance"
        TERMINATION = "termination"


    class ProcessMode(object):
        NORMAL = "normal"
        CO_REFLECTION = "co_reflection"
        CO_BROODING = "co_brooding"
        CO_AVOIDANCE = "co_avoidance"
        UNILATERAL_PROCESSING = "unilateral_processing"
        GUARDED_FUNCTIONALITY = "guarded_functionality"


    class RelationshipState(object):

        def __init__(self, rel_id):
            self.id = rel_id

            self.trust = 0.0
            self.warmth = 0.0
            self.boundary_respect = 0.0
            self.motive_intelligibility = 0.0
            self.shared_reality = 0.0

            self.outcome_state = OutcomeState.CAUTIOUS_TRUST
            self.process_mode = ProcessMode.NORMAL

            self.trust_cap = 1.0
            self.warmth_cap = 1.0
            self.boundary_respect_cap = 1.0
            self.motive_intelligibility_cap = 1.0
            self.shared_reality_cap = 1.0

            self.locked_outcomes = set()
            self.hard_break_flags = set()
            self.active_boundaries = set()
            self.scar_tags = set()

            self.probation_until = None
            self.consistency_streaks = {}
            self.unresolved_ruptures = []
            self.repair_attempts_since_last_rupture = 0
            self.days_since_last_boundary_violation = 0
            self.proof_of_change_score = 0.0

            self.recent_events = []
            self.condition_band = None


    def ensure_relationship_state(rel_id):
        state = relationships.get(rel_id)
        if state is None:
            state = RelationshipState(rel_id)
            relationships[rel_id] = state
        return state


    def get_relationship_state(rel_id):
        return ensure_relationship_state(rel_id)


    def is_outcome(rel_id, outcome_state):
        state = ensure_relationship_state(rel_id)
        return state.outcome_state == outcome_state


    def has_unresolved_ruptures(rel_id):
        state = ensure_relationship_state(rel_id)
        return len(state.unresolved_ruptures) > 0


    def is_relationship_on_probation(rel_id):
        state = ensure_relationship_state(rel_id)
        return state.probation_until is not None


    def get_condition_band(rel_id):
        state = ensure_relationship_state(rel_id)
        return state.condition_band


default relationships = {}

