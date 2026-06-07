# The script of the game goes in this file.


# The game starts here.

default day2_interstitial_choice = ""
default day3_seminar_approach = ""
default day3_joint_line_choice = ""
default day4_care_labor_choice = ""

label start:

    "What We Left There"

    menu:
        "Play game":
            jump game_start
        "Start at Day 1 (skip prologue)":
            jump game_start_day1
        "Prologue only":
            call prologue_m1 from _call_prologue_m1
            jump start
        "Scene hooks":
            jump scene_hooks_menu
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
    call credits from _call_credits_main

    return


label game_start_day1:

    call day1_morning from _call_day1_morning_day1_start
    call day1_briefing from _call_day1_briefing_day1_start
    call day2_callback from _call_day2_callback_day1_start
    call day2_interstitial from _call_day2_interstitial_day1_start
    call day2_support_pressure from _call_day2_support_pressure_day1_start
    call day3_seminar from _call_day3_seminar_day1_start
    call day4_hearing from _call_day4_hearing_day1_start
    call day4_care_labor from _call_day4_care_labor_day1_start
    call day4_crisis from _call_day4_crisis_day1_start
    call endings from _call_endings_day1_start
    call credits from _call_credits_day1

    return


label scene_hooks_menu:

    $ _hook_state = get_relationship_state("iria")
    "Scene hooks let you jump to any scene."
    "Current setup — prologue_tone: [prologue_tone], prologue_priority: [prologue_priority], rupture_tone: [rupture_tone]"
    "Current setup — day2_interstitial_choice: [day2_interstitial_choice], day3_seminar_approach: [day3_seminar_approach]"
    "Current Iria state — trust: [_hook_state.trust], warmth: [_hook_state.warmth], boundary: [_hook_state.boundary_respect], motive: [_hook_state.motive_intelligibility], shared: [_hook_state.shared_reality], condition: [_hook_state.condition_band]"

    menu:
        "Configure prior choices":
            jump configure_hook_state_menu
        "Prologue (M1)":
            call prologue_m1 from _call_hook_prologue_m1
            jump start
        "Day 1 Morning":
            call day1_morning from _call_hook_day1_morning
            jump start
        "Day 1 Briefing":
            call day1_briefing from _call_hook_day1_briefing
            jump start
        "Day 2 Callback":
            call day2_callback from _call_hook_day2_callback
            jump start
        "Day 2 Interstitial":
            call day2_interstitial from _call_hook_day2_interstitial
            jump start
        "Day 2 Support Pressure":
            call day2_support_pressure from _call_hook_day2_support_pressure
            jump start
        "Day 3 Seminar":
            call day3_seminar from _call_hook_day3_seminar
            jump start
        "Day 4 Hearing":
            call day4_hearing from _call_hook_day4_hearing
            jump start
        "Day 4 Care Labor":
            call day4_care_labor from _call_hook_day4_care_labor
            jump start
        "Day 4 Crisis":
            call day4_crisis from _call_hook_day4_crisis
            jump start
        "Endings":
            call endings from _call_hook_endings
            jump start
        "Credits":
            call credits from _call_hook_credits
            jump start
        "Back":
            jump start


label configure_hook_state_menu:

    menu:
        "Set prologue tone":
            jump configure_hook_prologue_tone
        "Set prologue priority":
            jump configure_hook_prologue_priority
        "Set rupture tone":
            jump configure_hook_rupture_tone
        "Set Day 2 interstitial choice":
            jump configure_hook_day2_choice
        "Set Day 3 seminar approach":
            jump configure_hook_day3_approach
        "Set Iria relationship preset":
            jump configure_hook_iria_preset
        "Reset all hook values":
            jump reset_hook_state
        "Back to scene hooks":
            jump scene_hooks_menu


