# Endings — single scene, four outcome variants.
# Outcome state gates the scene content. Institutional standing gates
# the record text at opening and epilogue.
#
# The final situation is carried by dialogue. Narration is limited to
# setting details and physical action — no editorializing.
#
# Cap rule: renewed_trust requires Jack to have put Iria's reasoning
# on record in the hearing (day4_iria_judgment = split, or a coherent
# endorse). Without that, the cap is cautious_trust regardless of axes.

label endings:

    python:
        resolve_outcome_state("iria")
        recompute_relational_condition("iria")
        _final_state = get_relationship_state("iria")
        _final_outcome = _final_state.outcome_state

        # Derive Jack's institutional standing from hearing
        _day1_uncertain = (day1_briefing_describe_choice == "generous" and day1_briefing_generous_leaf in ("same_call_no", "unknown")) or day1_briefing_procedural_leaf == "move_not_sure_wrong"
        if day4_hearing_cp3 == "full_revision" and day2_interstitial_choice == "truth" and truth_conclusion == "iria_was_right":
            jack_institutional_standing = "amended_with_grounds"
        elif day4_hearing_cp3 == "full_revision":
            jack_institutional_standing = "amended_unclear"
        elif day4_hearing_cp1 == "uncertain":
            if _day1_uncertain:
                # Doubt was already on the Day 1 record — the accounts are consistent.
                jack_institutional_standing = "noted"
            elif day4_amendment == "yes":
                # He formally amended when the panel asked. Processed, not flagged.
                jack_institutional_standing = "amended_unclear"
            else:
                jack_institutional_standing = "inconsistency_flagged"
        elif day4_hearing_cp1 in ("clear_defense", "reasoned_defense"):
            jack_institutional_standing = "cleared"
        else:
            jack_institutional_standing = "noted"

        # Derive Iria's standing from Jack's lead assessment (reprimand severity)
        if day4_iria_judgment == "violation":
            iria_institutional_standing = "violation_severe"
        elif day4_iria_judgment == "split":
            iria_institutional_standing = "violation_mitigated"
        elif day4_iria_judgment == "endorse" and day4_endorse_coherent:
            iria_institutional_standing = "violation_endorsed"
        else:
            iria_institutional_standing = "violation_on_file"

        # Cap: can't reach renewed_trust if Jack never put her reasoning
        # on record — or put endangerment on it
        if iria_institutional_standing in ("violation_on_file", "violation_severe"):
            if _final_outcome == OutcomeState.RENEWED_TRUST:
                _final_outcome = OutcomeState.CAUTIOUS_TRUST

    # --- Scene and music setup ---

    stop ambience fadeout 2.0
    stop music fadeout 1.5

    if _final_outcome == OutcomeState.RENEWED_TRUST:
        scene bg_ending_walkway
        with dissolve
        play music "audio/ending_renewed_trust_music.ogg" fadein 2.0
    elif _final_outcome == OutcomeState.CAUTIOUS_TRUST:
        scene bg_ending_walkway
        with dissolve
        play music "audio/ending_cautious_trust_music.ogg" fadein 2.0
    elif _final_outcome == OutcomeState.FUNCTIONAL_COOPERATION:
        scene bg_ending_quiet_room
        with dissolve
        play music "audio/ending_functional_music.ogg" fadein 2.0
    else:
        scene bg_ending_transit_platform
        with dissolve
        play music "audio/ending_distance_music.ogg" fadein 3.0

    # --- Scene content ---

    if _final_outcome == OutcomeState.RENEWED_TRUST:

        n "The determination came through at 0600."
        n "The next morning was the first clear one since the crash."

        show jack softened at left
        with dissolve

        n "Jack found Iria on the covered walkway where the rain usually pooled in the low spots. The puddles were drying."

        show iria tired at right
        with dissolve

        n "She was sitting on the low wall with a thermos she had not opened and a field jacket draped over one knee."

        j "You are up early."
        i "I did not sleep well."
        j "That makes two of us."

        n "He sat beside her."
        n "For a while, the only sound was the Academy in the distance — generators, water pipes, someone in the kitchens."
        n "Iria turned the thermos in her hands."

        i "The determination posted."
        j "I read it."

        if day4_iria_judgment == "endorse":
            i "You put it on record that I made the right call. They reprimanded me anyway."
            pause 0.5
            n "Jack made a small shrug."
            j "Protocol."
            i "Protocol."
            pause 0.5
            i "Four days ago I would have told you that word was everything wrong with you."
            j "And now?"
            i "... I guess you're human after all."
        else:
            i "What you said in there. That my read was right and my decision was wrong."
            j "I meant it."
            i "I know."
            pause 0.5
            i "That's kind of fucked up."
            j "Yeah. It is."

        pause 0.5

        i "I'm not pretending the crash didn't happen. I'm not pretending I wasn't angry. It's not the same as before."
        j "I know."

        n "She held out the thermos. He took it."
        pause 1.0

        i "The relay's active until sixteen hundred. I'll be at the east window for the last cycle."
        j "I'll be there."

    elif _final_outcome == OutcomeState.CAUTIOUS_TRUST:

        n "The determination arrived that morning."

        show jack guarded at left
        with dissolve

        n "Jack was on the walkway logging equipment returns when Iria came out of the supply building with a box of relay parts."

        show iria controlled_distance at right
        with dissolve

        n "She set the box on the wall beside him."

        i "These need to go to staging."
        j "I can take them."
        i "I know. That is why I brought them here."

        n "A beat."

        i "The determination posted."
        j "I saw it."
        i "Then the review is finished."
        j "And the rest?"

        pause 0.5

        i "The rest is a box of relay parts and tomorrow."

        pause 0.5

        j "Iria."
        i "Yes?"
        j "I don't know where we are."
        i "No."
        j "I mean—"
        n "He stopped."
        j "Yeah. I just... don't know."

        n "She leaned against the wall and looked out across the courtyard."

        i "We're here. Don't you Tảu have a phrase for this?"
        j "Sē."
        i "...\'This is what it is\'. Right?"
        j "Yeah."

        pause 0.5

        j "I will take the box."
        i "Thank you."

        n "She walked back toward the supply building. Halfway there, she looked back."
        n "He was still there."
        n "Jack followed after a moment."

    elif _final_outcome == OutcomeState.FUNCTIONAL_COOPERATION:

        n "The next morning, logistics ran on schedule."

        show jack guarded at left
        with dissolve

        n "Jack filed the final equipment manifest at the records desk and walked out into the corridor."

        show iria controlled_distance at right
        with dissolve

        n "Iria was coming the other direction with a stack of printed search grids."
        n "They slowed."

        j "Morning."
        i "Morning."
        j "Search grids?"

        if day2_interstitial_choice == "truth":
            i "I'm going out to do another search. Two kilometers past the flood channel, where the trail ended."
        else:
            i "I'm going out to do another search. Two kilometers along the river relay line."

        j "Good."
        i "Yes."

        pause 0.5

        i "The determination posted."
        j "I know."
        i "Then we're done with the review. And I'm done talking about the crash."
        j "Understood."

        pause 0.5

        j "So what sector do you want to cover?"
        n "Her face lost none of its hardness."

        i "I'd appreciate it if you could take two."
        j "Thank you."

        n "She adjusted the stack."

        i "Take care, Jack."

        n "She kept walking."
        n "At the end of the corridor, he looked back."
        n "She had not stopped."

    else:  # DISTANCE

        n "The next morning, the printed duty roster had Jack's name in the logistics section."
        n "At midday, he crossed the transit platform on the way to the equipment bay. A few students waited for the intra-campus shuttle. A maintenance cart sat at the wrong angle."

        show jack shut_down at left
        with dissolve

        show iria controlled_distance at right
        with dissolve

        n "Iria was on the far side of the platform, a field jacket over one arm."
        n "She saw him. She crossed half the platform and stopped."

        if jack_institutional_standing == "inconsistency_flagged":

            i "I read the determination. Inconsistent accounts."
            pause 0.5
            i "I don't know who was in that room yesterday."
            j "Iria—"
            i "No. I'm closing this. This is done."
            i "The review is done. You and I are two people at the same academy. That's the whole list."
            pause 0.5
            i "Goodbye, Jack."

        elif iria_institutional_standing == "violation_severe":

            i "You held your line. Start to finish."
            j "Yes."
            i "The suspension held. I lose the field term."
            j "I know."
            pause 0.5
            i "I'd still do the same thing. I wanted to say that once, outside a hearing room."
            j "I wouldn't have doubted it."
            pause 0.5
            i "Take care of yourself, Jack."

        else:

            i "You were consistent. I'll give you that."
            j "But."
            i "But I keep running it, and it comes out the same."
            j "Yes."
            i "Then we're not fixing anything. We just disagree. All the way down."
            j "Yeah."
            pause 0.5
            i "It's finished, Jack. I'm not angry anymore. I'm not spending my energy on you."

        n "The shuttle arrived. She got on. He did not."
        n "The platform emptied."

        hide iria
        with dissolve

        n "He stood there a moment longer, looking at the place where she had been."

    # --- Epilogue ---

    scene black
    with dissolve

    n "The panel's determination:"

    if jack_institutional_standing == "amended_with_grounds":
        n "Covier: amended account, new information cited. Revision noted. No further action."
    elif jack_institutional_standing == "inconsistency_flagged":
        n "Covier: inconsistency between accounts, noted on record."
    elif jack_institutional_standing == "cleared":
        n "Protocol correctly applied. Covier: no action."
    else:
        n "Covier: account noted."

    if iria_institutional_standing == "violation_severe":
        n "Rodriguez: formal reprimand. Endangerment notation. Field practicum privileges suspended for the term."
    elif iria_institutional_standing == "violation_mitigated":
        n "Rodriguez: formal reprimand. Departure notation, mitigating assessment on record."
    elif iria_institutional_standing == "violation_endorsed":
        n "Rodriguez: formal reprimand, entered as required by protocol. Lead assessment in her favor. No restriction."
    else:
        n "Rodriguez: formal reprimand. Departure notation."

    n "Mira Santos was not found during the operational window."
    n "The search continued."

    return
