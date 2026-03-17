init python:

    def interpret_action(rel_id, action_id, action_tags=None, context_tags=None):
        if action_tags is None:
            action_tags = []
        if context_tags is None:
            context_tags = []

        state = get_relationship_state(rel_id)

        classification = classify_event(
            action_id=action_id,
            action_tags=action_tags,
            context_tags=context_tags,
        )
        profile = get_relationship_profile(rel_id)

        resolved = _classify_and_interpret_action(
            state=state,
            action_id=action_id,
            action_tags=action_tags,
            context_tags=context_tags,
            classification=classification,
            profile=profile,
        )

        before_state = RelationshipState(state.id)
        before_state.trust = state.trust
        before_state.warmth = state.warmth
        before_state.boundary_respect = state.boundary_respect
        before_state.motive_intelligibility = state.motive_intelligibility
        before_state.shared_reality = state.shared_reality
        before_state.outcome_state = state.outcome_state
        before_state.condition_band = state.condition_band

        _apply_effect(
            rel_id=rel_id,
            action_id=action_id,
            resolved_deltas=resolved.get("deltas", {}),
            resolved_tags=resolved.get("tags", []),
            scar_updates=resolved.get("scar_updates", {}),
            temporal_updates=resolved.get("temporal_updates", {}),
            unresolved_rupture_change=resolved.get("unresolved_rupture_change"),
        )

        resolve_outcome_state(rel_id)
        recompute_relational_condition(rel_id)
        after_state = get_relationship_state(rel_id)

        log_relationship_event(
            rel_id=rel_id,
            action_id=action_id,
            resolved_deltas=resolved.get("deltas", {}),
            resolved_tags=resolved.get("tags", []),
            before_state=before_state,
            after_state=after_state,
        )


    def _classify_and_interpret_action(state, action_id, action_tags, context_tags, classification, profile):
        deltas = {}
        tags = []
        scar_updates = {}
        temporal_updates = {}
        unresolved_rupture_change = None

        if classification.rupture_type is not None:
            _apply_rupture_effects(
                state=state,
                deltas=deltas,
                tags=tags,
                scar_updates=scar_updates,
                classification=classification,
                profile=profile,
                context_tags=context_tags,
            )
            unresolved_rupture_change = "add"

        if classification.repair_strategy is not None:
            _apply_repair_effects(
                state=state,
                deltas=deltas,
                tags=tags,
                scar_updates=scar_updates,
                temporal_updates=temporal_updates,
                classification=classification,
                profile=profile,
                context_tags=context_tags,
            )

        return {
            "deltas": deltas,
            "tags": tags,
            "scar_updates": scar_updates,
            "temporal_updates": temporal_updates,
            "unresolved_rupture_change": unresolved_rupture_change,
        }


    def _apply_effect(
        rel_id,
        action_id,
        resolved_deltas,
        resolved_tags,
        scar_updates,
        temporal_updates,
        unresolved_rupture_change,
    ):
        state = get_relationship_state(rel_id)

        trust_delta = resolved_deltas.get("trust", 0.0)
        warmth_delta = resolved_deltas.get("warmth", 0.0)
        boundary_respect_delta = resolved_deltas.get("boundary_respect", 0.0)
        motive_intelligibility_delta = resolved_deltas.get("motive_intelligibility", 0.0)
        shared_reality_delta = resolved_deltas.get("shared_reality", 0.0)

        state.trust = max(0.0, min(state.trust_cap, state.trust + trust_delta))
        state.warmth = max(0.0, min(state.warmth_cap, state.warmth + warmth_delta))
        state.boundary_respect = max(0.0, min(state.boundary_respect_cap, state.boundary_respect + boundary_respect_delta))
        state.motive_intelligibility = max(0.0, min(state.motive_intelligibility_cap, state.motive_intelligibility + motive_intelligibility_delta))
        state.shared_reality = max(0.0, min(state.shared_reality_cap, state.shared_reality + shared_reality_delta))

        if scar_updates is not None:
            locked = scar_updates.get("locked_outcomes")
            if locked is not None:
                for outcome in locked:
                    state.locked_outcomes.add(outcome)

            hard_flags = scar_updates.get("hard_break_flags")
            if hard_flags is not None:
                for flag in hard_flags:
                    state.hard_break_flags.add(flag)

            boundaries = scar_updates.get("active_boundaries")
            if boundaries is not None:
                for boundary in boundaries:
                    state.active_boundaries.add(boundary)

            scar_tags = scar_updates.get("scar_tags")
            if scar_tags is not None:
                for scar_tag in scar_tags:
                    state.scar_tags.add(scar_tag)

            trust_cap = scar_updates.get("trust_cap")
            if trust_cap is not None:
                state.trust_cap = trust_cap
                if state.trust > state.trust_cap:
                    state.trust = state.trust_cap

            warmth_cap = scar_updates.get("warmth_cap")
            if warmth_cap is not None:
                state.warmth_cap = warmth_cap
                if state.warmth > state.warmth_cap:
                    state.warmth = state.warmth_cap

        if temporal_updates is not None:
            probation_until = temporal_updates.get("probation_until")
            if probation_until is not None:
                state.probation_until = probation_until

            consistency_changes = temporal_updates.get("consistency_streaks")
            if consistency_changes is not None:
                for key, value in consistency_changes.items():
                    state.consistency_streaks[key] = value

            unresolved_ruptures = temporal_updates.get("unresolved_ruptures")
            if unresolved_ruptures is not None:
                state.unresolved_ruptures = unresolved_ruptures

            attempts = temporal_updates.get("repair_attempts_since_last_rupture")
            if attempts is not None:
                state.repair_attempts_since_last_rupture = attempts

            boundary_days = temporal_updates.get("days_since_last_boundary_violation")
            if boundary_days is not None:
                state.days_since_last_boundary_violation = boundary_days

            proof = temporal_updates.get("proof_of_change_score")
            if proof is not None:
                state.proof_of_change_score = proof

        if unresolved_rupture_change == "add":
            state.unresolved_ruptures.append({"source": rel_id})
        elif unresolved_rupture_change == "clear_all":
            state.unresolved_ruptures = []

        event_record = {
            "action_id": action_id,
            "deltas": resolved_deltas,
            "tags": resolved_tags,
        }
        state.recent_events.append(event_record)
        if len(state.recent_events) > 10:
            state.recent_events.pop(0)


    def _apply_rupture_effects(state, deltas, tags, scar_updates, classification, profile, context_tags):
        severity = classification.base_severity
        rupture_type = classification.rupture_type

        sensitivity = profile.rupture_sensitivity.get(rupture_type, 1.0)
        effective = severity * sensitivity

        trust_weight = profile.axis_weights.get("trust", 1.0)
        warmth_weight = profile.axis_weights.get("warmth", 1.0)
        boundary_weight = profile.axis_weights.get("boundary_respect", 1.0)

        deltas["trust"] = deltas.get("trust", 0.0) - effective * trust_weight
        deltas["warmth"] = deltas.get("warmth", 0.0) - effective * warmth_weight

        if rupture_type == "boundary_violation":
            deltas["boundary_respect"] = deltas.get("boundary_respect", 0.0) - effective * boundary_weight
            tags.append("rupture_boundary")
        elif rupture_type == "betrayal":
            tags.append("rupture_betrayal")
        elif rupture_type == "neglect":
            tags.append("rupture_neglect")
        elif rupture_type == "misunderstanding":
            tags.append("rupture_misunderstanding")
        elif rupture_type == "value_conflict":
            tags.append("rupture_value_conflict")

        if "pattern_forming" in context_tags:
            tags.append("pattern_forming")
        if "public" in context_tags:
            tags.append("public")


    def _apply_repair_effects(state, deltas, tags, scar_updates, temporal_updates, classification, profile, context_tags):
        quality = classification.base_quality
        strategy = classification.repair_strategy

        receptivity = profile.repair_receptivity.get(strategy, 1.0)
        effective = quality * receptivity

        trust_weight = profile.axis_weights.get("trust", 1.0)
        warmth_weight = profile.axis_weights.get("warmth", 1.0)

        if strategy == "accountable_apology":
            deltas["trust"] = deltas.get("trust", 0.0) + effective * 0.4 * trust_weight
            deltas["warmth"] = deltas.get("warmth", 0.0) + effective * 0.3 * warmth_weight
            tags.append("repair_accountable_apology")
        elif strategy == "truth_disclosure":
            deltas["motive_intelligibility"] = deltas.get("motive_intelligibility", 0.0) + effective * 0.5
            deltas["trust"] = deltas.get("trust", 0.0) + effective * 0.2 * trust_weight
            tags.append("repair_truth_disclosure")
        elif strategy == "changed_behavior":
            deltas["trust"] = deltas.get("trust", 0.0) + effective * 0.6 * trust_weight
            tags.append("repair_changed_behavior")
        elif strategy == "boundary_renegotiation":
            deltas["boundary_respect"] = deltas.get("boundary_respect", 0.0) + effective * 0.5
            tags.append("repair_boundary_renegotiation")
        elif strategy == "time_space":
            tags.append("repair_time_space")
        elif strategy == "mediation":
            deltas["shared_reality"] = deltas.get("shared_reality", 0.0) + effective * 0.4
            tags.append("repair_mediation")
        elif strategy == "care_maintenance_labor":
            deltas["warmth"] = deltas.get("warmth", 0.0) + effective * 0.4 * warmth_weight
            tags.append("care_maintenance_labor")

        if "high_effort" in context_tags or "costly" in context_tags:
            tags.append("costly_signal")
        if "low_effort" in context_tags or "impression_management" in context_tags:
            tags.append("impression_management")

        temporal_updates["repair_attempts_since_last_rupture"] = state.repair_attempts_since_last_rupture + 1

