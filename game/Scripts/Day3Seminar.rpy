# Day 3 Seminar — Route Reconstruction.
# The dramatic hinge of the game. Jack and Iria forced to complete a
# joint incident worksheet. Three choice points: response to Iria's
# admission, the joint line, and the closing gesture.
# The largest system state movements happen here.

label day3_seminar:

    scene bg_seminar_room
    with dissolve

    n "Morning in a small route-analysis classroom. A storm track was projected across the front wall above a topographic map of the corridor. Six tables had been arranged in pairs. Most of the class was already seated."

    n "Printed worksheets, marker logs, and impact diagrams were stacked at the front."

    show jack guarded at left
    show iria controlled_distance at right
    with dissolve

    n "Jack entered from the rear door at almost the same time Iria entered from the side hall. Both saw the seating assignment card before either spoke."

    seminar_instructor "Today is route reconstruction. Not review. Not blame. Reconstruction."

    n "The instructor picked up a stack of worksheets."

    seminar_instructor "You are working in assigned pairs."

    n "A few students exchanged looks. No one said anything."

    seminar_instructor "Your task is simple enough to survive contact with reality. Reconstruct the sequence from corridor entry to breach response. Identify one point where information failed. Identify one point where conduct failed. Submit one joint sheet before the bell."

    seminar_instructor "Covier. Rodriguez. Table three."

    n "Neither moved right away."

    seminar_instructor "That was not a suggestion."

    n "Jack took the packet when it reached him. Iria took the marker log. They crossed to table three and sat opposite each other."
    n "The rest of the room settled around them. Pens clicked. Paper shifted. The projector hummed."

    # Conditional opening based on seminar approach from Day 2.
    if day3_seminar_approach == "listening":
        j "You can start."
        i "That is not like you."
        j "I am trying not to make the room worse before first bell."
        i "Ambitious."
    elif day3_seminar_approach == "clarifying":
        j "Before we start, I want one thing clear. I was not trying to leave her."
        i "That is already not the first thing on the worksheet."
        j "No."
        i "Then either you are here to work or you are here to pre-edit me."
    elif day3_seminar_approach == "task_first":
        j "Lower corridor entry first. Then the drop. Then impact."
        i "Straight to procedure."
        j "Straight to the assignment."
        i "Those are not always the same thing."
    else:
        j "Let us just get through it."
        i "That sounds promising."
        j "It sounds practical."
        i "It sounds like surrender with posture."

    # Shared worksheet sequence.
    n "Jack uncapped his pen. Iria traced the corridor line on the map."

    j "Lower corridor entry. Weather degradation already underway."

    i "Pilot warned turbulence before the drop."

    j "Yes."

    i "Mira was still turned around in her seat when the warning came."

    j "For about three seconds."

    i "Long enough to matter."

    j "Not long enough to stop what came next."

    n "Iria marked the seat row on the diagram. Jack wrote in the first line of the worksheet."

    j "Impact sequence. Port-side strike. Lateral skid. Embankment stop."

    i "Rear split near the hatch."

    j "Yes."

    i "Then headcount."

    j "Triage and headcount."

    i "At the same time."

    j "As much as possible."

    n "The instructor passed behind them, glanced once at the mostly blank worksheet, then continued on."

    i "Write this part correctly."

    j "Which part?"

    i "That the breach and Mira's absence were identified before the room stabilized."

    j "It was not stabilized."

    i "Exactly."

    n "Jack wrote for a few seconds."

    i "Read it."

    j "Breach identified during immediate post-impact triage. Missing passenger status confirmed before cabin conditions were fully controlled."

    show iria skeptical

    i "That is better."

    j "It is accurate."

    i "Those do overlap sometimes."

    n "A beat."

    j "Then write the next line."

    n "She did."

    i "Hold was called with injured passengers present, unstable visibility, and incomplete outside information."

    j "Add unconscious pilot."

    i "Fine."

    n "She added it."

    # The failure points — this is where the scene turns.
    j "Information failure."

    i "We were not looking at the same emergency."

    j "..."

    j "Keep going."

    i "You were looking at the cabin. I was looking at the door."

    show jack listening

    n "Jack put the pen down."

    j "...Yeah."

    i "Yeah."

    n "The room around them stayed low and busy. Someone at another table asked for an extra pen. The projector clicked to the next slide."

    j "Conduct failure."

    i "You go first."

    j "No."

    i "Scared?"

    j "Practical."

    i "Same thing with you."

    n "He put the pen down. Picked it up again. Put it down."

    j "I... made it sound like staying was the only answer. Like the hold was done."

    show iria vulnerable

    n "Iria was quiet for longer than he expected."

    i "Yeah. You did."

    j "Your turn."

    n "She didn't look at the worksheet. She looked at the table between them."

    i "I didn't give anyone a chance to come with me. I just went."

    j "Yeah."

    n "Neither of them moved. The room kept going around them — papers, pens, the projector clicking — and they just sat there with those two sentences between them like something that had been buried and dug up."

    # CHOICE 1: How Jack responds to Iria's admission.
    # This is the emotional core of the scene.
    n "What does Jack say to that?"
    menu:
        "You were not wrong that time mattered":
            j "You were not wrong that time mattered."

            show iria skeptical
            n "Iria looked at him sharply."

            i "That is not the same as saying I was right."

            j "No."

            i "Still."

            n "She looked back down at the worksheet."

            n "He had not planned to say that."

            $ interpret_action("iria", "seminar_validates_urgency", action_tags=["repair_truth_disclosure"], context_tags=["public", "high_effort", "costly"])

        "You still should not have gone alone":
            j "You still should not have gone alone."

            i "And you still would have stopped anyone who tried."

            j "Probably."

            i "Then we have discovered the wheel."

            $ interpret_action("iria", "seminar_reasserts_safety", action_tags=["rupture_boundary"], context_tags=["public"])

        "I know":
            j "I know."

            i "Do you?"

            j "Enough to write it down."

            i "That is less than I asked."

            $ interpret_action("iria", "seminar_understates", action_tags=["repair_boundary_renegotiation"], context_tags=["low_stakes"])

        "You made it impossible to help you":
            j "You made it impossible to help you."

            show iria angry
            i "No. I made it impossible to control me."

            j "That is not the same thing."

            i "It was to you."

            $ interpret_action("iria", "seminar_accuses", action_tags=["rupture_value_conflict"], context_tags=["public", "high_impact"])

    # The instructor returns for the joint line.
    n "The instructor returned to their table and tapped the last box on the worksheet."

    seminar_instructor "Joint line."

    j "We saw it."

    seminar_instructor "Then fill it. One sentence. What should have happened after impact that did not happen."

    n "The instructor moved on."

    show jack guarded
    show iria controlled_distance

    n "Jack and Iria looked at the final box."

    i "That is a cruel little prompt."

    j "Yes."

    n "He placed the worksheet between them."

    # CHOICE 2: The joint line. The most consequential decision in the game.
    n "What line goes into the joint box?"
    menu:
        "We failed to establish a shared picture of the emergency before acting":
            $ day3_joint_line_choice = "shared_picture"

            n "Jack wrote the sentence slowly."

            j "We failed to establish a shared picture of the emergency before acting."

            n "He stopped and slid the pen across the table."
            n "Iria read the line, then signed beneath it."

            show iria vulnerable
            i "That is ugly enough to be true."

            j "Usually a good sign."

            $ interpret_action("iria", "seminar_joint_shared_picture", action_tags=["repair_truth_disclosure"], context_tags=["public", "high_effort", "costly"])

        "We lacked a second coordinated response path once the breach was identified":
            $ day3_joint_line_choice = "coordination_gap"

            n "Iria took the pen first."

            i "We lacked a second coordinated response path once the breach was identified."

            n "She slid the sheet back."

            j "That makes it sound cleaner than it was."

            i "Yes."

            j "It is still true."

            n "He signed."

            $ interpret_action("iria", "seminar_joint_coordination", action_tags=["repair_boundary_renegotiation"], context_tags=["public", "high_effort"])

        "Urgency and control split the room before either could be translated":
            $ day3_joint_line_choice = "urgency_control"

            n "Jack wrote the first half, then stopped. Iria took the pen from his hand without asking and finished the sentence."

            i "Urgency and control split the room before either could be translated."

            n "She set the pen down."

            j "You always need the sharper phrasing."

            i "You are welcome."

            n "After a beat, he signed. Then she did."

            $ interpret_action("iria", "seminar_joint_urgency_control", action_tags=["repair_truth_disclosure"], context_tags=["public"])

        "Leave the box unsigned":
            $ day3_joint_line_choice = "unsigned"

            n "Neither reached for the pen."

            i "I am not writing a fake peace offering for a worksheet."

            j "That is not what it would be."

            i "No. It would be smaller."

            j "Then leave it."

            n "They left the box blank."

            $ interpret_action("iria", "seminar_joint_unsigned", action_tags=["rupture_neglect"], context_tags=["public", "high_impact"])

    # Closing — the bell and the handoff.
    n "The bell warning sounded from the corridor."
    n "Around them, other tables began stacking papers and pushing back chairs."
    n "Jack gathered the marker log and held it out across the table."

    j "You need this for the next block."

    # Conditional closing based on accumulated state.
    $ _iria_state = get_relationship_state("iria")

    if _iria_state.trust >= 0.4 and _iria_state.shared_reality >= 0.4:
        # Scene improved — warmest closing.
        n "Iria took the log from his hand."

        i "You keep the impact diagram."

        j "All right."

        n "Their hands almost touched. Neither pulled away too quickly."
        n "The moment passed, but not badly."

    elif _iria_state.trust >= 0.25:
        # Scene stayed functional.
        n "Iria took the log."

        i "Do not lose the diagram."

        j "I was not planning to."

        n "They stood at the same time and stepped away from the table in opposite directions."

    else:
        # Scene worsened.
        n "Iria took the log without looking at him."

        i "I will get the faculty copy myself."

        j "Fine."

        n "She turned away first. He let her."

    n "Walking back through the corridor, the story he had been telling himself about the crash felt different. He was not sure how. He was not sure when it changed."

    return
