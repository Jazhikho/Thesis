# Day 4 Crisis — Late emergency that cashes out relationship state.
# Maps to storyboard S10. The same crisis plays differently depending
# on accumulated state. This is the system's showcase: trust and
# interpretation affect cooperation under stress.

label day4_crisis:

    # Determine relationship trajectory before the crisis.
    python:
        _crisis_state = get_relationship_state("iria")
        resolve_outcome_state("iria")
        recompute_relational_condition("iria")
        _crisis_outcome = _crisis_state.outcome_state
        _crisis_trust = _crisis_state.trust
        _crisis_warmth = _crisis_state.warmth
        _crisis_shared = _crisis_state.shared_reality

    scene bg_covered_walkway_rain
    with dissolve

    play ambience "audio/rain_far.ogg" fadein 2.0

    n "Evening. The rain came back harder than forecast."

    show jack guarded at left
    with dissolve

    n "Jack was crossing the covered walkway toward the equipment bay when his radio crackled."

    play sound "audio/radio_crackle.ogg"
    radio "All available logistics personnel to transit staging. Storm cell has shifted. Recovery team near marker six is requesting emergency extraction. Repeat — recovery team requesting extraction."

    n "He started running before the message finished."

    scene bg_briefing_room
    with dissolve

    n "The staging room was half-lit and already moving. Three students were pulling emergency kits from the wall rack. A faculty officer was on the comm. And Iria was already there, standing at the route map with a marker in her hand."

    show jack guarded at left
    show iria focused at right
    with dissolve

    n "She looked at him. He looked at her."

    pause 1.5

    # STATE-GATED CRISIS VARIANTS

    if _crisis_trust >= 0.45 and _crisis_shared >= 0.4:
        # RENEWED TRUST trajectory — they coordinate instinctively.
        jump day4_crisis_coordinated
    elif _crisis_trust >= 0.3:
        # CAUTIOUS TRUST trajectory — they coordinate with deliberation.
        jump day4_crisis_cautious
    elif _crisis_trust >= 0.15 and _crisis_warmth >= 0.2:
        # FUNCTIONAL COOPERATION trajectory — efficient but impersonal.
        jump day4_crisis_functional
    else:
        # DISTANCE trajectory — they cannot coordinate.
        jump day4_crisis_distant


label day4_crisis_coordinated:

    show iria focused
    show jack resolve

    play music "audio/crisis_underscore.ogg" fadein 1.5

    i "Marker six. Recovery team is three people. Storm window is closing."

    j "What do we have?"

    i "One skimmer rated for the weather. Room for five. The corridor is the same one we crashed in."

    j "Pilot?"

    i "Grounded. Faculty only."

    j "Then we need a route plan good enough that whoever goes can navigate without instruments if the relay drops."

    i "I already started."

    n "She had. The map had three marked corridors, two fallback points, and a timing estimate that was aggressive but not reckless."

    j "Your corridor two timing is tight."

    i "I know. I built it tight because the alternative is not getting there."

    j "Then I will build the fallback so it does not depend on corridor two holding."

    i "Good."

    n "They worked side by side at the map. She called out coordinates. He marked the contingencies. When she hesitated at the storm-boundary estimate, he said 'split the difference and add thirty seconds,' and she did."

    n "A faculty officer came over, looked at the route plan, and approved it in under a minute."

    n "Outside, the skimmer powered up."

    i "Jack."

    j "Yes?"

    show iria focused
    i "The fallback is good."

    show jack softened
    j "The primary is better."

    n "The skimmer launched into rain. They stood at the staging table and watched the tracker until the signal stabilized."

    $ interpret_action("iria", "crisis_coordinated", action_tags=["care_maintenance"], context_tags=["high_effort", "costly"])

    jump day4_crisis_aftermath


