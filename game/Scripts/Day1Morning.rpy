# Day 1 Morning — Jack + Asuka. The first interpretation scene.
# Jack frames how he reads Iria's decision and how he thinks she reads him.
# Committee revision: Asuka has her own stake in Mira's disappearance,
# gets one read on Iria wrong, and speaks in concrete personal terms
# rather than thematic aphorisms.

#Jack is still processing the crash and the events of the night, Asuka will prod, trying to get him to talk, recognizing he needs to open up. Jack can respond with doubt, defensiveness, doubling down, or shutting down. Asuka gives her own thoughts, which is in line with Iria's decision, which again produces doubt, defensiveness, doubling down, or shutting down.

label day1_morning:

    scene bg_infirmary_corridor
    with dissolve

    n "Early morning. The infirmary overflow corridor smelled like antiseptic, wet fabric, and something electrical that had burned hours ago and nobody had found yet."
    n "Students from the crash were on cots. Some sleeping. Some still in shock."

    show jack tired at left
    with dissolve

    n "Jack had not slept."
    n "He was sitting against the wall with a paper cup of coffee that had gone lukewarm sometime around four. A data pad on one knee. A form on display he had read through enough times that the words had stopped meaning anything."
    n "He kept fiddling with the cup. Not to drink. Just to have something in his hands that was not the memory of the hatch."

    show asuka concerned at right
    with dissolve

    asuka "Aniki."

    n "Asuka Creed. Appeared out of nowhere, her jacket over one shoulder, hair pulled back badly, and the expression she got when anger was doing the work worry usually did."
    n "She dropped into the chair beside him hard enough to rattle the clipboard off his knee, caught it before it hit the floor, and shoved it back at him."

    asuka "Ya look terrible."

    j "Morning."

    asuka "Don't 'morning' me. Ya slept?"

    j "No."

    asuka "Eaten?"

    j "..."

    asuka "Jack."

    j "I had coffee."

    show asuka annoyed

    asuka "That's not food! That's— ya do this, ya know that? Ya just sit somewhere and shrink until somebody comes and drags ya out. It's annoying."

    j "Noted."

    n "Asuka wasn't family, but she might as well have been. She and Jack had had spent every summer together here on Paradise since they were kids, and she had never been anything but his sister."

    asuka "Don't 'noted' me either."

    n "She grabbed the coffee cup out of his hand, sniffed it, and put it back with visible contempt."

    asuka "They find Mira?"

    pause 3.0

    j "No."

    n "Asuka went quiet."

    show asuka sad

    asuka "She was in my practicum group. Last term."

    j "I know."

    asuka "No ya don't. She was— she was loud, right, and she'd talk when she shoulda been listening, and her field notes were better than mine, which pissed me off, and she—"

    n "She stopped. Swallowed something. Kept going."

    show asuka neutral

    asuka "Whatever. They're still looking, ne?"

    j "Yes."

    asuka "Good."

    show asuka annoyed

    n "She rubbed her face with one hand. When she dropped it, she was angry again, which was easier."

    if rupture_tone == "order":
        show asuka neutral
        asuka "It looks like she punched ya. Did she punch ya?"
        j "..."
        show asuka annoyed
        asuka "I'm gonna find that b—"
        j "Asuka. Please drop it?"
        n "After a beat, Asuka rolled her eyes and moved on."

    asuka "And Iria?"

    j "Recovery found her near marker eight. Cuts. Nothing serious."

    asuka "She find anything?"

    j "No."

    show asuka sad

    n "They sat in silence for a moment."

    menu:
        "Maybe she was right to go out.":
            $ day1_morning_jack_response_1 = "doubt"
            show jack sad
            j "Maybe she was right to go out."
            asuka "Course she was. We don't leave people behind, ne?"
            j "... I tried to stop her."
            asuka "..."
            j "... The whole situation is... just..."
            n "Uncomfortably, Asuka shifted in her seat, looking away."
            n "Jack looked down at his hands, then briefly shook his head, trying to clear his thoughts."
            show jack neutral
        "There were people in the cabin who needed me.":
            $ day1_morning_jack_response_1 = "defensiveness"
            show jack angry
            j "Look, there were people in the cabin who needed me."
            show asuka neutral
            asuka "... I didn't say anything, aniki"
            j "You don't have to, I know that look."
            asuka "Yeah, so what? Still thinking she might be right..."
            j "I was doing the right thing!"
            asuka "Not saying you didn't..."
            j "Good."
            n "They sat in uncomfortably silence for a moment."
            show jack neutral
        "I made the right call.":
            $ day1_morning_jack_response_1 = "doubling down"
            show jack neutral
            j "Going out into the storm was stupid. Iria should have known better."
            asuka "I mean... Mira was still out there, aniki."
            j "I know, but I made a judgement call. The right one."
            asuka "If you say so, aniki..."
            n "Jack shrugged. There wasn't much more to say, no uncertainty in his mind."
        "Say nothing":
            $ day1_morning_jack_response_1 = "shutting down"
            show jack sad
            j "..."
            asuka "Aniki, talk to me."
            j "Nothing to say."
            asuka "But—"
            j "I'm not going to talk about this."
            show asuka annoyed
            asuka "Aniki, stop shutting me out."
            n "He didn't answer."

    asuka "Here me out, Aniki. Not sayin' ya did wrong. But... I prolly woulda gone out there too, so I get it."

    j "... and I would have stopped you."

    show asuka neutral

    if rupture_tone == "order":
        asuka "Ya think so? I woulda punched you too."
    else:
        asuka "Ya think so? I woulda punched you."

    show jack angry
    j "Aren't you supposed to take my side?"
    asuka "I AM on your side, Aniki. I'm just sayin', I get it. Maybe she a little right, ne?"

    menu:
        "...Maybe.":
            $ day1_morning_jack_response_2 = "doubt"
            show jack sad
            j "... Maybe."
            if day1_morning_jack_response_1 == "doubt":
                j "... Fucking hell."
        "I wasn't wrong, okay?":
            $ day1_morning_jack_response_2 = "defensiveness"
            if day1_morning_jack_response_1 == "defensiveness":
                j "Why are you taking her side in this anyway? I was right!"
            else:
                j "I wasn't wrong, okay?"
            j " This is getting nowhere, and it's starting to piss me off."
        "No. It was a tough decision, but I made the right call.":
            $ day1_morning_jack_response_2 = "doubling down"
            show jack neutral
            j "No. It was a tough decision, but I made the right call."
        "Say nothing":
            $ day1_morning_jack_response_2 = "shutting down"
            show jack sad
            j "..."
            show asuka annoyed
            asuka "Stop it Jack. Quit holdin' it in."
            j "I don't have anything to say."
            asuka "Idiot."

    # Closing — shared across all branches.
    n "Asuka stood up. She looked like she wanted to hit something."

    asuka "Look."
    asuka "Ya don't owe anyone anythin'. But ya also don't get to just— ya know?"

    show jack neutral
    j "Well stated."

    n "She punched his shoulder. Not gently."

    asuka "You're so fucking frustrating, you know that?"

    j "The feeling is mutual."

    n "Asuka sighed and shook her head."

    show asuka neutral

    asuka "I gotta go. I'm just glad you're okay and not—"

    n "She stopped. Her jaw tightened."

    asuka "I'm glad you're okay."

    j "Asuka."

    asuka "Don't. Don't do the nice voice. I'll start crying and then I'll have to kill ya."

    show asuka leaving

    asuka "Just think about what I said, okay?"

    hide asuka

    n "She was around the corner before he could answer."
    n "The corridor went quiet. The coffee was cold."
    n "He sat there and tried to think about something that had a shape he could hold. Nothing came."
   
    with dissolve

    return
