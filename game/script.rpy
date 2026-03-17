# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Eileen")


# The game starts here.

label start:

    menu:
        "Play intro":
            jump play_intro
        "Relationship sandbox":
            jump relationship_sandbox


label play_intro:

    scene bg room

    show eileen happy

    e "You've created a new Ren'Py game."

    e "Once you add a story, pictures, and music, you can release it to the world!"

    return


label relationship_sandbox:

    $ _sandbox_rel_id = "alex"
    $ state = get_relationship_state(_sandbox_rel_id)
    $ last_response_key = None

    label relationship_sandbox_menu:

        "Relationship sandbox for [_sandbox_rel_id]."
        "Axes - trust: [state.trust], warmth: [state.warmth], boundary: [state.boundary_respect], motive: [state.motive_intelligibility], shared: [state.shared_reality]"
        "Outcome: [state.outcome_state]  Condition: [state.condition_band]"
        "Caps - trust: [state.trust_cap], warmth: [state.warmth_cap]"
        "Unresolved ruptures: [len(state.unresolved_ruptures)]  Proof-of-change: [state.proof_of_change_score]"
        if last_response_key:
            "Last response key: [last_response_key]"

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
