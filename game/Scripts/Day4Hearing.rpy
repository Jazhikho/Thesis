# Day 4 Hearing — Formal conduct review.
# Cooper was incorrectly used here as faculty. Replaced with Vale,
# who presided over the Day 1 preliminary review and is the correct
# institutional figure to escalate to a formal review.
#
# Cascade:
#   day3_joint_line_choice  → affects Vale's reading of the worksheet
#   day1_briefing_describe_choice → Vale may note the record's evolution
#   iria_state              → gates Iria's responses (not player choice)

label day4_hearing:

    scene bg_hearing_room
    with dissolve

    play ambience "audio/institutional_room_tone.ogg" fadein 2.0

    n "Morning. The hearing room was smaller than the briefing room and better lit, which made it worse."
    n "Two chairs faced a table where Director Vale sat with a printed summary and a recorder. A faculty safety officer Jack had not seen before stood to one side."
    n "No students in the back row this time. Just walls."

    show jack guarded at left
    show iria controlled_distance at right
    with dissolve

    show vale neutral at center
    with dissolve

    vale "Sit down."

    n "They sat. The chairs were close enough that Jack could hear Iria breathing. Neither commented on it."

    vale "This is a formal conduct review. Not a disciplinary hearing. Not yet."

    vale "I have the preliminary report, the route worksheet, and your individual statements. What I need is a version of this that holds together."

    safety_officer "You will each answer when addressed. Do not speak over each other. Do not address each other unless invited to."

    vale "Covier. The crash-site hold. Yours?"

    j "Yes."

    vale "On what authority."

    j "Situational. Pilot was unconscious. No senior officer present. I had the clearest read on cabin state."

    vale "Rodriguez. Do you agree with that characterization?"

    $ _iria_state = get_relationship_state("iria")

    if _iria_state.shared_reality >= 0.4:
        i "He took charge. I didn't agree with what he did with it, but... yeah. He took charge."
    elif _iria_state.trust >= 0.3:
        i "He took charge. Whether he should have is a different question."
    else:
        i "He decided he was in charge and then he stood in my way."

    # Vale reads from the worksheet — varies by joint line choice.
    if day3_joint_line_choice == "unsigned":
        vale "The route worksheet from yesterday identifies two conduct failures individually. The joint summary line is blank."
        vale "Can either of you tell me why."
        pause 1.5
        j "We could not agree on a shared sentence."
        i "We agreed on the individual failures. Not on what to call them together."
        vale "That is a distinction this record is going to carry forward."
    else:
        vale "The worksheet lists the information failure as: 'the breach and missing passenger status were identified before cabin conditions were fully controlled.'"
        vale "Whose language."
        j "Mine."
        i "I approved it."

        vale "The conduct failures. Covier: 'I made the hold sound finished.' Rodriguez: 'I left without making room for anyone else to move with me.'"
        n "Vale set the worksheet down."
        vale "Two different failures."
        j "Yes."

        if day3_joint_line_choice == "shared_picture":
            vale "Your joint summary reads: 'We failed to establish a shared picture of the emergency before acting.'"
            vale "That is a significant thing to agree to in writing."
            j "It was accurate."
            i "We thought so."
        elif day3_joint_line_choice == "urgency_control":
            vale "Joint summary: 'Urgency and control split the room before either could be translated.'"
            j "Yes."
            vale "That is also a specific thing to put in a record."
        else:
            vale "The joint summary is on file."

    # Check for consistency with Day 1 briefing framing
    if day1_briefing_describe_choice == "generous" and day3_joint_line_choice != "unsigned":
        vale "Mr. Covier. Your Day 1 framing of Ms. Rodriguez's decision was notably more charitable than your written statement. The worksheet reflects a similar evolution."
        j "The spoken version was accurate. The written version needed correcting."
        vale "Noted."

    vale "I am going to ask you both something. Honest answers. Not brave ones. Not clean ones."

    vale "Mr. Covier. If you could go back to the moment Ms. Rodriguez moved toward the breach — knowing what you know now — what would you do differently?"

    menu:
        "I would have gone with her.":
            j "I would have gone with her."

            pause 1.0

            vale "Leaving the cabin."

            show jack tired
            j "Leaving someone else in charge and going with her. So she was not alone."

            show iria vulnerable

            n "Iria did not look at him. But she stopped looking away."

            vale "That is a significant revision."

            j "It is an honest one."

            $ interpret_action("iria", "hearing_would_go_with", action_tags=["repair_truth_disclosure"], context_tags=["public", "high_effort", "costly"])

        "I would have made the hold sound less like a wall.":
            j "I would have made the hold sound less like a wall."

            vale "Meaning."

            show jack regret
            j "Meaning 'not yet' instead of 'no.' I would have told her I heard what she was trying to do before I told her why I thought she should not."

            show iria skeptical

            i "That is a very precise regret."

            j "Most of mine are."

            $ interpret_action("iria", "hearing_would_soften_hold", action_tags=["repair_boundary_renegotiation"], context_tags=["public", "high_effort"])

        "I would still hold the cabin.":
            j "I would still hold the cabin."

            vale "Even knowing the outcome."

            j "The outcome is that everyone in the cabin survived. I cannot regret that."

            show iria angry

            i "And Mira?"

            j "I do not have an answer for Mira that does not cost someone else."

            $ interpret_action("iria", "hearing_would_still_hold", action_tags=["rupture_value_conflict"], context_tags=["public", "high_impact"])

        "I do not know.":
            j "I do not know."

            vale "That is not an answer this room can use."

            j "It is the only honest one I have."

            pause 1.5

            vale "Fair enough."

            $ interpret_action("iria", "hearing_unknown", action_tags=["repair_time_space"], context_tags=["public"])

    vale "Ms. Rodriguez. Same question. What would you do differently?"

    if _iria_state.trust >= 0.4 and _iria_state.shared_reality >= 0.4:
        i "I would have taken thirty seconds to make a plan before I went. I would have told him I was going instead of telling him to move."

        n "Jack looked at the worksheet on the table between them."

        i "I still would have gone."

        vale "Noted."

    elif _iria_state.trust >= 0.25:
        i "I would have asked for a partner instead of going alone."

        vale "Would you have waited for one?"

        i "I do not know."

        vale "That is at least consistent."

    else:
        i "I would not change the decision. I would change who I expected to understand it."

        vale "Rodriguez."

        i "That was honest. You asked for honest."

    vale "This review is suspended pending recovery operations. Neither of you is cleared for solo field assignments until further notice."

    vale "You are both assigned to joint logistics for the remainder of the week. That is not a reward. It is a practical decision."

    n "Vale closed the file."

    vale "Dismissed."

    play sound "audio/chair_scrape.ogg"
    n "They stood. Chairs scraped. The recorder clicked off."
    n "Jack turned left into the corridor. Iria turned right."
    n "Then she stopped."

    if _iria_state.warmth >= 0.3:
        i "Jack."
        j "Yes?"
        i "That was not nothing. What you said in there."
        n "She walked away before he could answer."
    else:
        n "She did not turn around."
        n "The corridor emptied."

    stop ambience fadeout 2.0

    return
