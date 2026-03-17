init python:

    class EventClassification(object):

        def __init__(
            self,
            rupture_type=None,
            repair_strategy=None,
            base_severity=0.0,
            base_quality=0.0,
        ):
            self.rupture_type = rupture_type
            self.repair_strategy = repair_strategy
            self.base_severity = base_severity
            self.base_quality = base_quality


    def classify_event(action_id, action_tags, context_tags):
        if "rupture_boundary" in action_tags:
            return EventClassification(
                rupture_type="boundary_violation",
                base_severity=_severity_from_context(context_tags, default_value=0.5),
            )

        if "rupture_betrayal" in action_tags:
            return EventClassification(
                rupture_type="betrayal",
                base_severity=_severity_from_context(context_tags, default_value=0.7),
            )

        if "rupture_neglect" in action_tags:
            return EventClassification(
                rupture_type="neglect",
                base_severity=_severity_from_context(context_tags, default_value=0.4),
            )

        if "rupture_misunderstanding" in action_tags:
            return EventClassification(
                rupture_type="misunderstanding",
                base_severity=_severity_from_context(context_tags, default_value=0.3),
            )

        if "rupture_value_conflict" in action_tags:
            return EventClassification(
                rupture_type="value_conflict",
                base_severity=_severity_from_context(context_tags, default_value=0.4),
            )

        if "repair_accountable_apology" in action_tags:
            return EventClassification(
                repair_strategy="accountable_apology",
                base_quality=_quality_from_context(context_tags, default_value=0.5),
            )

        if "repair_truth_disclosure" in action_tags:
            return EventClassification(
                repair_strategy="truth_disclosure",
                base_quality=_quality_from_context(context_tags, default_value=0.6),
            )

        if "repair_changed_behavior" in action_tags:
            return EventClassification(
                repair_strategy="changed_behavior",
                base_quality=_quality_from_context(context_tags, default_value=0.7),
            )

        if "repair_boundary_renegotiation" in action_tags:
            return EventClassification(
                repair_strategy="boundary_renegotiation",
                base_quality=_quality_from_context(context_tags, default_value=0.6),
            )

        if "repair_time_space" in action_tags:
            return EventClassification(
                repair_strategy="time_space",
                base_quality=_quality_from_context(context_tags, default_value=0.4),
            )

        if "repair_mediation" in action_tags:
            return EventClassification(
                repair_strategy="mediation",
                base_quality=_quality_from_context(context_tags, default_value=0.5),
            )

        if "care_maintenance" in action_tags:
            return EventClassification(
                repair_strategy="care_maintenance_labor",
                base_quality=_quality_from_context(context_tags, default_value=0.4),
            )

        return EventClassification()


    def _severity_from_context(context_tags, default_value):
        if "high_impact" in context_tags or "public" in context_tags:
            return 0.8
        if "low_stakes" in context_tags:
            return 0.3
        return default_value


    def _quality_from_context(context_tags, default_value):
        if "high_effort" in context_tags or "costly" in context_tags:
            return 0.8
        if "low_effort" in context_tags or "impression_management" in context_tags:
            return 0.3
        return default_value

