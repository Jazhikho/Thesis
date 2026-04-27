init python:

    class RelationshipProfile(object):

        def __init__(
            self,
            archetype_id,
            description,
            axis_weights,
            rupture_sensitivity,
            repair_receptivity,
            interpretation_bias,
        ):
            self.archetype_id = archetype_id
            self.description = description
            self.axis_weights = axis_weights
            self.rupture_sensitivity = rupture_sensitivity
            self.repair_receptivity = repair_receptivity
            self.interpretation_bias = interpretation_bias


    _ARCTYPES = {}
    _CHARACTER_PROFILES = {}


    def _register_archetype(archetype_id, description, axis_weights, rupture_sensitivity, repair_receptivity, interpretation_bias):
        profile = RelationshipProfile(
            archetype_id=archetype_id,
            description=description,
            axis_weights=axis_weights,
            rupture_sensitivity=rupture_sensitivity,
            repair_receptivity=repair_receptivity,
            interpretation_bias=interpretation_bias,
        )
        _ARCTYPES[archetype_id] = profile


    def _register_character(character_id, archetype_id, overrides=None):
        if overrides is None:
            overrides = {}

        base_profile = _ARCTYPES.get(archetype_id)
        if base_profile is None:
            return

        axis_weights = dict(base_profile.axis_weights)
        rupture_sensitivity = dict(base_profile.rupture_sensitivity)
        repair_receptivity = dict(base_profile.repair_receptivity)
        interpretation_bias = dict(base_profile.interpretation_bias)

        axis_weights.update(overrides.get("axis_weights", {}))
        rupture_sensitivity.update(overrides.get("rupture_sensitivity", {}))
        repair_receptivity.update(overrides.get("repair_receptivity", {}))
        interpretation_bias.update(overrides.get("interpretation_bias", {}))

        profile = RelationshipProfile(
            archetype_id=archetype_id,
            description=overrides.get("description", base_profile.description),
            axis_weights=axis_weights,
            rupture_sensitivity=rupture_sensitivity,
            repair_receptivity=repair_receptivity,
            interpretation_bias=interpretation_bias,
        )
        _CHARACTER_PROFILES[character_id] = profile


    def initialize_relationship_profiles():
        if _ARCTYPES:
            return

        _register_archetype(
            archetype_id="guarded_survivor",
            description="Reads risk quickly; slow to trust again after boundary or betrayal ruptures.",
            axis_weights={
                "trust": 1.0,
                "warmth": 0.7,
                "boundary_respect": 1.0,
                "motive_intelligibility": 0.8,
                "shared_reality": 0.9,
            },
            rupture_sensitivity={
                "boundary_violation": 1.2,
                "betrayal": 1.3,
                "neglect": 1.0,
                "misunderstanding": 0.8,
                "value_conflict": 1.0,
            },
            repair_receptivity={
                "accountable_apology": 1.0,
                "truth_disclosure": 1.1,
                "changed_behavior": 1.3,
                "boundary_renegotiation": 1.2,
                "time_space": 0.9,
                "mediation": 1.0,
                "care_maintenance_labor": 0.9,
            },
            interpretation_bias={
                "impression_management": 1.2,
                "costly_signal": 0.8,
                "clear_pattern": 1.2,
                "broke_pattern": 0.8,
            },
        )

        _register_archetype(
            archetype_id="open_idealist",
            description="Starts warm and optimistic; deeply values shared reality and motive clarity.",
            axis_weights={
                "trust": 0.9,
                "warmth": 1.0,
                "boundary_respect": 0.8,
                "motive_intelligibility": 1.0,
                "shared_reality": 1.1,
            },
            rupture_sensitivity={
                "boundary_violation": 1.0,
                "betrayal": 1.2,
                "neglect": 1.1,
                "misunderstanding": 1.1,
                "value_conflict": 1.2,
            },
            repair_receptivity={
                "accountable_apology": 1.2,
                "truth_disclosure": 1.3,
                "changed_behavior": 1.1,
                "boundary_renegotiation": 1.0,
                "time_space": 0.9,
                "mediation": 1.1,
                "care_maintenance_labor": 1.0,
            },
            interpretation_bias={
                "genuine": 0.9,
                "words_are_cheap": 1.1,
                "timing_good": 0.9,
                "waited_too_long": 1.1,
            },
        )

        _register_archetype(
            archetype_id="conflict_avoidant_pragmatist",
            description="Prefers functional cooperation; avoids direct conflict; slow to engage deep repair conversations.",
            axis_weights={
                "trust": 0.9,
                "warmth": 0.7,
                "boundary_respect": 0.9,
                "motive_intelligibility": 0.8,
                "shared_reality": 0.9,
            },
            rupture_sensitivity={
                "boundary_violation": 1.1,
                "betrayal": 1.2,
                "neglect": 0.9,
                "misunderstanding": 0.9,
                "value_conflict": 1.0,
            },
            repair_receptivity={
                "accountable_apology": 1.0,
                "truth_disclosure": 1.0,
                "changed_behavior": 1.2,
                "boundary_renegotiation": 1.1,
                "time_space": 1.1,
                "mediation": 0.9,
                "care_maintenance_labor": 1.0,
            },
            interpretation_bias={
                "co_avoidance": 0.9,
                "guarded_functionality": 0.8,
                "actions_speak": 0.9,
                "words_are_cheap": 1.1,
            },
        )

        _register_archetype(
            archetype_id="proud_boundary_keeper",
            description="Confronts directly; reads restraint as control; values actions over words; highly sensitive to boundary violations and value conflicts.",
            axis_weights={
                "trust": 1.0,
                "warmth": 0.8,
                "boundary_respect": 1.2,
                "motive_intelligibility": 1.0,
                "shared_reality": 1.0,
            },
            rupture_sensitivity={
                "boundary_violation": 1.4,
                "betrayal": 1.1,
                "neglect": 0.9,
                "misunderstanding": 0.9,
                "value_conflict": 1.3,
            },
            repair_receptivity={
                "accountable_apology": 0.8,
                "truth_disclosure": 1.1,
                "changed_behavior": 1.3,
                "boundary_renegotiation": 1.2,
                "time_space": 1.0,
                "mediation": 0.8,
                "care_maintenance_labor": 1.0,
            },
            interpretation_bias={
                "impression_management": 1.3,
                "words_are_cheap": 1.2,
                "costly_signal": 0.8,
                "genuine": 0.9,
            },
        )

        _register_character(
            character_id="iria",
            archetype_id="proud_boundary_keeper",
            overrides={
                "description": "Iria Rodriguez. Post-crash, she reads Jack's restraint as abandonment disguised as procedure. She responds to proof-of-change far more than to apology, and she needs the story between them to be named clearly.",
                "axis_weights": {
                    "shared_reality": 1.1,
                },
                "repair_receptivity": {
                    "changed_behavior": 1.4,
                },
                "interpretation_bias": {
                    "words_are_cheap": 1.3,
                },
            },
        )


    def get_relationship_profile(character_id):
        initialize_relationship_profiles()
        profile = _CHARACTER_PROFILES.get(character_id)
        if profile is not None:
            return profile
        return _ARCTYPES.get("guarded_survivor")

