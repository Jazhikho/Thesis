# The script of the game goes in this file.


# The game starts here.

label start:

    "What We Left There — Development Build"

    menu:
        "Play game":
            jump game_start
        "Prologue only":
            call prologue_m1 from _call_prologue_m1
            jump start
        "Relationship sandbox":
            jump relationship_sandbox


label game_start:

    call prologue_m1 from _call_prologue_m1_1
    call day1_morning from _call_day1_morning
    call day1_briefing from _call_day1_briefing
    call day2_callback from _call_day2_callback
    call day2_interstitial from _call_day2_interstitial
    call day2_support_pressure from _call_day2_support_pressure
    call day3_seminar from _call_day3_seminar
    call day4_hearing from _call_day4_hearing
    call day4_care_labor from _call_day4_care_labor
    call day4_crisis from _call_day4_crisis
    call endings from _call_endings

    "Thank you for playing What We Left There."
    return


label relationship_sandbox:

    $ _sandbox_rel_id = "iria"
    $ state = get_relationship_state(_sandbox_rel_id)
    $ last_response_key = None

label relationship_sandbox_menu:

    "Relationship sandbox for [_sandbox_rel_id]."
    "Axes — trust: [state.trust], warmth: [state.warmth], boundary: [state.boundary_respect], motive: [state.motive_intelligibility], shared: [state.shared_reality]"
    "Outcome: [state.outcome_state]  |  Condition: [state.condition_band]"
    "Caps — trust: [state.trust_cap], warmth: [state.warmth_cap]"
    "Unresolved ruptures: [len(state.unresolved_ruptures)]  |  Proof-of-change: [state.proof_of_change_score]"

    if last_response_key:
        "Last response key: [last_response_key]"

    "Choose a test action."

    menu:
        "Apply mild supportive action":
            $ interpret_action(_sandbox_rel_id, "supportive_check_in", action_tags=["care_maintenance"], context_tags=["low_stakes", "high_effort"])
            $ state = get_relationship_state(_sandbox_rel_id)
            $ last_event = state.recent_events[-1] if state.recent_events else None
            $ last_response_key = resolve_response_key(_sandbox_rel_id, last_event["tags"] if last_event else [])
            jump relationship_sandbox_menu
        "Apply boundary violation":
            $ interpret_action(_sandbox_rel_id, "boundary_violation", action_tags=["rupture_boundary"], context_tags=["high_impact"])
            $ state = get_relationship_state(_sandbox_rel_id)
            $ last_event = state.recent_events[-1] if state.recent_events else None
            $ last_response_key = resolve_response_key(_sandbox_rel_id, last_event["tags"] if last_event else [])
            jump relationship_sandbox_menu
        "Mark repair attempt":
            $ interpret_action(_sandbox_rel_id, "accountable_apology", action_tags=["repair_accountable_apology"], context_tags=["after_boundary_break", "high_effort"])
            $ state = get_relationship_state(_sandbox_rel_id)
            $ last_event = state.recent_events[-1] if state.recent_events else None
            $ last_response_key = resolve_response_key(_sandbox_rel_id, last_event["tags"] if last_event else [])
            jump relationship_sandbox_menu
        "Reset relationship":
            $ relationships[_sandbox_rel_id] = RelationshipState(_sandbox_rel_id)
            $ state = get_relationship_state(_sandbox_rel_id)
            $ last_response_key = None
            jump relationship_sandbox_menu
        "Exit sandbox":
            return
