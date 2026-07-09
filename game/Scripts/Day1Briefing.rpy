# Day 1 Briefing — Jack + Iria + Director Vale.
# First time in the same room since the crash. Formal setting.
#
# Cascading flags:
#   prologue_action     → which triage choices are available; affects Iria's opening line
#   rupture_tone        → affects Iria's first challenge in the room
#   day1_morning_jack_response_1/2 → affect prelude, describe-Iria gating, and "why stand there"
#
# New flags set here:
#   day1_command_claim              → claimed / shared — how Jack answers "Who took charge?"
#   day1_briefing_describe_choice   → how Jack frames Iria (generous, defer, shared_split,
#                                     factual, contained, procedural)
#   day1_briefing_shared_split_stop → stop-reason id (shared_split follow-up and why-stand menu)
#   day1_briefing_contained_wrong     → why Jack called the decision wrong (contained path)
#   day1_briefing_procedural_leaf     → procedural rupture/menu follow-up id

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
    n "Neither looked at each other."

    pause 1.0

    hide jack
    hide iria
    show vale neutral at center
    with dissolve

    vale "This is a preliminary review. Not a fault hearing."
    vale "We are establishing sequence, conditions, and current needs."
    vale "Accuracy matters. Precision matters. If you are uncertain, say uncertain."
    vale "Mr. Covier. Start at the point after impact."

    show jack guarded at left
    with dissolve
    show vale neutral at right
    with move

    j "The emergency lights came on. I observed that the cabin was tilted, and saw that there were multiple injured students. I also saw that there was a breach near the rear."

    vale "Who took charge?"

    menu:
        "I did.":
            $ day1_command_claim = "claimed"
            j "I did."
        "No one, exactly. We did what needed doing.":
            $ day1_command_claim = "shared"
            j "No one, exactly. We did what needed doing."

    vale "And then?"

    if prologue_action == "check_outside":
        j "I assessed the immediate area, and then prioritized the cabin."
    else:
        j "I went to secure the pilot while Iria ran headcount."

    show vale neutral at center
    with move
    show iria controlled_distance at right
    with dissolve

    # Iria's first challenge — varies by how the rupture went.
    if rupture_tone == "order":
        i "You weaselly fuck!"
        vale "Ms. Rodriguez -"
        i "He went outside first. Then came back and acted like that didn't happen."
        vale "Ms. Rodriguez."
        i "You want the facts right? Why don't you tell it like it is, Jack?"
        vale "Ms. Rodriguez!"
        pause 1.0
        n "Iria crossed her arms and looked away."
        j "... Ms. Rodriguez is correct, sir. I wasn't being precise."
    elif rupture_tone == "plead":
        i "He went outside first."
        vale "Ms. Rodriguez?"
        n "Iria was silent for a moment, then shrugged."
        i "Jack wasn't being precise, sir. I just wanted to make sure the record was clear."
    elif rupture_tone == "calm":
        i "He went outside, came back, and then told us to stay put."
        vale "Mr. Covier?"
        pause 1.0
        if prologue_action == "check_outside":
            j "Iria is correct, sir. I went out to check for survivors."
        else:
            j "Iria is correct, sir. The cockpit door was jammed, so I went outside to see if I could reach the pilot externally."
    elif rupture_tone == "move":
        i "Aren't you being a little vague?"
        vale "Ms. Rodriguez."
        n "She crossed her arms and looked away."
    else:
        i "Bullshit."

    n "A short silence. Vale watched them."

    vale "Well, Ms. Rodriguez. You might as well clarify the record."

    hide jack
    with dissolve
    show vale neutral at left
    with move

    if prologue_action == "secure_pilot":
        i "When we crashed, Jack asked me to check on the others while he checked on the pilot."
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
            j "I didn't see anyone outside. I... may have missed something, but the area seemed clear."
            $ adjust_relationship_axes("iria", trust=0.04, motive_intelligibility=0.05, shared_reality=0.08)
            if rupture_tone == "order":
                $ adjust_relationship_axes("iria", trust=-0.05, boundary_respect=0.04)
            elif rupture_tone == "plead":
                $ adjust_relationship_axes("iria", trust=0.02, warmth=0.03)
            elif rupture_tone == "calm":
                $ adjust_relationship_axes("iria", motive_intelligibility=0.03)
            elif rupture_tone == "move":
                $ adjust_relationship_axes("iria", trust=0.04)
        elif day1_morning_jack_response_2 == "doubling down":
            vale "Mr. Covier?"
            j "Given the conditions, I responded with the best information I had at the time."
            if prologue_action == "check_outside":
                j "I limited my search to the immediate perimeter, and returned immediately."
            elif prologue_action == "secure_pilot":
                j "I didn't move outside the immediate area, and once I saw that the pilot was alive but unconscious, I returned to the cabin."
            $ adjust_relationship_axes("iria", motive_intelligibility=0.05, shared_reality=0.08, trust=-0.03)
            if rupture_tone == "order":
                $ adjust_relationship_axes("iria", trust=-0.04, boundary_respect=-0.04)
            elif rupture_tone == "plead":
                $ adjust_relationship_axes("iria", motive_intelligibility=0.02)
            elif rupture_tone == "move":
                $ adjust_relationship_axes("iria", trust=-0.05)
        elif day1_morning_jack_response_2 == "defensiveness":
            if prologue_action == "check_outside":
                j "The storm didn't need more people in it."
            else:
                j "I had injured in the cabin. I wasn't losing anyone else out there."
            $ adjust_relationship_axes("iria", motive_intelligibility=0.03, shared_reality=0.04, trust=-0.03)
            if prologue_action == "check_outside":
                $ adjust_relationship_axes("iria", trust=-0.03, motive_intelligibility=-0.02)
            if rupture_tone == "order":
                $ adjust_relationship_axes("iria", trust=-0.05, boundary_respect=-0.04)
            elif rupture_tone == "plead":
                $ adjust_relationship_axes("iria", trust=0.02)
            elif rupture_tone == "calm":
                $ adjust_relationship_axes("iria", motive_intelligibility=0.02)
            elif rupture_tone == "move":
                $ adjust_relationship_axes("iria", trust=-0.03, warmth=-0.03)
        else:
            $ adjust_relationship_axes("iria", motive_intelligibility=0.03, shared_reality=0.04, trust=-0.03)
            if rupture_tone == "order":
                $ adjust_relationship_axes("iria", trust=-0.05, boundary_respect=-0.04)
            elif rupture_tone == "plead":
                $ adjust_relationship_axes("iria", trust=0.02)
            elif rupture_tone == "calm":
                $ adjust_relationship_axes("iria", motive_intelligibility=0.02)
            elif rupture_tone == "move":
                $ adjust_relationship_axes("iria", trust=-0.03, warmth=-0.03)
    else:
        if prologue_action == "check_outside":
            if rupture_tone == "order":
                $ adjust_relationship_axes("iria", trust=-0.08, warmth=-0.05, motive_intelligibility=-0.05, shared_reality=-0.055, boundary_respect=-0.04)
            elif rupture_tone == "plead":
                $ adjust_relationship_axes("iria", trust=-0.06, shared_reality=-0.055)
            elif rupture_tone == "calm":
                $ adjust_relationship_axes("iria", trust=-0.06, shared_reality=-0.05)
            else:
                $ adjust_relationship_axes("iria", trust=-0.08, warmth=-0.05, shared_reality=-0.055)
        else:
            if rupture_tone == "order":
                $ adjust_relationship_axes("iria", trust=-0.07, boundary_respect=-0.06, shared_reality=-0.05)
            elif rupture_tone == "plead":
                $ adjust_relationship_axes("iria", trust=-0.05, shared_reality=-0.04)
            elif rupture_tone == "calm":
                $ adjust_relationship_axes("iria", trust=-0.05, shared_reality=-0.04)
            else:
                $ adjust_relationship_axes("iria", trust=-0.06, shared_reality=-0.05)

    i "I had completed a count and realized we were short."

    pause 1.0

    j "We both then realized that Santos was not in the cabin."

    vale "And then?"

    n "They looked at each other, then away."

    j "Ms. Rodriguez tried to leave the cabin -"

    i "- And you tried to tell me no."

    vale "One at a time."

    $ _iria_state = get_relationship_state("iria")

    menu:
        "Let Iria answer.":
            $ day1_briefing_describe_choice = "defer"
            if _iria_state.trust >= 0.45:
                show iria focused
                i "Mira was missing. The breach was open. He called the hold. Waiting did not feel neutral."
                n "She kept her eyes on Vale."
                $ adjust_relationship_axes("iria", trust=0.04, boundary_respect=0.05)
            elif _iria_state.trust >= 0.35:
                show iria guarded
                pause 0.8
                i "Mira was missing. The breach was open. He stood in the way."
                $ adjust_relationship_axes("iria", trust=0.02, warmth=-0.03)
            else:
                show iria cold
                pause 0.8
                i "He is not going to say it."
                vale "Ms. Rodriguez. The record."
                i "Mira was missing. The breach was open. He blocked the breach. I went anyway."
                $ adjust_relationship_axes("iria", trust=-0.03, warmth=-0.05, boundary_respect=-0.04)
        "\"Ms. Rodriguez went after Santos because she felt like delay was inappropriate.\"" if not (day1_morning_jack_response_1 in ("doubling down", "shutting down") and day1_morning_jack_response_2 in ("doubling down", "shutting down")):
            $ day1_briefing_describe_choice = "generous"
            j "Ms. Rodriguez went after Santos because delay was inappropriate."
            vale "So you agree with her judgment?"
            if day1_morning_jack_response_1 == "doubt" or day1_morning_jack_response_2 == "doubt":
                menu:
                    "No.":
                        j "No."
                        vale "Then why frame it that way?"
                        j "Because that is why she moved. She was using her best judgement."
                        $ day1_briefing_generous_leaf = "no"
                        $ apply_generous_briefing_axes("no")
                    "Not at the time.":
                        j "Not at the time."
                        vale "Would you make the same call again?"
                        menu:
                            "Yes.":
                                j "Yes."
                                show iria angry
                                i "Of course not. Because your judgment could never be wrong."
                                j "I didn't say it was right. It was the call I would have made given the same information."
                                i "..."
                                vale "The record will reflect that you would repeat the hold."
                                $ day1_briefing_generous_leaf = "same_call_yes"
                                $ apply_generous_briefing_axes("same_call_yes")
                            "No.":
                                j "No."
                                pause 2.0
                                n "No one moved for a moment."
                                vale "Mr. Covier."
                                j "I thought I was protecting the cabin. I may have been wrong about what that cost."
                                n "There was scattered muttering. A look from Vale silenced the room."
                                vale "I want to impress upon you, Mr. Covier, that as a student of this institution, you are being held to a higher standard. Whatever role you may go into following your graduation, you will be expected to have a sound judgment. You understand that this incident will be on your record."
                                pause 2.0
                                vale "Mr. Covier."
                                j "Yes sir."
                                $ day1_briefing_generous_leaf = "same_call_no"
                                $ apply_generous_briefing_axes("same_call_no")
                            "There was no right answer.":
                                j "There was no right answer."
                                show iria angry
                                i "You're so full of shit."
                                vale "Ms. Rodriguez."
                                n "Iria silenced herself, though her expression didn't change."
                                vale "Mr. Covier, I asked you whether you would make the same call again, not if there was a right answer."
                                j "... Yes, I would make the same call again. As would Ms. Rodriguez. I don't see how this would have happened differently."
                                $ day1_briefing_generous_leaf = "no_right_answer"
                                $ apply_generous_briefing_axes("no_right_answer")
                            "I do not know.":
                                j "I do not know."
                                pause 1.0
                                vale "I want to impress upon you, Mr. Covier, that as a student of this institution, you are being held to a higher standard. Whatever role you may go into following your graduation, you will be expected to have a sound judgment."
                                vale "Please answer the question."
                                j "Sir, I stand by my answer. I don't know if, given the same situation, I would make the same call again. There was the pressure of time and need. I acted for the best, and I would act for the best again; that is the most I can say."
                                i "Way to have your cake and eat it too, Jack."
                                vale "Ms. Rodriguez."
                                pause 1.0
                                vale "I will let that answer stand."
                                $ day1_briefing_generous_leaf = "unknown"
                                $ apply_generous_briefing_axes("unknown")
            else:
                j "No."
                vale "Then why frame it that way?"
                j "Because that is why she moved."
                $ day1_briefing_generous_leaf = "standard"
                $ apply_generous_briefing_axes("standard")

        "\"We had two emergencies. I held the cabin. She went for Mira.\"":
            $ day1_briefing_describe_choice = "shared_split"
            $ day1_briefing_shared_split_stop = ""
            j "We had two emergencies. I held the cabin. She went for Mira."
            pause 0.8
            $ _shared_split_tier = get_shared_split_iria_response_tier()
            if _shared_split_tier == "warm" or _shared_split_tier == "moderate":
                show iria focused
                i "Then why did you try to stop me?"
                $ _stop_tier = _shared_split_tier
                call briefing_stop_reason_menu from _call_briefing_stop_reason_menu
            elif _shared_split_tier == "skeptical":
                show iria skeptical
                if rupture_tone == "order":
                    i "No, nice try. You tried to force me to stay."
                elif prologue_action == "check_outside":
                    i "You checked outside first. Do not sell parity now."
                elif rupture_tone == "plead":
                    i "Two emergencies. You still tried to keep me in the cabin."
                elif get_briefing_prelude_tone() == "silent":
                    i "You would not talk to me this morning. Now it is balanced."
                else:
                    i "Oh, two emergencies now. How convenient."
            elif _shared_split_tier == "cold":
                show iria angry
                i "Go fuck yourself, Jack, you self-righteous p-."
                vale "Ms. Rodriguez!"
                pause 1.0
                i "He did NOT act like there were two emergencies. He is revising the record."
            else:
                show iria cold
                if rupture_tone == "order":
                    i "You do not get to call it two emergencies after you stood in front of me."
                else:
                    i "Go to hell, Jack."
            $ apply_shared_split_briefing_axes(_shared_split_tier)

        "\"We differed on our priorities.\"":
            $ day1_briefing_describe_choice = "factual"
            $ _framing_tier = get_briefing_framing_response_tier("factual")
            j "We differed on our priorities."
            if _framing_tier == "skeptical" or _framing_tier == "moderate" or _framing_tier == "warm":
                show iria skeptical
                i "Priorities. What a way to spin it."
                vale "Ms. Rodriguez, you will have your turn."
                i "He's having mine for me. I thought I would help."
            else:
                show iria angry
                i "It wasn't a fucking debate, Jack."
                j "I only meant -"
                i "- yeah, how did you mean it, Jack? Keep spinning, it's what you do."
                vale "Ms. Rodriguez, you will have your turn."
                i "Oh, I'm sorry, I guess I just differed on the priority of getting the record straight."
            $ apply_briefing_framing_axes("factual", _framing_tier)

        "\"Ms. Rodriguez left the cabin to go after Ms. Santos. Her reason was real. Her decision was still wrong.\"" if not (day1_morning_jack_response_1 == "doubt" or day1_morning_jack_response_2 == "doubt"):
            $ day1_briefing_describe_choice = "contained"
            $ day1_briefing_contained_wrong = ""
            $ _framing_tier = get_briefing_framing_response_tier("contained")
            j "Ms. Rodriguez left the cabin to go after Ms. Santos. Her reason was real. Her decision was still wrong."
            i "You -"
            vale "Wrong how, Mr. Covier."
            menu:
                "Leaving meant less support for those still in the cabin.":
                    $ day1_briefing_contained_wrong = "split_hold"
                    j "Leaving meant less support for those still in the cabin."
                "Visibility and terrain made solo pursuit reckless.":
                    $ day1_briefing_contained_wrong = "conditions"
                    j "Visibility and terrain made solo pursuit reckless."
                "We still had injured who needed help.":
                    $ day1_briefing_contained_wrong = "triage"
                    j "We still had injured who needed help."
                "She left alone.":
                    $ day1_briefing_contained_wrong = "left_alone"
                    j "She left alone."
                "I had already been outside. I was not sending anyone else out there." if prologue_action == "check_outside":
                    $ day1_briefing_contained_wrong = "already_outside"
                    j "I had already been outside. I was not sending anyone else out there."

            if day1_briefing_contained_wrong == "conditions":
                i "Excuse me - reckless?!"
            elif day1_briefing_contained_wrong == "triage":
                if _framing_tier in ("moderate", "skeptical"):
                    show iria skeptical
                    i "The injured were not the only emergency."
                else:
                    show iria angry
                    i "Mira was injured too. You just could not see her."
            elif day1_briefing_contained_wrong == "left_alone":
                if _framing_tier in ("warm", "moderate", "skeptical"):
                    i "You could have said that then."
                else:
                    show iria angry
                    i "Too late to hide behind that."
            elif day1_briefing_contained_wrong == "already_outside":
                if _framing_tier == "cold":
                    i "You weren't -- fuck you, Jack, you had no authority."
            $ apply_briefing_framing_axes("contained", _framing_tier)
            $ apply_contained_wrong_axes(day1_briefing_contained_wrong, _framing_tier)

        "\"Visibility. Terrain. Injured students. That is the record.\"":
            $ day1_briefing_describe_choice = "procedural"
            $ day1_briefing_procedural_leaf = ""
            $ _framing_tier = get_briefing_framing_response_tier("procedural")
            j "Visibility. Terrain. Injured students. That is the record."
            j "That is what my decision was based on. Both for why I stayed and why I attempted to stop Ms. Rodriguez."
            if rupture_tone == "order":
                $ day1_briefing_procedural_leaf = "order"
                i "You admit visibility was a factor. Which means your quick peek outside meant fuck-all."
            elif rupture_tone == "plead":
                $ day1_briefing_procedural_leaf = "plead"
                i "You forgot to add \"missing student\" to your list. Or was that not part of the record?"
            elif rupture_tone == "calm":
                i "More like an excuse - you knew that we had to do something about Mira, but you were too paralyzed to act."
                vale "Ms. Rodriguez."
                i "You want the record? Here it is: Jack pled with me to wait - he knew that we should go after Mira, but instead of acting, he wanted more time to think."
                pause 1.0
                vale "Mr. Covier?"
                if (day1_morning_jack_response_1 == "doubt" or day1_morning_jack_response_2 == "doubt") and not (day1_morning_jack_response_1 == "doubling down" or day1_morning_jack_response_2 == "doubling down"):
                    $ day1_briefing_procedural_leaf = "calm_doubt_admission"
                    j "... Ms. Rodriguez is correct in that I wanted to go after Mira as well. Given the circumstances, however, I believed it was best to come up with a plan first."
                    i "That was time Mira didn't have."
                elif day1_morning_jack_response_1 == "doubling down" or day1_morning_jack_response_2 == "doubling down":
                    $ day1_briefing_procedural_leaf = "calm_doubling_down"
                    j "The conditions made forming a plan prudent. I stand by my decision."
                    i "..."
                else:
                    $ day1_briefing_procedural_leaf = "calm_iria_record"
            else:
                i "You moved. Somewhere inside, you know you were wrong."
                vale "Mr. Covier?"
                menu:
                    "Ms. Rodriguez is my peer.":
                        $ day1_briefing_procedural_leaf = "move_peer"
                        j "Ms. Rodriguez is my peer."
                        j "While we differed in judgements, I chose to respect her decision."
                    "I didn't want to argue.":
                        $ day1_briefing_procedural_leaf = "move_no_argument"
                        j "I didn't want to argue."
                        j "I asked her to stay, and she left. There isn't more to say."
                    "I wasn't sure she was wrong." if (day1_morning_jack_response_1 == "doubt" or day1_morning_jack_response_2 == "doubt") and not (day1_morning_jack_response_1 == "doubling down" or day1_morning_jack_response_2 == "doubling down"):
                        $ day1_briefing_procedural_leaf = "move_not_sure_wrong"
                        j "I wasn't sure she was wrong."
                        j "We both were trying to do the right thing."
                    "I'm not responsible for her bad decisions." if day1_morning_jack_response_1 == "doubling down" and day1_morning_jack_response_2 == "doubling down":
                        $ day1_briefing_procedural_leaf = "move_not_responsible_bad"
                        j "I'm not responsible for her bad decisions."
                        i "My... GO FUCK YOURSELF, JACK."
                        vale "Ms. Rodriguez! You will control yourself."
                    "I'm not responsible for her decisions." if not (day1_morning_jack_response_1 == "doubling down" and day1_morning_jack_response_2 == "doubling down"):
                        $ day1_briefing_procedural_leaf = "move_not_responsible"
                        j "I'm not responsible for her decisions."
                        i "Fuck off."

            $ apply_briefing_framing_axes("procedural", _framing_tier)
            $ apply_procedural_briefing_axes(day1_briefing_procedural_leaf, _framing_tier)

    if day1_briefing_describe_choice == "defer":
        if _iria_state.trust >= 0.35:
            vale "Continue."
            i "Every minute we sat there was a minute she was alone in a storm."
    else:
        vale "Ms. Rodriguez. Why did you leave."
        i "Mira was missing. The breach was open. Every minute we sat there was a minute she was alone in a storm."

    vale "You left alone."

    i "Yes."

    vale "Why."

    if rupture_tone == "move":
        i "Because nobody else was coming."
    else:
        i "Because he was standing in the way."

    vale "Mr. Covier. Confirm your movement outside the cabin after impact."

    if prologue_action == "check_outside":
        j "Perimeter check. I brought two students back in."
    else:
        j "I went outside to reach the pilot. The cockpit door was jammed."

    if day1_briefing_describe_choice in ("defer", "factual", "shared_split", "procedural", "contained"):
        n "Iria let it stand. It was already on the record."
    elif rupture_tone == "move":
        i "He went outside. He used his judgment. Then he stood in front of the breach — until he didn't."
        vale "Rodriguez."
        i "That is what happened."
    else:
        i "He went outside. He used his judgment. Then he stood in front of the breach and told me I could not use mine."
        vale "Rodriguez."
        i "That is what happened."

    n "A few students in the back shifted."

    if rupture_tone == "move":
        vale "Mr. Covier. You stood in the breach. Then you stepped aside."
        j "That is correct."
    elif day1_briefing_describe_choice in ("shared_split", "procedural", "contained", "defer"):
        vale "Mr. Covier. You stood in the breach. You did not physically prevent her."
        j "That is correct."
        if day1_briefing_describe_choice != "defer":
            i "Same thing."
    else:
        vale "Mr. Covier. Did you physically prevent her from leaving?"

        j "No. I stood in front of the breach."

        i "Same thing."

        j "I did not touch you."

        i "You didn't have to."

    vale "Did you believe she would stay?"

    j "No."

    $ _why_stand_answered = False
    if day1_briefing_describe_choice == "shared_split" and day1_briefing_shared_split_stop != "":
        $ _why_stand_answered = True
    elif day1_briefing_describe_choice == "procedural" and day1_briefing_procedural_leaf != "":
        $ _why_stand_answered = True

    if not _why_stand_answered:
        vale "Then why stand there?"
        n "His hands were flat on the table."
        $ _stop_tier = get_shared_split_iria_response_tier()
        call briefing_stop_reason_menu from _call_briefing_stop_reason_menu_1

    show iria focused

    vale "When Ms. Rodriguez left the cabin, what did you do?"

    j "I stayed with the injured. Closed the breach as much as we could. Continued triage."

    if rupture_tone == "plead":
        pause 1.5

    i "He did."

    vale "Enough."

    n "Vale closed the file in front of him."

    vale "Neither of you is being charged in this room with misconduct. That does not make either account complete."
    vale "You will both submit written statements by evening bell. Separate. No collaboration."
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
    n "Then he followed."

    return