label configure_hook_prologue_tone:

    menu:
        "Dense":
            $ prologue_tone = "dense"
            jump scene_hooks_menu
        "Tease":
            $ prologue_tone = "tease"
            jump scene_hooks_menu
        "Deflect":
            $ prologue_tone = "deflect"
            jump scene_hooks_menu
        "Direct":
            $ prologue_tone = "direct"
            jump scene_hooks_menu
        "Clear value":
            $ prologue_tone = ""
            jump scene_hooks_menu


label configure_hook_prologue_priority:

    menu:
        "Prioritize Iria":
            $ prologue_priority = "iria"
            jump scene_hooks_menu
        "Prioritize cabin":
            $ prologue_priority = "cabin"
            jump scene_hooks_menu
        "Prioritize others":
            $ prologue_priority = "others"
            jump scene_hooks_menu
        "Clear value":
            $ prologue_priority = ""
            jump scene_hooks_menu


label configure_hook_rupture_tone:

    menu:
        "Calm":
            $ rupture_tone = "calm"
            jump scene_hooks_menu
        "Order":
            $ rupture_tone = "order"
            jump scene_hooks_menu
        "Plead":
            $ rupture_tone = "plead"
            jump scene_hooks_menu
        "Move":
            $ rupture_tone = "move"
            jump scene_hooks_menu
        "Clear value":
            $ rupture_tone = ""
            jump scene_hooks_menu


label configure_hook_day2_choice:

    menu:
        "Truth":
            $ day2_interstitial_choice = "truth"
            jump scene_hooks_menu
        "Care":
            $ day2_interstitial_choice = "care"
            jump scene_hooks_menu
        "Boundary":
            $ day2_interstitial_choice = "boundary"
            jump scene_hooks_menu
        "Silence":
            $ day2_interstitial_choice = "silence"
            jump scene_hooks_menu
        "Clear value":
            $ day2_interstitial_choice = ""
            jump scene_hooks_menu


label configure_hook_day3_approach:

    menu:
        "Listening":
            $ day3_seminar_approach = "listening"
            jump scene_hooks_menu
        "Clarifying":
            $ day3_seminar_approach = "clarifying"
            jump scene_hooks_menu
        "Task first":
            $ day3_seminar_approach = "task_first"
            jump scene_hooks_menu
        "Braced":
            $ day3_seminar_approach = "braced"
            jump scene_hooks_menu
        "Clear value":
            $ day3_seminar_approach = ""
            jump scene_hooks_menu


label configure_hook_iria_preset:

    menu:
        "Healthy / cooperative preset":
            python:
                _state = ensure_relationship_state("iria")
                _state.trust = 0.55
                _state.warmth = 0.55
                _state.boundary_respect = 0.6
                _state.motive_intelligibility = 0.55
                _state.shared_reality = 0.65
                _state.outcome_state = OutcomeState.RENEWED_TRUST
                _state.condition_band = "healthy"
            jump scene_hooks_menu
        "Strained / cautious preset":
            python:
                _state = ensure_relationship_state("iria")
                _state.trust = 0.3
                _state.warmth = 0.3
                _state.boundary_respect = 0.35
                _state.motive_intelligibility = 0.3
                _state.shared_reality = 0.3
                _state.outcome_state = OutcomeState.CAUTIOUS_TRUST
                _state.condition_band = "strained"
            jump scene_hooks_menu
        "Fractured / distant preset":
            python:
                _state = ensure_relationship_state("iria")
                _state.trust = 0.1
                _state.warmth = 0.1
                _state.boundary_respect = 0.15
                _state.motive_intelligibility = 0.1
                _state.shared_reality = 0.1
                _state.outcome_state = OutcomeState.DISTANCE
                _state.condition_band = "strained"
            jump scene_hooks_menu
        "Reset Iria relationship state":
            $ relationships["iria"] = RelationshipState("iria")
            jump scene_hooks_menu


label reset_hook_state:

    $ prologue_tone = ""
    $ prologue_priority = ""
    $ rupture_tone = ""
    $ day2_interstitial_choice = ""
    $ day3_seminar_approach = ""
    $ relationships["iria"] = RelationshipState("iria")
    jump scene_hooks_menu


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
