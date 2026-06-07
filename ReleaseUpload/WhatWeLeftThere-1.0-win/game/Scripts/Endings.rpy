# Endings — Four stable outcome variants.
# Maps to storyboard S12. The final conversation or non-conversation.
# Each ending is a self-contained scene that defines what the
# relationship has become.

label endings:

    # Derive final outcome state.
    python:
        resolve_outcome_state("iria")
        recompute_relational_condition("iria")
        _final_state = get_relationship_state("iria")
        _final_outcome = _final_state.outcome_state

    if _final_outcome == OutcomeState.RENEWED_TRUST:
        jump ending_renewed_trust
    elif _final_outcome == OutcomeState.CAUTIOUS_TRUST:
        jump ending_cautious_trust
    elif _final_outcome == OutcomeState.FUNCTIONAL_COOPERATION:
        jump ending_functional_cooperation
    else:
        jump ending_distance


# -------------------------------------------------------
# ENDING: RENEWED TRUST
# -------------------------------------------------------

label ending_renewed_trust:

    scene bg_ending_walkway
    with dissolve

    stop ambience fadeout 2.0
    play music "audio/ending_renewed_trust_music.ogg" fadein 2.0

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

    n "Neither of them said anything for a while. The walkway was empty. The Academy hummed in the distance — generators, water pipes, the faint clatter of someone in the kitchens."

    n "Iria turned the thermos in her hands."

    i "The worksheet. The sentence we wrote."

    j "Yeah."

    i "I keep coming back to it."

    j "Which part?"

    i "The part where writing down how we screwed up was the first time we actually... agreed on anything. Since the crash."

    j "...Yeah."

    i "That's kind of fucked up."

    j "Yeah. It is."

    n "He almost laughed. She almost did too. They didn't."

    n "He almost smiled. She saw it."

    i "Jack."

    j "Yes?"

    i "I'm not going to pretend the crash didn't happen. I'm not pretending I wasn't angry. I'm not pretending it's the same as before."

    j "I know."

    i "But I think..."

    n "She stopped. Started over."

    i "I think we're in the same storm again. And this time you're not standing in the door."

    j "No."

    i "And I'm not running through it."

    n "She held out the thermos. He took it."

    pause 1.5

    n "Their hands touched and neither of them pulled away."

    pause 2.0

    n "It was not the same as before the crash. It was not going to be."

    n "But it held."

    scene black
    with dissolve

    n "Mira Santos was not found during the operational window."
    n "The search continued."
    n "Jack and Iria continued with it."
    n "Together."

    return


# -------------------------------------------------------
# ENDING: CAUTIOUS TRUST
# -------------------------------------------------------

label ending_cautious_trust:

    scene bg_ending_walkway
    with dissolve

    stop ambience fadeout 2.0
    play music "audio/ending_cautious_trust_music.ogg" fadein 2.0

    show jack guarded at left
    with dissolve

    n "Jack was on the walkway logging equipment returns when Iria came out of the supply building with a box of relay parts."

    show iria controlled_distance at right
    with dissolve

    n "She set the box on the wall beside him. Not next to him. Near him."

    i "These need to go to staging."

    j "I can take them."

    i "I know. That is why I brought them here."

    n "A beat."

    j "Iria."

    i "Yes?"

    j "I don't know where we are."

    i "Nope."

    j "I mean—"

    n "He stopped."

    j "Yeah. I just... don't know."

    n "She leaned against the wall and looked out across the courtyard. Students moved through the morning in twos and threes. None of them were Mira."

    i "We're here. Standing next to a box of relay parts. Not fighting. Not done."

    j "That's not much."

    i "It's more than yesterday."

    j "I will take the box."

    i "Thank you."

    n "Their hands touched on the box lid. Neither pulled away fast. Neither lingered."

    pause 1.5

    j "Tomorrow?"

    i "Tomorrow we will see."

    n "She walked back toward the supply building. Halfway there, she looked back. He was still there."

    scene black
    with dissolve

    n "Mira Santos was not found during the operational window."
    n "The search continued."
    n "Jack and Iria continued. Carefully."

    return


# -------------------------------------------------------
# ENDING: FUNCTIONAL COOPERATION
# -------------------------------------------------------

label ending_functional_cooperation:

    scene bg_ending_quiet_room
    with dissolve

    play music "audio/ending_functional_music.ogg" fadein 2.0

    n "The next morning, logistics ran on schedule for the first time since the crash."

    show jack guarded at left
    with dissolve

    n "Jack filed the final equipment manifest at the records desk. The woman behind the counter stamped it without comment. He walked out into the corridor."

    show iria controlled_distance at right
    with dissolve

    n "Iria was coming the other direction with a stack of printed search grids. She saw him. He saw her."

    n "They slowed but did not stop."

    j "Morning."

    i "Morning."

    j "Search grids?"

    i "New sector assignments from recovery. Expanded the search radius by two kilometers."

    j "Good."

    i "Yes."

    n "That was the whole conversation."

    n "He kept walking. She kept walking."

    n "At the end of the corridor, he looked back."

    n "She had not stopped. She was already turning the corner."

    scene black
    with dissolve

    n "Mira Santos was not found during the operational window."
    n "The search continued."
    n "Jack and Iria continued. They worked well. They were professional. They did not speak about the crash again."
    n "It was not what either of them had wanted. It was what they had built."

    return


# -------------------------------------------------------
# ENDING: DISTANCE
# -------------------------------------------------------

label ending_distance:

    scene bg_ending_transit_platform
    with dissolve

    play music "audio/ending_distance_music.ogg" fadein 3.0

    n "The next morning, Jack was reassigned to a different logistics section."

    show jack shut_down at left
    with dissolve

    n "He found out from the printed roster, not from Vale, and not from Iria. His name had been moved to the column on the right side of the page. Hers stayed on the left."

    n "He did not ask why. He did not think he needed to."

    n "At midday, he crossed the transit platform on the way to the equipment bay. The platform was mostly empty — a few students waiting for the intra-campus shuttle, a maintenance cart parked at the wrong angle, the hum of something electrical that nobody had fixed."

    show iria controlled_distance at right
    with dissolve

    n "Iria was on the far side, leaning against a support post with a thermos and a field jacket she had not put on yet."

    n "They saw each other."

    n "The platform was not wide. Maybe twenty meters."

    n "Neither of them moved."

    n "Neither of them moved."

    n "He stayed where he was."

    play sound "audio/shuttle_arrive.ogg"
    n "A shuttle arrived. She got on. He did not."

    n "The platform emptied."

    hide iria
    with dissolve

    n "He stood there a moment longer, holding nothing, looking at the place where she had been."

    scene black
    with dissolve

    n "Mira Santos was not found during the operational window."
    n "The search continued."
    n "Jack continued."
    n "Iria continued."
    n "They did not continue together."
    n "That was not what either of them had wanted. It was what they had built."

    scene black
    with dissolve

    return
