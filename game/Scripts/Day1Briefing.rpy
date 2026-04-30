# Day 1 Briefing — Jack + Iria in front of Director Vale.
# First time in the same room since the crash. Formal setting.
# Two choice points: how Jack describes Iria's decision, and whether
# he would make the same call again.

label day1_briefing:

    scene bg_briefing_room
    with dissolve

    n "Mid-morning. The briefing room smelled like damp coats and hard white light."
    n "Route maps were pinned along the rear wall. A recorder was already running. Several crash survivors sat along the back row, quiet and restless."

    show jack neutral at left
    show iria neutral at right
    with dissolve

    n "Jack and Iria stood on opposite sides of the same table. Neither sat."
    hide jack
    hide iria
    show director vale neutral at center
    with dissolve
    vale "This is a preliminary review, not a fault hearing."

    vale "We are establishing sequence, conditions, and current needs."

    vale "Accuracy matters. Precision matters. If you are uncertain, say uncertain."

    vale "Covier. Rodriguez. Start at the point after impact."

    show jack neutral at left
    with dissolve
    show vale neutral at right
    with move
    

    j "Immediately after the impact, the emergency lights came on. The cabin was tilted. The pilot was unconscious. We had multiple injured students and a breach near the rear."

    vale "Who took charge of the cabin?"

    menu:
        "I did":
            $ day1_briefing_jack_response_1 = "triage"
            j "I initiated triage and headcount."
        "No one exactly took charge":
            $ day1_briefing_jack_response_1 = "no_charge"
            j "No one exactly took charge. We all did what we could."
        "I checked the outside for survivors. I found nothing." if prologue_action == "check_outside":
            $ day1_briefing_jack_response_1 = "outside"
            j "I checked the outside for survivors. I found nothing."
        "I went for the pilot. Iria stayed behind to count the students." if prologue_action == "secure_pilot":
            $ day1_briefing_jack_response_1 = "outside"
            j "I went outside the craft to check on the pilot. Iria stayed behind to count the students."

    show value neutral at center
    with move
    show iria neutral at right
    with dissolve

    if day1_briefing_jack_response_1 == "outside":
        i "Right, *YOU* could run outside, but *I* couldn't?"
        vale "Ms. Rodriguez, please."
        n "Iria crossed her arms and looked away."
    else:
        if rupture_tone == "order":
            i "No, you ran outside, then came back in trying to tell us what to do like some kinda hero."
        elif rupture_tone == "plead":
            i "You went outside first."
        elif rupture_tone == "calm":
            i "Pfft. Right. You were running around all over the place trying to figure out what to do."
        elif rupture_tone == "move" and day1_briefing_jack_response_1 == "no_charge":
            i "You're being too vague. You went —"
            vale "Ms. Rodriguez, please."
            n "Iria crossed her arms and looked away."
        else: 
            i "Bullshit."

    n "A short silence. Vale watched them closely."

    vale "Well, Ms. Rodriguez? You might as well clarify the record."

    hide jack
    with dissolve
    show vale at left
    with move

    if prologue_action == "secure_pilot":
        i "When we crashed, Jack asked me to check the others while he checked on the pilot. The door to the cockpit was jammed shut, so Jack went outside to go around the craft."
    else:
        i "When we crashed, Jack rushed outside. I thought it was important to check on the others."

    i "When he returned, he ordered everyone to stay in the transport."

    if day1_morning_jack_response_1 != "shutting down" and day1_morning_jack_response_2 != "shutting down":
        show vale neutral at center
        with move
        show jack neutral at left
        with dissolve
        if day1_morning_jack_response_2 == "doubt":
            j "... It seemed like the right thing to do at the time."
        elif day1_morning_jack_response_1 == "defensiveness" or day1_morning_jack_response_2 == "defensiveness":
            j "I was trying to make sure that no one wandered off into the storm."
        elif day1_morning_jack_response_2 == "doubling down":
            j "I made a judgement call."
        else: 
            j "I was trying to make sure that no one wandered off into the storm."

    i "I had completed a count by then and realized that we were missing someone."

    n "There was a pause."

    j "That she was not in the cabin. Not that pursuit was safe."

    i "I did not say safe."

    vale "Did either of you have visual confirmation of Santos outside the transport?"

    j "No."

    i "No."

    safety_officer "Did either of you have a stable route read beyond the immediate crash perimeter?"

    j "No."

    i "No."

    vale "Then tell me where the disagreement actually began."

    n "Jack and Iria looked at each other for the first time since the scene began."

    j "When Rodriguez tried to leave the cabin."

    i "When Covier decided the hold was the whole answer."

    vale "One at a time."

    vale "Mr. Covier. Say it plainly."

    # CHOICE 1: How Jack describes Iria's decision to Vale.
    # This is the first public interpretation of the rupture.
    n "How does Jack describe what she did?"
    menu:
        "She moved because Santos was ours and she thought delay meant losing her":
            j "She moved because Santos was one of ours and she thought delay meant losing her."

            i "That is closer."

            safety_officer "Closer than what."

            i "Closer than reckless."

            vale "Did you agree with her judgment?"

            j "No."

            vale "Then why frame it that way?"

            j "Because that is why she moved."

            i "And because it sounds better in a room like this."

            j "It sounds accurate."

            i "Yeah. It does."

            $ interpret_action("iria", "briefing_describe_duty", action_tags=["repair_truth_disclosure"], context_tags=["public", "high_effort"])

        "She chose pursuit over the cabin after the hold was called":
            j "She chose pursuit over the cabin after the hold was called."

            i "You say that like the cabin and Mira were two separate problems."

            j "They were two immediate problems."

            i "One of them was outside because nobody in here was going to move."

            vale "Ms. Rodriguez, you will have your turn."

            i "He is having mine for me. I thought I would help."

            $ interpret_action("iria", "briefing_describe_pursuit", action_tags=["rupture_value_conflict"], context_tags=["public"])

        "She made a judgment I could not support":
            j "She made a judgment I could not support."

            vale "Support or stop?"

            j "Both."

            i "There it is."

            safety_officer "Clarify that."

            i "He wants the clean version where he was responsible and I was impossible."

            j "That is not what I said."

            i "No. You are being careful."

            $ interpret_action("iria", "briefing_describe_judgment", action_tags=["rupture_boundary"], context_tags=["public"])

        "I told her not to go":
            j "I told her not to go."

            vale "On what grounds."

            j "Visibility, terrain, injured students, compromised beacon, unconscious pilot."

            i "And because he thought that should settle it."

            j "I thought it should matter."

            i "It did matter. It just was not the only thing that did."

            $ interpret_action("iria", "briefing_describe_told_no", action_tags=["rupture_boundary"], context_tags=["public", "high_impact"])

    # Iria's statement — shared across branches.
    vale "Ms. Rodriguez. Why did you leave."

    i "Mira was missing. The breach was open. Every minute we sat in there was a minute she was alone in a storm."

    safety_officer "You left alone."

    i "Yes."

    safety_officer "Why."

    i "Because he was standing in the way."

    vale "Covier went outside the cabin himself after impact. Is that correct?"

    j "I did a perimeter check. Brought two students back in. Recovered the pilot."

    i "He went outside. He used his judgment. Then he stood in front of the breach and told me I could not use mine."

    vale "Rodriguez."

    i "That is what happened."

    n "A few students in the back shifted."

    vale "Mr. Covier. Did you physically prevent her from leaving?"

    j "No. I stood in front of the breach."

    i "Same thing."

    j "I did not touch you."

    i "You didn't have to."

    vale "Did you believe she would stay?"

    j "No."

    vale "Then why stand there?"

    n "He didn't answer for a second. His hands were flat on the table."

    j "Because I didn't know what else to do."

    n "The room was quiet for a second after that."

    safety_officer "When Ms. Rodriguez left the cabin, what did you do?"

    j "I stayed with the injured, closed the breach as much as we could, and continued triage."

    i "He did."

    n "That landed harder than either of them wanted it to."

    vale "Would you make the same call again?"

    n "The room went still."

    # CHOICE 2: Would Jack make the same call?
    # This reveals whether he is doubling down or beginning to question.
    n "Would he?"
    menu:
        "I would keep the survivors together":
            j "I would keep the survivors together."

            i "And Santos?"

            j "If I could."

            i "But not if it cost the shape of the room."

            vale "That is enough."

            $ interpret_action("iria", "briefing_same_call_survivors", action_tags=["rupture_value_conflict"], context_tags=["public"])

        "I would not pretend it solved the whole problem":
            j "I would not pretend it solved the whole problem."

            show iria skeptical

            n "Iria looked at him, sharp and brief."

            vale "Then what did it solve?"

            j "It kept the cabin from becoming two emergencies."

            i "And left the first one in the dark."

            $ interpret_action("iria", "briefing_same_call_imperfect", action_tags=["repair_truth_disclosure"], context_tags=["public", "high_effort"])

        "I still think splitting the cabin was worse":
            j "I still think splitting the cabin was worse."

            i "Then say that. Not responsible. Not necessary. Worse."

            j "Fine. Worse."

            i "Good. At least that sentence knows what it costs."

            $ interpret_action("iria", "briefing_same_call_worse", action_tags=["rupture_value_conflict"], context_tags=["public", "high_impact"])

        "I do not know":
            j "I do not know."

            safety_officer "You acted quickly at the scene."

            j "That does not make the answer cleaner now."

            i "No. It does not."

            $ interpret_action("iria", "briefing_same_call_unknown", action_tags=["repair_boundary_renegotiation"], context_tags=["public"])

    # Shared closing.
    vale "Enough."

    n "Vale closed the file in front of him."

    vale "Neither of you is being charged in this room with misconduct. That does not make either account complete."

    safety_officer "You will both submit written statements by evening bell. Separate. No collaboration."

    vale "Do not confuse conviction with clarity. We are still looking for Santos. Do not turn this into a performance for the rest of the cohort."

    n "He looked past them to the students in the back row. A few of them looked down."

    vale "Dismissed."

    n "Chairs scraped. Papers shifted. The room started moving again around Jack and Iria."

    n "Jack reached for his copy of the statement packet at the same time Iria reached for hers. Their hands stopped short of touching. Neither yielded first. Then both pulled back."

    i "After you."

    j "No. Go ahead."

    n "Iria took the packet and stepped away from the table."
    n "Jack waited until she had already reached the door before he moved."
    n "Neither of them looked back."

    return