label briefing_stop_reason_menu:
    menu:
        "Because I thought it was the right thing to do.":
            $ day1_briefing_shared_split_stop = "judgment"
            j "Because I thought it was the right thing to do."
            if _stop_tier == "warm":
                show iria focused
                i "Obviously."
                pause 0.5
            elif _stop_tier == "moderate":
                show iria focused
                i "Yeah, and I did what I thought was right."
                pause 0.5
            elif _stop_tier == "skeptical":
                show iria skeptical
                i "Yeah, and I did what I thought was right."
                pause 0.5
            $ apply_shared_split_stop_axes("judgment", _stop_tier)
        "I didn't want another emergency.":
            $ day1_briefing_shared_split_stop = "cabin_hold"
            j "I didn't want another emergency."
            if _stop_tier == "warm":
                show iria focused
                pause 0.5
                i "..."
                pause 0.4
                i "Idiot."
            elif _stop_tier in ("moderate", "skeptical"):
                show iria skeptical
                i "Right, so you're the final arbiter of risk."
            pause 0.5
            $ apply_shared_split_stop_axes("cabin_hold", _stop_tier)
        "I didn't want you going out alone.":
            $ day1_briefing_shared_split_stop = "alone"
            j "I didn't want you going out alone."
            if rupture_tone == "order":
                if _stop_tier == "warm":
                    show iria focused
                    pause 0.8
                    i "You said no."
                    pause 0.5
                    i "Not wait for backup. Not don't go alone. You said no."
                elif _stop_tier in ("moderate", "skeptical"):
                    show iria skeptical
                    i "That is not what you said at the breach."
                    pause 0.5
                    i "You were not worried I was alone. You were stopping me."
                    vale "Mr. Covier. Clarify."
                    pause 0.8
                    j "I was trying to prevent another casualty."
                    pause 0.5
                    i "By giving an order."
                elif _stop_tier == "cold":
                    show iria cold
                    i "You were not worried I was alone. You wanted me to obey."
                else:
                    show iria angry
                    i "Do not dress up an order as concern."
                    vale "Ms. Rodriguez."
                    pause 0.5
                    i "He said no. He meant no."
            elif _stop_tier == "warm":
                show iria focused
                pause 0.8
                i "You could have said that then."
            elif _stop_tier in ("moderate", "skeptical"):
                show iria skeptical
                i "Too late for that to help Mira."
            pause 0.5
            $ apply_shared_split_stop_axes("alone", _stop_tier)
        "Because I didn't know what else to do.":
            $ day1_briefing_shared_split_stop = "no_answer"
            j "Because I didn't know what else to do."
            vale "That is not an answer."
            pause 1.5
            j "It is the only one I have."
            pause 1.0
            vale "... Noted. I am disappointed, Mr. Covier."
            n "Iria did not look at him."
            pause 0.5
            $ apply_shared_split_stop_axes("no_answer", _stop_tier)

    return