label day4_crisis_cautious:

    show iria focused
    show jack listening

    play music "audio/crisis_underscore.ogg" fadein 1.5

    i "Marker six. Recovery team needs extraction."

    j "I saw the route map."

    i "Then you see the problem."

    j "The corridor."

    i "Same one."

    j "What is the plan?"

    i "I have a primary corridor. I need someone to check the timing against the storm window."

    n "She slid the map toward him."

    j "Your timing on the second leg is aggressive."

    i "I know."

    j "Can I adjust it?"

    i "If you tell me why."

    j "Because the updraft at the ridge creates a visibility gap the forecast does not account for. Thirty seconds of buffer saves the crew from flying blind through the section that killed our transport."

    n "She looked at the map. Then at him."

    i "Adjust it."

    n "He did. She watched him do it. When he finished, she checked the numbers herself, then nodded."

    n "It was not seamless. There were pauses where one of them checked with the other before acting — small deliberate gaps that would not have been there before."

    n "The faculty officer approved the plan. The skimmer launched."

    i "If the buffer was wrong, you owe me thirty seconds."

    j "If it was right?"

    i "Then you owe me nothing and I will find that very annoying."

    $ interpret_action("iria", "crisis_cautious", action_tags=["care_maintenance"], context_tags=["high_effort"])

    jump day4_crisis_aftermath


label day4_crisis_functional:

    show iria focused
    show jack guarded

    play music "audio/crisis_underscore.ogg" fadein 2.5 volume 0.6

    i "Marker six. Extraction request."

    j "I heard."

    i "I have corridor timing. I need a contingency build."

    j "Understood."

    n "She pointed to the map. He took the opposite end of the table. They worked in parallel — not together exactly, but adjacent. She built the route. He built the fallback. They did not consult each other during the process."

    n "When they were done, he slid his sheet across without comment. She read it, made one correction to a coordinate, and slid it back. He accepted the correction without asking why. It was correct. That was enough."

    n "The faculty officer looked at both sheets, aligned them, and approved the combined plan."

    n "The skimmer launched."

    n "They stood on opposite sides of the staging table and watched the tracker. Neither spoke."

    n "The signal stabilized. The team was en route."

    n "Iria picked up her marker and walked back toward the equipment bay. Jack watched her go and then turned to the comm log."

    $ interpret_action("iria", "crisis_functional", action_tags=["repair_time_space"], context_tags=["low_stakes"])

    jump day4_crisis_aftermath


label day4_crisis_distant:

    show iria defensive
    show jack shut_down

    i "Marker six."

    j "I know."

    n "She had the map. He had the contingency templates. They were in the same room by assignment, not by agreement."

    i "I will build the route."

    j "Fine."

    i "You build the backup."

    j "I said fine."

    n "They worked on opposite sides of the room. She did not offer the map. He did not ask for it. When the faculty officer came to collect the plans, she handed hers over. He handed his separately."

    n "The officer looked at both. Frowned."

    faculty_officer "These do not connect."

    j "They were built independently."

    faculty_officer "I can see that. Fix it."

    n "Neither moved first."

    i "Give me the backup."

    n "He slid it across the table. She took it without touching his hand, adjusted two coordinates, and handed the combined sheet to the officer."

    n "It was not collaboration. It was parallel work merged under institutional pressure. The plan was adequate. It was not good."

    n "The skimmer launched. They did not watch the tracker together. Jack watched from the staging table. Iria watched from the doorway."

    n "The signal stabilized. The team would reach the recovery crew."

    n "She left without saying anything. He stayed and logged the equipment."

    $ interpret_action("iria", "crisis_distant", action_tags=["rupture_neglect"], context_tags=["low_stakes"])

    jump day4_crisis_aftermath


label day4_crisis_aftermath:

    scene bg_covered_walkway_rain
    with dissolve

    stop music fadeout 2.0

    show jack tired at left
    with dissolve

    n "Later. The staging room had emptied. The rain had not stopped. The comm reported the recovery team was safe."

    n "Jack stood on the covered walkway and let the sound of the rain be the only thing that needed answering."

    return
