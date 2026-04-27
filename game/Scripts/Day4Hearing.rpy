# Day 4 Hearing — Formal review of the crash response.
# Maps to storyboard S7. Cooper presides. Jack and Iria must give
# accounts in the same room under institutional pressure.
# The hearing outcome varies by accumulated relationship state.

label day4_hearing:

    scene bg_hearing_room
    with dissolve

    n "Morning. The hearing room was smaller than the briefing room and better lit, which made it worse. Two chairs faced a table where Rachel Cooper sat with a printed summary, a recorder, and a faculty safety officer Jack had not seen before."
    n "There were no students in the back row this time. Just walls."

    show jack guarded at left
    show iria controlled_distance at right
    with dissolve

    cooper "Sit down."

    n "They sat. The chairs were close enough that Jack could hear Iria's breathing. Neither of them commented on it."

    cooper "Sit down. Both of you."

    n "Cooper's voice was level."

    cooper "This is a formal conduct review. Not a disciplinary hearing. Not yet."

    n "She let the 'not yet' sit. She was good at that — making the room feel the weight of what she wasn't saying."

    cooper "I have the report. The worksheet. Your statements. What I don't have is a version of this that makes sense."

    safety_officer "You will each answer when addressed. Do not speak over each other. Do not address each other unless invited to."

    cooper "Covier. The crash-site hold. Whose call was that?"

    j "Mine."

    cooper "On what authority?"

    j "Situational. Pilot was unconscious. No senior officer present. I had the clearest line of sight to the cabin state."

    cooper "Rodriguez. Do you agree with that characterization?"

    # State-gated response from Iria.
    $ _iria_state = get_relationship_state("iria")

    if _iria_state.shared_reality >= 0.4:
        i "He took charge. I didn't agree with what he did with it, but... yeah. He took charge."
        n "That was more than she'd given him anywhere before. Cooper noticed. Jack noticed too."
    elif _iria_state.trust >= 0.3:
        i "He took charge. Whether he should have is a different question."
        n "Measured. More measured than she'd been two days ago. Like she was choosing her words for the first time instead of throwing them."
    else:
        i "He decided he was in charge and then he stood in my way."
        n "Flat. Not angry. Worse — done."

    cooper "The worksheet from yesterday's seminar lists the information failure as — let me read this — 'the breach and missing passenger status were identified before cabin conditions were fully controlled.'"

    cooper "Whose language is that?"

    j "Mine."

    i "I approved it."

    cooper "And the conduct failure. You wrote: 'I made the hold sound finished.' She wrote: 'I left without making room for anyone else to move with me.'"

    n "Cooper set the worksheet down."

    cooper "Those are two different failures."

    j "Yes."

    cooper "They are also two people who have been thinking about this."

    n "That was not a compliment. It was an observation about what thinking looks like when it still has not reached agreement."

    # The critical question.
    cooper "I am going to ask you both something and I want honest answers. Not brave ones. Not clean ones. Honest."

    cooper "Mr. Covier. If you could go back to the moment Ms. Rodriguez moved toward the breach — knowing what you know now — what would you do differently?"

    # CHOICE 1: Jack's answer to Cooper.
    n "What would he have done?"
    menu:
        "I would have gone with her":
            j "I would have gone with her."

            n "The room went very quiet."

            cooper "Leaving the cabin."

            j "Leaving someone else in charge of the cabin and going with her. So she was not alone."

            show iria vulnerable

            n "Iria did not look at him. But she stopped looking away."

            cooper "That is a significant revision."

            j "It is an honest one."

            $ interpret_action("iria", "hearing_would_go_with", action_tags=["repair_truth_disclosure"], context_tags=["public", "high_effort", "costly"])

        "I would have made the hold sound less like a wall":
            j "I would have made the hold sound less like a wall."

            cooper "Meaning."

            j "Meaning I would have said 'not yet' instead of 'no.' I would have told her I heard what she was trying to do before I told her why I thought she should not."

            show iria skeptical

            i "That is a very precise regret."

            j "Most of mine are."

            $ interpret_action("iria", "hearing_would_soften_hold", action_tags=["repair_boundary_renegotiation"], context_tags=["public", "high_effort"])

        "I would still hold the cabin":
            j "I would still hold the cabin."

            cooper "Even knowing the outcome."

            j "The outcome is that everyone in the cabin survived. I cannot regret that."

            show iria angry

            i "And Mira?"

            j "I do not have an answer for Mira that does not cost someone else."

            n "The room felt smaller after that."

            $ interpret_action("iria", "hearing_would_still_hold", action_tags=["rupture_value_conflict"], context_tags=["public", "high_impact"])

        "I do not know":
            j "I do not know."

            cooper "That is not an answer this room can use."

            j "It is the only honest one I have."

            n "Cooper studied him for a long moment."

            cooper "Fair enough."

            $ interpret_action("iria", "hearing_unknown", action_tags=["repair_time_space"], context_tags=["public"])

    # Cooper turns to Iria.
    cooper "Ms. Rodriguez. Same question. What would you do differently?"

    # Iria's answer is state-gated — not a player choice.
    if _iria_state.trust >= 0.4 and _iria_state.shared_reality >= 0.4:
        i "I would have taken thirty seconds to make a plan before I went. I would have told him I was going instead of telling him to move."

        n "Jack looked at the worksheet in front of Cooper. The sentence they had written together. The sentence that was ugly enough to be true."

        i "I still would have gone."

        cooper "Noted."

    elif _iria_state.trust >= 0.25:
        i "I would have asked for a partner instead of going alone."

        cooper "Would you have waited for one?"

        i "I do not know."

        cooper "That is at least consistent."

    else:
        i "I would not change the decision. I would change who I expected to understand it."

        n "That was aimed at Jack and they both knew it."

        cooper "Rodriguez."

        i "That was honest. You asked for honest."

    # Closing.
    cooper "This review is suspended pending recovery operations. Neither of you is cleared for solo field assignments until further notice."

    cooper "You are both assigned to joint logistics for the remainder of the week. That is not a reward. It is a practical decision."

    n "She closed the file."

    cooper "Dismissed."

    n "They stood. The chairs scraped. The recorder clicked off."
    n "In the corridor outside, the institutional light was the same flat white it always was. Jack turned left. Iria turned right."
    n "Then she stopped."

    if _iria_state.warmth >= 0.3:
        i "Jack."
        j "Yes?"
        i "That was not nothing. What you said in there."
        n "She walked away before he could answer. But she had said it."
    else:
        n "She did not turn around. He did not call after her."
        n "The corridor emptied between them."

    return
