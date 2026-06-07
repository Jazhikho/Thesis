# Day 1 Briefing — Jack + Iria + Director Vale + Safety Officer.
# First time in the same room since the crash. Formal setting.
#
# Cascading flags:
#   prologue_action     → which triage choices are available; affects Iria's opening line
#   rupture_tone        → affects Iria's first challenge in the room
#   day1_morning_jack_response_1/2 → affect the "why stand there" moment and Choice 2 gating
#
# New flags set here:
#   day1_briefing_jack_response_1   → how Jack accounts for himself (used in Day 2)
#   day1_briefing_describe_choice   → how Jack frames Iria (affects Iria's Choice 3 reaction)

label day1_briefing:

    scene bg_briefing_room
    with dissolve

    play ambience "audio/institutional_room_tone.ogg" fadein 2.0

    n "Mid-morning. The briefing room smelled like damp coats and hard white light."
    n "Route maps pinned along the rear wall. A recorder already running. Crash survivors along the back row — quiet, restless, watching."

    show jack guarded at left
    show iria controlled_distance at right
    with dissolve

    n "Jack and Iria stood on opposite sides of the same table. Neither sat."
    n "They did not look at each other. Not yet."

    pause 1.0

    n "Then they did."

    pause 1.5

    hide jack
    hide iria
    show vale neutral at center
    with dissolve

    vale "This is a preliminary review. Not a fault hearing."
    vale "We are establishing sequence, conditions, and current needs."
    vale "Accuracy matters. Precision matters. If you are uncertain, say uncertain."
    vale "Covier. Rodriguez. Start at the point after impact."

    show jack guarded at left
    with dissolve
    show vale neutral at right
    with move

    j "Emergency lights came on. Cabin was tilted. Pilot was unconscious. Multiple injured students. A breach near the rear."

    vale "Who took charge?"

    menu:
        "I did.":
            $ day1_briefing_jack_response_1 = "triage"
            j "I initiated triage and headcount."
        "No one took charge exactly.":
            $ day1_briefing_jack_response_1 = "no_charge"
            j "No one took charge exactly. We all did what we could."
        "I went outside to check for survivors." if prologue_action == "check_outside":
            $ day1_briefing_jack_response_1 = "outside"
            j "I went outside to check for survivors. I found nothing beyond the immediate perimeter."
        "I went for the pilot. Iria ran headcount inside." if prologue_action == "secure_pilot":
            $ day1_briefing_jack_response_1 = "outside"
            j "The cockpit door was jammed. I went outside to reach the pilot from the rear. Iria ran headcount inside."

    show vale neutral at center
    with move
    show iria controlled_distance at right
    with dissolve

    # Iria's first challenge — varies by what Jack claimed and how the rupture went.
    if day1_briefing_jack_response_1 == "outside":
        if rupture_tone == "order":
            i "He ran outside, came back in, and then told the rest of us we couldn't move."
        else:
            i "He went outside. Then came back in and said no one leaves."
        vale "Ms. Rodriguez."
        n "She stopped. Didn't look away."
    elif rupture_tone == "order":
        i "He went outside first. Then came back and acted like that didn't happen."
    elif rupture_tone == "plead":
        i "He went outside first."
    elif rupture_tone == "calm":
        i "He went outside, came back, and then told us to stay put."
    elif day1_briefing_jack_response_1 == "no_charge" and rupture_tone == "move":
        i "That's vague. He went outside —"
        vale "Ms. Rodriguez."
        n "She crossed her arms and looked away."
    else:
        i "Bullshit."

    n "A short silence. Vale watched them."

    vale "Ms. Rodriguez. You might as well clarify the record."

    hide jack
    with dissolve
    show vale neutral at left
    with move

    if prologue_action == "secure_pilot":
        i "When we crashed, Jack asked me to check on the others while he checked on the pilot. The cockpit door was jammed, so he went outside to go around the craft."
    else:
        i "When we crashed, Jack went outside. I checked on the others."

    i "When he returned, he told everyone to stay inside the transport."

    # Flag-based: Jack adds a line here if he wasn't completely shut down with Asuka.
    if not (day1_morning_jack_response_1 == "shutting down" and day1_morning_jack_response_2 == "shutting down"):
        show vale neutral at center
        with move
        show jack guarded at left
        with dissolve
        if day1_morning_jack_response_2 == "doubt":
            j "...It seemed like the right call at the time."
        elif day1_morning_jack_response_2 == "doubling down":
            j "I made a judgment call."
        else:
            j "I was trying to keep anyone else from going into the storm."
    else:
        show vale neutral at center
        with move
        show jack guarded at left
        with dissolve

    i "I had completed a count and realized we were short."

    pause 1.0

    j "That she was not in the cabin. Not that pursuit was safe."

    i "I did not say safe."

    safety_officer "Did either of you have visual confirmation of Santos outside the transport?"

    j "No."

    i "No."

    safety_officer "A stable route read beyond the crash perimeter?"

    j "No."

    i "No."

    vale "Tell me where the disagreement began."

    n "They looked at each other."

    j "When Rodriguez tried to leave the cabin."

    i "When Covier decided the hold was the whole answer."

    vale "One at a time."
    vale "Mr. Covier. Say it plainly."

    menu:
        "She moved because Santos was ours and she thought delay meant losing her." if not (day1_morning_jack_response_1 in ("doubling down", "shutting down") and day1_morning_jack_response_2 in ("doubling down", "shutting down")):
            $ day1_briefing_describe_choice = "generous"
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

        "She chose pursuit over the cabin after the hold was called.":
            $ day1_briefing_describe_choice = "factual"
            j "She chose pursuit over the cabin after the hold was called."

            i "You say that like the cabin and Mira were two separate problems."

            j "They were two immediate problems."

            i "One of them was outside because nobody in here was going to move."

            vale "Ms. Rodriguez, you will have your turn."

            i "He is having mine for me. I thought I would help."

            $ interpret_action("iria", "briefing_describe_pursuit", action_tags=["rupture_value_conflict"], context_tags=["public"])

        "She made a judgment I could not support.":
            $ day1_briefing_describe_choice = "contained"
            j "She made a judgment I could not support."

            vale "Support or stop?"

            j "Both."

            i "There it is."

            safety_officer "Clarify that."

            i "He wants the version where he was responsible and I was impossible."

            j "That is not what I said."

            i "No. You are being careful."

            $ interpret_action("iria", "briefing_describe_judgment", action_tags=["rupture_boundary"], context_tags=["public"])

        "I told her not to go.":
            $ day1_briefing_describe_choice = "directive"
            j "I told her not to go."

            vale "On what grounds."

            j "Visibility. Terrain. Injured students. Compromised beacon. Unconscious pilot."

            i "And because he thought that should settle it."

            j "I thought it should matter."

            i "It did matter. It just was not the only thing that did."

            $ interpret_action("iria", "briefing_describe_told_no", action_tags=["rupture_boundary"], context_tags=["public", "high_impact"])

    vale "Ms. Rodriguez. Why did you leave."

    i "Mira was missing. The breach was open. Every minute we sat there was a minute she was alone in a storm."

    safety_officer "You left alone."

    i "Yes."

    safety_officer "Why."

    i "Because he was standing in the way."

    vale "Covier went outside the cabin himself after impact. Is that correct?"

    j "Perimeter check. Brought two students back in. Recovered the pilot."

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

    n "His hands were flat on the table."

    # How Jack gets to the honest answer depends on how open he's been.
    if day1_morning_jack_response_1 == "shutting down" and day1_morning_jack_response_2 == "shutting down":
        # Fully closed. He gives something defended first.
        show jack guarded
        j "I was managing what was in front of me."
        vale "That is not an answer."
        pause 2.0
        show jack tired
        j "Because I didn't know what else to do."
    elif day1_morning_jack_response_2 == "doubling down":
        # Has been defending most of the morning. Still tries to justify before breaking.
        j "I was trying to keep the cabin from losing anyone else."
        vale "Mr. Covier."
        pause 1.5
        j "Because I didn't know what else to do."
    else:
        # Showed some vulnerability with Asuka. It comes out here too.
        pause 2.0
        j "Because I didn't know what else to do."

    show iria focused

    safety_officer "When Ms. Rodriguez left the cabin, what did you do?"

    j "I stayed with the injured. Closed the breach as much as we could. Continued triage."

    if rupture_tone == "plead":
        pause 1.5

    i "He did."

    vale "Would you make the same call again?"

    # Choice 3: Iria's reactions vary by both Jack's answer AND how he described her earlier.
    menu:
        "I would keep the survivors together.":
            j "I would keep the survivors together."

            if day1_briefing_describe_choice == "generous":
                i "And Santos? You called her one of ours."
                j "If I could."
            else:
                i "And Santos?"
                j "If I could."

            i "But not if it cost the shape of the room."

            vale "That is enough."

            $ interpret_action("iria", "briefing_same_call_survivors", action_tags=["rupture_value_conflict"], context_tags=["public"])

        "I would not pretend it solved the whole problem.":
            j "I would not pretend it solved the whole problem."

            show iria skeptical

            vale "Then what did it solve?"

            j "It kept the cabin from becoming two emergencies."

            i "And left the first one in the dark."

            if day1_briefing_describe_choice == "generous":
                pause 1.0
                i "That's something."

            $ interpret_action("iria", "briefing_same_call_imperfect", action_tags=["repair_truth_disclosure"], context_tags=["public", "high_effort"])

        "I still think splitting the cabin was worse.":
            j "I still think splitting the cabin was worse."

            i "Then say that. Not responsible. Not necessary. Worse."

            j "Fine. Worse."

            i "Good. At least that sentence knows what it costs."

            $ interpret_action("iria", "briefing_same_call_worse", action_tags=["rupture_value_conflict"], context_tags=["public", "high_impact"])

        "I do not know.":
            j "I do not know."

            safety_officer "You acted quickly at the scene."

            j "That does not make the answer cleaner now."

            i "No. It does not."

            $ interpret_action("iria", "briefing_same_call_unknown", action_tags=["repair_boundary_renegotiation"], context_tags=["public"])

    vale "Enough."

    n "Vale closed the file in front of him."

    vale "Neither of you is being charged in this room with misconduct. That does not make either account complete."

    safety_officer "You will both submit written statements by evening bell. Separate. No collaboration."

    vale "Do not confuse conviction with clarity. We are still looking for Santos. Do not turn this into a performance for the rest of the cohort."

    n "He looked past them to the students in the back row. A few of them looked at the floor."

    vale "Dismissed."

    n "Chairs scraped. Papers shifted."

    n "Jack reached for his copy of the statement packet at the same time Iria reached for hers."

    pause 1.0

    n "Their hands stopped short of touching."

    pause 1.0

    n "Neither yielded. Then both pulled back."

    i "After you."

    j "No. Go ahead."

    n "She took the packet and stepped away from the table."
    n "He waited until she had already reached the door."
    n "Then he moved."

    return                                                                                                                                                                                                                               