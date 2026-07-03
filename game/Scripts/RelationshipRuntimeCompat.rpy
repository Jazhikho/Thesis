# Minimal relationship runtime used by story scripts.
# Axes are adjusted directly by choice effects; outcome_state is derived once
# before endings via weighted similarity scoring across all five axes.

init -20 python:

    import RelationshipOutcomeLogic as relationship_outcome_logic

    class OutcomeState:
        RENEWED_TRUST = relationship_outcome_logic.OUTCOME_RENEWED_TRUST
        CAUTIOUS_TRUST = relationship_outcome_logic.OUTCOME_CAUTIOUS_TRUST
        FUNCTIONAL_COOPERATION = relationship_outcome_logic.OUTCOME_FUNCTIONAL_COOPERATION
        DISTANCE = relationship_outcome_logic.OUTCOME_DISTANCE


    RELATIONSHIP_AXES = relationship_outcome_logic.AXIS_NAMES


    class RelationshipState:
        def __init__(self, rel_id):
            self.rel_id = rel_id
            self.trust = 0.5
            self.warmth = 0.5
            self.boundary_respect = 0.7
            self.motive_intelligibility = 0.5
            self.shared_reality = 0.75
            self.outcome_state = OutcomeState.CAUTIOUS_TRUST
            self.condition_band = "healthy"


    def _clamp(value, low=0.0, high=1.0):
        return max(low, min(high, value))


    def _axis_dict_from_state(state):
        return {
            "trust": state.trust,
            "warmth": state.warmth,
            "boundary_respect": state.boundary_respect,
            "motive_intelligibility": state.motive_intelligibility,
            "shared_reality": state.shared_reality,
        }


    def ensure_relationship_state(rel_id):
        if rel_id not in relationships:
            relationships[rel_id] = RelationshipState(rel_id)
        return relationships[rel_id]


    def get_relationship_state(rel_id):
        return ensure_relationship_state(rel_id)


    def adjust_relationship_axes(
        rel_id,
        trust=0.0,
        warmth=0.0,
        boundary_respect=0.0,
        motive_intelligibility=0.0,
        shared_reality=0.0,
    ):
        """
        Purpose: Apply direct axis deltas for a relationship and clamp to [0, 1].

        Parameters:
            rel_id: Relationship identifier (e.g. "iria").
            trust: Delta applied to trust.
            warmth: Delta applied to warmth.
            boundary_respect: Delta applied to boundary_respect.
            motive_intelligibility: Delta applied to motive_intelligibility.
            shared_reality: Delta applied to shared_reality.

        Returns:
            The updated RelationshipState. Does not resolve outcome_state.
        """
        state = ensure_relationship_state(rel_id)
        state.trust = _clamp(state.trust + trust)
        state.warmth = _clamp(state.warmth + warmth)
        state.boundary_respect = _clamp(state.boundary_respect + boundary_respect)
        state.motive_intelligibility = _clamp(state.motive_intelligibility + motive_intelligibility)
        state.shared_reality = _clamp(state.shared_reality + shared_reality)
        recompute_relational_condition(rel_id)
        return state


    def apply_generous_briefing_axes(leaf):
        """
        Purpose: Apply generous-framing axis deltas moderated by prior rupture,
        prologue triage, morning posture, current trust, and how Iria reads
        each generous-tree leaf after the updated briefing dialogue.

        Parameters:
            leaf: Briefing generous sub-choice id — "no", "same_call_yes",
                "same_call_no", "no_right_answer", "unknown", or "standard".
                no_right_answer: evasive aphorism then doubles down under pressure.
                unknown: institutional hedging; Iria reads impression management.

        Returns:
            The updated RelationshipState for Iria.
        """
        import renpy.store as store

        rel_id = "iria"
        bases = {
            "no": {
                "trust": 0.054,
                "warmth": 0.0,
                "boundary_respect": 0.0,
                "motive_intelligibility": 0.081,
                "shared_reality": 0.108,
            },
            "same_call_yes": {
                "trust": -0.065,
                "warmth": -0.05,
                "boundary_respect": -0.055,
                "motive_intelligibility": -0.05,
                "shared_reality": 0.01,
            },
            "same_call_no": {
                "trust": 0.065,
                "warmth": 0.03,
                "boundary_respect": 0.04,
                "motive_intelligibility": 0.09,
                "shared_reality": 0.115,
            },
            "no_right_answer": {
                "trust": -0.11,
                "warmth": -0.09,
                "boundary_respect": -0.1,
                "motive_intelligibility": -0.11,
                "shared_reality": -0.075,
            },
            "unknown": {
                "trust": -0.045,
                "warmth": -0.065,
                "boundary_respect": -0.05,
                "motive_intelligibility": -0.055,
                "shared_reality": -0.035,
            },
            "standard": {
                "trust": 0.054,
                "warmth": 0.0,
                "boundary_respect": 0.0,
                "motive_intelligibility": 0.081,
                "shared_reality": 0.108,
            },
        }
        if leaf not in bases:
            raise Exception(
                "apply_generous_briefing_axes: unknown leaf {0!r}. "
                "Expected one of: {1}.".format(leaf, ", ".join(sorted(bases.keys())))
            )

        deltas = dict(bases[leaf])
        iria_state = get_relationship_state(rel_id)

        if store.prologue_action == "check_outside":
            deltas["trust"] = deltas["trust"] - 0.04
            deltas["warmth"] = deltas["warmth"] - 0.02
            deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.025
        elif store.prologue_action == "secure_pilot":
            deltas["trust"] = deltas["trust"] + 0.015
            deltas["motive_intelligibility"] = deltas["motive_intelligibility"] + 0.01

        if store.rupture_tone == "order":
            deltas["trust"] = deltas["trust"] - 0.04
            deltas["boundary_respect"] = deltas["boundary_respect"] - 0.03
            deltas["shared_reality"] = deltas["shared_reality"] - 0.02
        elif store.rupture_tone == "plead":
            deltas["trust"] = deltas["trust"] + 0.02
            deltas["warmth"] = deltas["warmth"] + 0.02
        elif store.rupture_tone == "calm":
            deltas["motive_intelligibility"] = deltas["motive_intelligibility"] + 0.02
            deltas["trust"] = deltas["trust"] + 0.01
        elif store.rupture_tone == "move":
            deltas["trust"] = deltas["trust"] - 0.025
            deltas["warmth"] = deltas["warmth"] - 0.02

        morning_one = store.day1_morning_jack_response_1
        morning_two = store.day1_morning_jack_response_2
        morning_doubt = morning_one == "doubt" or morning_two == "doubt"
        if morning_doubt:
            if leaf == "same_call_no":
                deltas["trust"] = deltas["trust"] + 0.03
                deltas["shared_reality"] = deltas["shared_reality"] + 0.03
                deltas["warmth"] = deltas["warmth"] + 0.02
            elif leaf == "no" or leaf == "standard":
                deltas["trust"] = deltas["trust"] + 0.02
                deltas["shared_reality"] = deltas["shared_reality"] + 0.02
            elif leaf == "no_right_answer":
                deltas["trust"] = deltas["trust"] - 0.05
                deltas["shared_reality"] = deltas["shared_reality"] - 0.04
                deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.04
            elif leaf == "unknown":
                deltas["trust"] = deltas["trust"] - 0.03
                deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.03
        if morning_one == "defensiveness" or morning_two == "defensiveness":
            deltas["trust"] = deltas["trust"] - 0.035
            deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.025
        if morning_one == "doubling down" or morning_two == "doubling down":
            deltas["trust"] = deltas["trust"] - 0.045
            deltas["shared_reality"] = deltas["shared_reality"] - 0.025
            deltas["warmth"] = deltas["warmth"] - 0.02
        if morning_one == "shutting down" or morning_two == "shutting down":
            deltas["trust"] = deltas["trust"] - 0.02
            deltas["shared_reality"] = deltas["shared_reality"] - 0.015

        if leaf == "same_call_yes":
            if morning_doubt:
                deltas["trust"] = deltas["trust"] - 0.04
                deltas["warmth"] = deltas["warmth"] - 0.03
                deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.03
        elif leaf == "same_call_no":
            # Costly admission, then institutional deference ("Yes sir.").
            deltas["warmth"] = deltas["warmth"] - 0.025
            deltas["boundary_respect"] = deltas["boundary_respect"] - 0.03
            deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.015
            if morning_one == "doubling down" or morning_two == "doubling down":
                deltas["trust"] = deltas["trust"] - 0.03
                deltas["shared_reality"] = deltas["shared_reality"] - 0.02
        elif leaf == "no_right_answer":
            # Evasive line, then forced clarity that reasserts the hold.
            if morning_doubt:
                deltas["warmth"] = deltas["warmth"] - 0.03
            if store.prologue_action == "check_outside":
                deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.02
        elif leaf == "unknown":
            # Hedged answer under institutional pressure; Iria names the performance.
            if morning_doubt:
                deltas["trust"] = deltas["trust"] - 0.02
                deltas["warmth"] = deltas["warmth"] - 0.02

        if iria_state.trust < 0.35:
            deltas["trust"] = deltas["trust"] - 0.04
            deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.02
        elif iria_state.trust >= 0.45:
            deltas["trust"] = deltas["trust"] + 0.02
            deltas["warmth"] = deltas["warmth"] + 0.01

        return adjust_relationship_axes(
            rel_id,
            trust=deltas["trust"],
            warmth=deltas["warmth"],
            boundary_respect=deltas["boundary_respect"],
            motive_intelligibility=deltas["motive_intelligibility"],
            shared_reality=deltas["shared_reality"],
        )


    def get_briefing_prelude_tone():
        """
        Purpose: Classify Jack's posture in the briefing before the describe-Iria
        menu, based on morning shutdown state and his voluntary add to the record.

        Returns:
            One of "open", "neutral", "defensive", "closed", or "silent".
        """
        import renpy.store as store

        morning_one = store.day1_morning_jack_response_1
        morning_two = store.day1_morning_jack_response_2
        if morning_one == "shutting down" and morning_two == "shutting down":
            return "silent"
        if morning_two == "doubt":
            return "open"
        if morning_two == "doubling down":
            return "closed"
        if morning_two == "defensiveness":
            return "defensive"
        if morning_two == "shutting down":
            return "silent"
        return "neutral"


    def _score_briefing_iria_reception(base_offset):
        """
        Purpose: Shared reception score for describe-Iria framing choices.

        Parameters:
            base_offset: Framing-specific score adjustment before context mods.

        Returns:
            One of "warm", "moderate", "skeptical", "cold", or "hostile".
        """
        import renpy.store as store

        score = base_offset
        morning_one = store.day1_morning_jack_response_1
        morning_two = store.day1_morning_jack_response_2
        full_shutdown = (
            morning_one == "shutting down" and morning_two == "shutting down"
        )

        if store.prologue_action == "secure_pilot":
            score = score + 1
        elif store.prologue_action == "check_outside":
            score = score - 2

        if store.rupture_tone == "calm":
            score = score + 2
        elif store.rupture_tone == "plead":
            score = score + 1
        elif store.rupture_tone == "move":
            score = score - 1
        elif store.rupture_tone == "order":
            score = score - 2

        for morning_response in (morning_one, morning_two):
            if morning_response == "doubt":
                score = score + 1
            elif morning_response == "defensiveness":
                score = score - 1
            elif morning_response == "doubling down":
                score = score - 2
            elif morning_response == "shutting down":
                score = score - 1

        if full_shutdown:
            score = score - 2

        prelude_tone = get_briefing_prelude_tone()
        if prelude_tone == "open":
            score = score + 2
        elif prelude_tone == "defensive":
            score = score - 1
        elif prelude_tone == "closed":
            score = score - 2
        elif prelude_tone == "silent":
            score = score - 3

        iria_state = get_relationship_state("iria")
        if iria_state.trust >= 0.45:
            score = score + 1
        elif iria_state.trust < 0.35:
            score = score - 1

        if score >= 4:
            return "warm"
        if score >= 2:
            return "moderate"
        if score >= 0:
            return "skeptical"
        if score >= -2:
            return "cold"
        return "hostile"


    def get_shared_split_iria_response_tier():
        """
        Purpose: Score how Iria reads Jack naming two simultaneous emergencies,
        using wreck triage, rupture concession at the breach, Asuka morning
        posture, briefing prelude tone, and current trust.

        Returns:
            One of "warm", "moderate", "skeptical", "cold", or "hostile".
        """
        return _score_briefing_iria_reception(0)


    def get_briefing_framing_response_tier(framing):
        """
        Purpose: Score how Iria receives Jack's describe-Iria framing for
        factual, contained, procedural, minimal_fact, or directive choices.

        Parameters:
            framing: One of "factual", "contained", "procedural",
                "minimal_fact", or "directive".

        Returns:
            One of "warm", "moderate", "skeptical", "cold", or "hostile".
        """
        framing_offsets = {
            "factual": 0,
            "procedural": -1,
            "minimal_fact": -1,
            "contained": -2,
            "directive": -4,
        }
        if framing not in framing_offsets:
            raise Exception(
                "get_briefing_framing_response_tier: unknown framing {0!r}. "
                "Expected one of: {1}.".format(
                    framing, ", ".join(sorted(framing_offsets.keys()))
                )
            )
        return _score_briefing_iria_reception(framing_offsets[framing])


    def apply_shared_split_briefing_axes(tier):
        """
        Purpose: Apply axis deltas for the shared-split briefing choice based on
        how Iria received Jack's framing.

        Parameters:
            tier: Value from get_shared_split_iria_response_tier().

        Returns:
            The updated RelationshipState for Iria.
        """
        rel_id = "iria"
        bases = {
            "warm": {
                "trust": 0.04,
                "warmth": 0.02,
                "boundary_respect": -0.02,
                "motive_intelligibility": 0.06,
                "shared_reality": 0.08,
            },
            "moderate": {
                "trust": 0.02,
                "warmth": 0.0,
                "boundary_respect": -0.03,
                "motive_intelligibility": 0.05,
                "shared_reality": 0.06,
            },
            "skeptical": {
                "trust": -0.01,
                "warmth": -0.02,
                "boundary_respect": -0.04,
                "motive_intelligibility": 0.05,
                "shared_reality": 0.07,
            },
            "cold": {
                "trust": -0.045,
                "warmth": -0.04,
                "boundary_respect": -0.06,
                "motive_intelligibility": 0.02,
                "shared_reality": 0.04,
            },
            "hostile": {
                "trust": -0.08,
                "warmth": -0.06,
                "boundary_respect": -0.08,
                "motive_intelligibility": -0.04,
                "shared_reality": -0.02,
            },
        }
        if tier not in bases:
            raise Exception(
                "apply_shared_split_briefing_axes: unknown tier {0!r}. "
                "Expected one of: {1}.".format(tier, ", ".join(sorted(bases.keys())))
            )

        deltas = dict(bases[tier])

        import renpy.store as store

        if store.prologue_action == "check_outside" and tier in ("cold", "hostile"):
            deltas["shared_reality"] = deltas["shared_reality"] - 0.03
            deltas["trust"] = deltas["trust"] - 0.02

        return adjust_relationship_axes(
            rel_id,
            trust=deltas["trust"],
            warmth=deltas["warmth"],
            boundary_respect=deltas["boundary_respect"],
            motive_intelligibility=deltas["motive_intelligibility"],
            shared_reality=deltas["shared_reality"],
        )


    def apply_shared_split_stop_axes(reason, tier):
        """
        Purpose: Apply axis deltas for Jack's stop-reason answer — used when Iria
        asks why he tried to stop her (shared_split) and when Vale asks why he
        stood at the breach. Order rupture plus the alone reason uses a separate
        negative profile (record rewrite / performed care), not the caring-alone base.

        Parameters:
            reason: Stop-reason id — "judgment", "cabin_hold", "alone", or
                "no_answer".
            tier: Value from get_shared_split_iria_response_tier().

        Returns:
            The updated RelationshipState for Iria.
        """
        import renpy.store as store

        rel_id = "iria"
        valid_tiers = ("warm", "moderate", "skeptical", "cold", "hostile")
        bases = {
            "judgment": {
                "trust": -0.03,
                "warmth": -0.02,
                "boundary_respect": -0.05,
                "motive_intelligibility": 0.02,
                "shared_reality": 0.02,
            },
            "cabin_hold": {
                "trust": 0.02,
                "warmth": 0.01,
                "boundary_respect": -0.03,
                "motive_intelligibility": 0.07,
                "shared_reality": 0.05,
            },
            "alone": {
                "trust": 0.03,
                "warmth": 0.04,
                "boundary_respect": -0.04,
                "motive_intelligibility": 0.05,
                "shared_reality": 0.03,
            },
            "no_answer": {
                "trust": -0.04,
                "warmth": -0.035,
                "boundary_respect": -0.04,
                "motive_intelligibility": -0.045,
                "shared_reality": 0.02,
            },
        }
        if reason not in bases:
            raise Exception(
                "apply_shared_split_stop_axes: unknown reason {0!r}. "
                "Expected one of: {1}.".format(reason, ", ".join(sorted(bases.keys())))
            )
        if tier not in valid_tiers:
            raise Exception(
                "apply_shared_split_stop_axes: unknown tier {0!r}. "
                "Expected one of: {1}.".format(tier, ", ".join(valid_tiers))
            )

        deltas = dict(bases[reason])

        if store.rupture_tone == "order" and reason == "alone":
            # Reframing a breach order as concern — performed care on the record.
            deltas = {
                "trust": -0.06,
                "warmth": -0.05,
                "boundary_respect": -0.08,
                "motive_intelligibility": -0.10,
                "shared_reality": -0.05,
            }
            if tier == "warm":
                deltas["trust"] = deltas["trust"] + 0.015
                deltas["warmth"] = deltas["warmth"] + 0.01
            elif tier == "moderate":
                deltas["trust"] = deltas["trust"] - 0.01
                deltas["motive_intelligibility"] = (
                    deltas["motive_intelligibility"] - 0.015
                )
            elif tier == "skeptical":
                deltas["trust"] = deltas["trust"] - 0.025
                deltas["warmth"] = deltas["warmth"] - 0.02
                deltas["motive_intelligibility"] = (
                    deltas["motive_intelligibility"] - 0.02
                )
            elif tier == "cold":
                deltas["trust"] = deltas["trust"] - 0.04
                deltas["warmth"] = deltas["warmth"] - 0.035
                deltas["motive_intelligibility"] = (
                    deltas["motive_intelligibility"] - 0.03
                )
                deltas["shared_reality"] = deltas["shared_reality"] - 0.02
            elif tier == "hostile":
                deltas["trust"] = deltas["trust"] - 0.055
                deltas["warmth"] = deltas["warmth"] - 0.045
                deltas["motive_intelligibility"] = (
                    deltas["motive_intelligibility"] - 0.035
                )
                deltas["shared_reality"] = deltas["shared_reality"] - 0.03
                deltas["boundary_respect"] = deltas["boundary_respect"] - 0.02
        elif tier == "warm" and reason in ("cabin_hold", "alone"):
            deltas["trust"] = deltas["trust"] + 0.01
            deltas["warmth"] = deltas["warmth"] + 0.01
        elif tier == "moderate" and reason in ("cabin_hold", "alone"):
            deltas["trust"] = deltas["trust"] + 0.005
        elif tier == "skeptical":
            deltas["trust"] = deltas["trust"] - 0.01
            deltas["warmth"] = deltas["warmth"] - 0.01
        elif tier == "cold":
            deltas["trust"] = deltas["trust"] - 0.025
            deltas["warmth"] = deltas["warmth"] - 0.02
            deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.015
        elif tier == "hostile":
            deltas["trust"] = deltas["trust"] - 0.04
            deltas["warmth"] = deltas["warmth"] - 0.03
            deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.025
            deltas["shared_reality"] = deltas["shared_reality"] - 0.015

        if store.rupture_tone == "order":
            if reason == "judgment":
                deltas["trust"] = deltas["trust"] - 0.02
                deltas["boundary_respect"] = deltas["boundary_respect"] - 0.02
            elif reason == "no_answer":
                deltas["trust"] = deltas["trust"] - 0.015
                deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.02

        morning_one = store.day1_morning_jack_response_1
        morning_two = store.day1_morning_jack_response_2
        if reason == "judgment":
            if morning_one == "doubling down" or morning_two == "doubling down":
                deltas["trust"] = deltas["trust"] - 0.035
                deltas["shared_reality"] = deltas["shared_reality"] - 0.02
                deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.025
        if (
            reason == "alone"
            and store.rupture_tone == "order"
            and (morning_one == "doubling down" or morning_two == "doubling down")
        ):
            deltas["trust"] = deltas["trust"] - 0.03
            deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.025
            deltas["shared_reality"] = deltas["shared_reality"] - 0.02
        if morning_one == "shutting down" and morning_two == "shutting down":
            if reason == "no_answer":
                deltas["trust"] = deltas["trust"] + 0.015
                deltas["motive_intelligibility"] = deltas["motive_intelligibility"] + 0.02
            elif reason in ("judgment", "cabin_hold"):
                deltas["trust"] = deltas["trust"] - 0.02
                deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.015

        return adjust_relationship_axes(
            rel_id,
            trust=deltas["trust"],
            warmth=deltas["warmth"],
            boundary_respect=deltas["boundary_respect"],
            motive_intelligibility=deltas["motive_intelligibility"],
            shared_reality=deltas["shared_reality"],
        )


    def apply_briefing_framing_axes(framing, tier):
        """
        Purpose: Apply axis deltas for factual, contained, procedural,
        minimal_fact, or directive describe-Iria choices by reception tier.

        Parameters:
            framing: One of "factual", "contained", "procedural",
                "minimal_fact", or "directive".
            tier: Value from get_briefing_framing_response_tier().

        Returns:
            The updated RelationshipState for Iria.
        """
        import renpy.store as store

        rel_id = "iria"
        framing_bases = {
            "factual": {
                "warm": {
                    "trust": -0.025,
                    "warmth": -0.02,
                    "boundary_respect": -0.025,
                    "motive_intelligibility": -0.04,
                    "shared_reality": 0.03,
                },
                "moderate": {
                    "trust": -0.045,
                    "warmth": -0.035,
                    "boundary_respect": -0.035,
                    "motive_intelligibility": -0.055,
                    "shared_reality": 0.015,
                },
                "skeptical": {
                    "trust": -0.065,
                    "warmth": -0.05,
                    "boundary_respect": -0.04,
                    "motive_intelligibility": -0.07,
                    "shared_reality": 0.0,
                },
                "cold": {
                    "trust": -0.095,
                    "warmth": -0.08,
                    "boundary_respect": -0.08,
                    "motive_intelligibility": -0.09,
                    "shared_reality": -0.05,
                },
                "hostile": {
                    "trust": -0.12,
                    "warmth": -0.095,
                    "boundary_respect": -0.1,
                    "motive_intelligibility": -0.11,
                    "shared_reality": -0.075,
                },
            },
            "contained": {
                "warm": {
                    "trust": -0.04,
                    "warmth": -0.03,
                    "boundary_respect": -0.06,
                    "motive_intelligibility": -0.02,
                    "shared_reality": 0.01,
                },
                "moderate": {
                    "trust": -0.065,
                    "warmth": -0.05,
                    "boundary_respect": -0.09,
                    "motive_intelligibility": -0.06,
                    "shared_reality": -0.04,
                },
                "skeptical": {
                    "trust": -0.088,
                    "warmth": -0.066,
                    "boundary_respect": -0.11,
                    "motive_intelligibility": -0.07,
                    "shared_reality": -0.055,
                },
                "cold": {
                    "trust": -0.11,
                    "warmth": -0.085,
                    "boundary_respect": -0.13,
                    "motive_intelligibility": -0.085,
                    "shared_reality": -0.07,
                },
                "hostile": {
                    "trust": -0.14,
                    "warmth": -0.1,
                    "boundary_respect": -0.15,
                    "motive_intelligibility": -0.1,
                    "shared_reality": -0.085,
                },
            },
            "procedural": {
                "warm": {
                    "trust": -0.03,
                    "warmth": -0.02,
                    "boundary_respect": -0.05,
                    "motive_intelligibility": 0.05,
                    "shared_reality": 0.06,
                },
                "moderate": {
                    "trust": -0.045,
                    "warmth": -0.025,
                    "boundary_respect": -0.065,
                    "motive_intelligibility": 0.045,
                    "shared_reality": 0.055,
                },
                "skeptical": {
                    "trust": -0.06,
                    "warmth": -0.03,
                    "boundary_respect": -0.08,
                    "motive_intelligibility": 0.04,
                    "shared_reality": 0.05,
                },
                "cold": {
                    "trust": -0.085,
                    "warmth": -0.05,
                    "boundary_respect": -0.1,
                    "motive_intelligibility": 0.02,
                    "shared_reality": 0.03,
                },
                "hostile": {
                    "trust": -0.11,
                    "warmth": -0.07,
                    "boundary_respect": -0.12,
                    "motive_intelligibility": -0.02,
                    "shared_reality": 0.01,
                },
            },
            "minimal_fact": {
                "warm": {
                    "trust": -0.03,
                    "warmth": -0.02,
                    "boundary_respect": -0.04,
                    "motive_intelligibility": -0.02,
                    "shared_reality": 0.05,
                },
                "moderate": {
                    "trust": -0.04,
                    "warmth": -0.025,
                    "boundary_respect": -0.05,
                    "motive_intelligibility": -0.03,
                    "shared_reality": 0.045,
                },
                "skeptical": {
                    "trust": -0.05,
                    "warmth": -0.03,
                    "boundary_respect": -0.06,
                    "motive_intelligibility": -0.04,
                    "shared_reality": 0.04,
                },
                "cold": {
                    "trust": -0.075,
                    "warmth": -0.05,
                    "boundary_respect": -0.08,
                    "motive_intelligibility": -0.06,
                    "shared_reality": 0.02,
                },
                "hostile": {
                    "trust": -0.1,
                    "warmth": -0.07,
                    "boundary_respect": -0.1,
                    "motive_intelligibility": -0.08,
                    "shared_reality": 0.0,
                },
            },
            "directive": {
                "warm": {
                    "trust": -0.09,
                    "warmth": -0.07,
                    "boundary_respect": -0.12,
                    "motive_intelligibility": -0.08,
                    "shared_reality": -0.05,
                },
                "moderate": {
                    "trust": -0.105,
                    "warmth": -0.08,
                    "boundary_respect": -0.14,
                    "motive_intelligibility": -0.09,
                    "shared_reality": -0.065,
                },
                "skeptical": {
                    "trust": -0.128,
                    "warmth": -0.096,
                    "boundary_respect": -0.16,
                    "motive_intelligibility": -0.1,
                    "shared_reality": -0.08,
                },
                "cold": {
                    "trust": -0.15,
                    "warmth": -0.11,
                    "boundary_respect": -0.18,
                    "motive_intelligibility": -0.12,
                    "shared_reality": -0.095,
                },
                "hostile": {
                    "trust": -0.17,
                    "warmth": -0.125,
                    "boundary_respect": -0.2,
                    "motive_intelligibility": -0.14,
                    "shared_reality": -0.11,
                },
            },
        }
        if framing not in framing_bases:
            raise Exception(
                "apply_briefing_framing_axes: unknown framing {0!r}. "
                "Expected one of: {1}.".format(
                    framing, ", ".join(sorted(framing_bases.keys()))
                )
            )
        tier_bases = framing_bases[framing]
        if tier not in tier_bases:
            raise Exception(
                "apply_briefing_framing_axes: unknown tier {0!r} for framing {1!r}. "
                "Expected one of: {2}.".format(
                    tier, framing, ", ".join(sorted(tier_bases.keys()))
                )
            )

        deltas = dict(tier_bases[tier])
        morning_one = store.day1_morning_jack_response_1
        morning_two = store.day1_morning_jack_response_2
        morning_doubt = morning_one == "doubt" or morning_two == "doubt"

        if store.prologue_action == "check_outside":
            deltas["trust"] = deltas["trust"] - 0.03
            deltas["shared_reality"] = deltas["shared_reality"] - 0.02
            if framing in ("factual", "procedural", "minimal_fact"):
                deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.02

        if store.rupture_tone == "order":
            deltas["boundary_respect"] = deltas["boundary_respect"] - 0.025
            if framing == "directive":
                deltas["trust"] = deltas["trust"] - 0.02
        elif store.rupture_tone == "plead" and framing == "factual":
            if tier in ("warm", "moderate", "skeptical"):
                deltas["warmth"] = deltas["warmth"] + 0.015

        if framing == "factual":
            if morning_one == "doubling down" or morning_two == "doubling down":
                deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.025
                deltas["trust"] = deltas["trust"] - 0.02
            if tier in ("cold", "hostile"):
                deltas["boundary_respect"] = deltas["boundary_respect"] - 0.025
                deltas["warmth"] = deltas["warmth"] - 0.015

        if morning_doubt and framing == "factual" and tier in ("warm", "moderate"):
            deltas["trust"] = deltas["trust"] + 0.02
            deltas["shared_reality"] = deltas["shared_reality"] + 0.02
        if morning_one == "doubling down" or morning_two == "doubling down":
            if framing in ("contained", "directive"):
                deltas["trust"] = deltas["trust"] - 0.03
                deltas["shared_reality"] = deltas["shared_reality"] - 0.02
        if morning_one == "shutting down" or morning_two == "shutting down":
            if framing == "minimal_fact":
                deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.02

        return adjust_relationship_axes(
            rel_id,
            trust=deltas["trust"],
            warmth=deltas["warmth"],
            boundary_respect=deltas["boundary_respect"],
            motive_intelligibility=deltas["motive_intelligibility"],
            shared_reality=deltas["shared_reality"],
        )


    def apply_procedural_briefing_axes(leaf, tier):
        """
        Purpose: Apply axis deltas for procedural-framing follow-up beats keyed
        to rupture tone and Jack's move-branch answers.

        Parameters:
            leaf: Procedural sub-choice id — "order", "plead", "calm_doubt_admission",
                "calm_doubling_down", "calm_iria_record", "move_peer",
                "move_no_argument", "move_not_sure_wrong",
                "move_not_responsible_bad", or "move_not_responsible".
            tier: Value from get_briefing_framing_response_tier("procedural").

        Returns:
            The updated RelationshipState for Iria.
        """
        import renpy.store as store

        rel_id = "iria"
        bases = {
            "order": {
                "trust": 0.03,
                "warmth": 0.0,
                "boundary_respect": 0.01,
                "motive_intelligibility": 0.04,
                "shared_reality": 0.05,
            },
            "plead": {
                "trust": 0.02,
                "warmth": 0.01,
                "boundary_respect": 0.0,
                "motive_intelligibility": 0.03,
                "shared_reality": 0.05,
            },
            "calm_doubt_admission": {
                "trust": 0.04,
                "warmth": -0.02,
                "boundary_respect": -0.02,
                "motive_intelligibility": 0.07,
                "shared_reality": 0.08,
            },
            "calm_doubling_down": {
                "trust": -0.08,
                "warmth": -0.06,
                "boundary_respect": -0.07,
                "motive_intelligibility": -0.07,
                "shared_reality": -0.04,
            },
            "calm_iria_record": {
                "trust": 0.02,
                "warmth": -0.01,
                "boundary_respect": -0.02,
                "motive_intelligibility": 0.04,
                "shared_reality": 0.05,
            },
            "move_peer": {
                "trust": -0.04,
                "warmth": -0.03,
                "boundary_respect": -0.08,
                "motive_intelligibility": -0.06,
                "shared_reality": -0.03,
            },
            "move_no_argument": {
                "trust": -0.05,
                "warmth": -0.035,
                "boundary_respect": -0.06,
                "motive_intelligibility": -0.05,
                "shared_reality": -0.03,
            },
            "move_not_sure_wrong": {
                "trust": 0.05,
                "warmth": 0.02,
                "boundary_respect": 0.01,
                "motive_intelligibility": 0.06,
                "shared_reality": 0.07,
            },
            "move_not_responsible_bad": {
                "trust": -0.14,
                "warmth": -0.12,
                "boundary_respect": -0.14,
                "motive_intelligibility": -0.12,
                "shared_reality": -0.1,
            },
            "move_not_responsible": {
                "trust": -0.1,
                "warmth": -0.08,
                "boundary_respect": -0.1,
                "motive_intelligibility": -0.08,
                "shared_reality": -0.06,
            },
        }
        if leaf not in bases:
            raise Exception(
                "apply_procedural_briefing_axes: unknown leaf {0!r}. "
                "Expected one of: {1}.".format(leaf, ", ".join(sorted(bases.keys())))
            )

        deltas = dict(bases[leaf])

        if leaf == "order" and store.prologue_action == "check_outside":
            deltas["trust"] = deltas["trust"] + 0.02
            deltas["shared_reality"] = deltas["shared_reality"] + 0.02
            deltas["motive_intelligibility"] = deltas["motive_intelligibility"] + 0.02
        elif leaf == "order" and store.prologue_action == "secure_pilot":
            deltas["trust"] = deltas["trust"] - 0.015
            deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.015

        if tier in ("cold", "hostile") and leaf in (
            "move_not_responsible",
            "move_not_responsible_bad",
            "move_peer",
            "move_no_argument",
        ):
            deltas["trust"] = deltas["trust"] - 0.02
            deltas["warmth"] = deltas["warmth"] - 0.015

        if tier in ("warm", "moderate") and leaf == "move_not_sure_wrong":
            deltas["trust"] = deltas["trust"] + 0.015
            deltas["warmth"] = deltas["warmth"] + 0.01

        if store.rupture_tone == "order" and leaf == "move_not_responsible_bad":
            deltas["boundary_respect"] = deltas["boundary_respect"] - 0.02

        return adjust_relationship_axes(
            rel_id,
            trust=deltas["trust"],
            warmth=deltas["warmth"],
            boundary_respect=deltas["boundary_respect"],
            motive_intelligibility=deltas["motive_intelligibility"],
            shared_reality=deltas["shared_reality"],
        )


    def apply_contained_wrong_axes(reason, tier):
        """
        Purpose: Apply axis deltas for Jack's answer when Vale asks why Iria's
        decision was wrong on the contained briefing framing.

        Parameters:
            reason: Wrong-reason id — "split_hold", "conditions", "left_alone",
                "triage", "already_outside", or "pilot_unsecured".
            tier: Value from get_briefing_framing_response_tier("contained").

        Returns:
            The updated RelationshipState for Iria.
        """
        import renpy.store as store

        rel_id = "iria"
        bases = {
            "split_hold": {
                "trust": -0.02,
                "warmth": -0.02,
                "boundary_respect": -0.04,
                "motive_intelligibility": 0.04,
                "shared_reality": 0.02,
            },
            "conditions": {
                "trust": -0.015,
                "warmth": -0.01,
                "boundary_respect": -0.03,
                "motive_intelligibility": 0.05,
                "shared_reality": 0.03,
            },
            "left_alone": {
                "trust": 0.01,
                "warmth": 0.02,
                "boundary_respect": -0.05,
                "motive_intelligibility": 0.03,
                "shared_reality": 0.01,
            },
            "triage": {
                "trust": -0.01,
                "warmth": -0.01,
                "boundary_respect": -0.03,
                "motive_intelligibility": 0.05,
                "shared_reality": 0.03,
            },
            "already_outside": {
                "trust": -0.05,
                "warmth": -0.04,
                "boundary_respect": -0.06,
                "motive_intelligibility": -0.06,
                "shared_reality": -0.04,
            },
            "pilot_unsecured": {
                "trust": -0.025,
                "warmth": -0.02,
                "boundary_respect": -0.035,
                "motive_intelligibility": 0.03,
                "shared_reality": 0.02,
            },
        }
        if reason not in bases:
            raise Exception(
                "apply_contained_wrong_axes: unknown reason {0!r}. "
                "Expected one of: {1}.".format(reason, ", ".join(sorted(bases.keys())))
            )

        deltas = dict(bases[reason])

        if tier == "warm" and reason == "left_alone":
            deltas["trust"] = deltas["trust"] + 0.015
            deltas["warmth"] = deltas["warmth"] + 0.015

        if store.rupture_tone == "order" and reason in ("split_hold", "conditions"):
            deltas["boundary_respect"] = deltas["boundary_respect"] - 0.02

        morning_one = store.day1_morning_jack_response_1
        morning_two = store.day1_morning_jack_response_2
        if morning_one == "doubling down" or morning_two == "doubling down":
            if reason == "split_hold":
                deltas["trust"] = deltas["trust"] - 0.03
                deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.025
            elif reason == "already_outside":
                deltas["trust"] = deltas["trust"] - 0.04
                deltas["shared_reality"] = deltas["shared_reality"] - 0.03
        if reason == "already_outside" and store.prologue_action == "check_outside":
            deltas["motive_intelligibility"] = deltas["motive_intelligibility"] - 0.04
            deltas["trust"] = deltas["trust"] - 0.03

        if tier in ("cold", "hostile"):
            deltas["warmth"] = deltas["warmth"] - 0.015

        return adjust_relationship_axes(
            rel_id,
            trust=deltas["trust"],
            warmth=deltas["warmth"],
            boundary_respect=deltas["boundary_respect"],
            motive_intelligibility=deltas["motive_intelligibility"],
            shared_reality=deltas["shared_reality"],
        )


    def recompute_relational_condition(rel_id):
        """
        Purpose: Derive the transient condition band used for mid-story gating.

        Parameters:
            rel_id: Relationship identifier.

        Returns:
            One of "healthy", "strained", or "fractured".
        """
        state = ensure_relationship_state(rel_id)
        if state.trust >= 0.45 and state.shared_reality >= 0.4:
            state.condition_band = "healthy"
        elif state.trust >= 0.2:
            state.condition_band = "strained"
        else:
            state.condition_band = "fractured"
        return state.condition_band


    def resolve_outcome_state(rel_id):
        """
        Purpose: Set outcome_state from all five axes using scored similarity.

        Parameters:
            rel_id: Relationship identifier.

        Returns:
            The resolved OutcomeState constant. Call before endings, not after
            every individual choice.
        """
        state = ensure_relationship_state(rel_id)
        state.outcome_state = relationship_outcome_logic.resolve_outcome_from_axes(
            _axis_dict_from_state(state)
        )
        return state.outcome_state


    def is_outcome(rel_id, outcome):
        """
        Purpose: Check whether a relationship currently matches an outcome.

        Parameters:
            rel_id: Relationship identifier.
            outcome: OutcomeState constant to compare.

        Returns:
            True when outcome_state matches the requested outcome.
        """
        state = ensure_relationship_state(rel_id)
        return state.outcome_state == outcome


default relationships = {}
