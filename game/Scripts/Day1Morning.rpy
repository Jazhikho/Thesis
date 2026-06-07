# Day 1 Morning — Jack + Asuka.
# Asuka shows up because she needed to see him, not because she planned an intervention.
# She has her own stake — Mira was in her practicum group.
# Jack has four modes available depending on where the player takes him.
# Downstream: day1_morning_jack_response_1 and _2 affect how Jack sounds in the briefing.

label day1_morning:

    scene bg_infirmary_corridor
    with dissolve

    stop ambience fadeout 2.0
    play ambience "audio/rain_far.ogg" fadein 3.0
    play music "audio/day1_morning_music.ogg" fadein 3.0

    n "Early morning. The infirmary overflow corridor smelled like antiseptic and something electrical that had burned hours ago and nobody had found yet."
    n "Students from the crash were on cots along the far wall. Some sleeping. Some not."

    show jack tired at left
    with dissolve

    n "Jack had not slept."
    n "Paper cup of coffee gone lukewarm around four. A form on a clipboard he'd read enough times that the words had stopped meaning anything. He was still fiddling with the cup."

    show asuka concerned at right
    with dissolve

    n "Asuka Creed came down the corridor too fast for the hour. Jacket over one shoulder, hair pulled back badly."

    with vpunch

    n "She dropped into the chair beside him hard enough to rattle the clipboard off his knee, caught it before it hit the floor, and shoved it back."

    asuka "Aniki."

    asuka "Ya look terrible."

    j "Morning."

    asuka "Don't 'morning' me. Ya slept?"

    j "No."

    asuka "Eaten?"

    j "..."

    asuka "Jack."

    j "I had coffee."

    show asuka annoyed

    asuka "That's not food."

    n "She grabbed the cup out of his hand, sniffed it, put it back."

    asuka "Ya do this, ya know that? Just sit somewhere until somebody comes and finds ya."

    j "Noted."

    asuka "Don't 'noted' me either."

    if rupture_tone == "order":
        show asuka neutral
        asuka "...What happened to your face?"
        j "Nothing."
        show asuka annoyed
        asuka "I'm gonna —"
        j "Asuka."
        asuka "She —"
        j "Please drop it."
        n "Asuka's jaw stayed tight."

    show asuka sad

    asuka "They find Mira?"

    pause 2.5

    j "No."

    n "Asuka went quiet."

    pause 1.5

    asuka "She was in my practicum group. Field practicum, last term."
    asuka "She'd show up with better notes than anyone and spend the whole session talking when she shoulda been listening, and her write-up would still be the best one, and it was so —"

    n "She stopped."

    pause 1.5

    show asuka neutral

    asuka "They're still looking, ne?"

    j "Yes."

    asuka "Good."

    show asuka annoyed

    n "She rubbed her face with one hand."

    asuka "And Iria?"

    j "Recovery found her near marker eight. She's okay. Cuts."

    asuka "She find anything?"

    j "No."

    n "Asuka looked at the cots. The students on them."

    asuka "She really just left."

    menu:
        "\"She went for Mira.\"":
            $ day1_morning_jack_response_1 = "defensiveness"
            j "She went for Mira."
            show asuka neutral
            asuka "Alone. In the storm."
            j "Yes."
            n "Asuka was quiet for a second."
            asuka "At least she —"
            n "She stopped herself."
            asuka "Never mind."
            j "Yeah."
        "\"She thought I was wrong.\"":
            $ day1_morning_jack_response_1 = "doubling down"
            j "She thought I was wrong."
            show asuka neutral
            asuka "Were ya?"
            pause 1.0
            asuka "...Okay."
            n "She let it sit."
        "\"What time is the review?\"":
            $ day1_morning_jack_response_1 = "shutting down"
            j "What time is the review?"
            show asuka annoyed
            asuka "Mid-morning. Vale's running a preliminary — ya've got time."
            n "A beat."
            asuka "That wasn't what I was asking, aniki."
            j "I know."
        "Say nothing.":
            $ day1_morning_jack_response_1 = "shutting down"
            j "..."
            asuka "Aniki."
            pause 1.5
            show asuka annoyed
            asuka "Okay. Fine."
            n "She let it go. For now."

    show asuka neutral

    n "Asuka was quiet for a moment."

    asuka "I woulda gone too. If it was my people out there. I woulda gone."

    j "I know."

    asuka "And ya woulda stopped me."

    j "Yes."

    if rupture_tone == "order":
        asuka "Ya think so? I woulda punched ya too."
    else:
        asuka "Ya think so? I woulda punched ya."

    show jack guarded

    j "Aren't you supposed to take my side?"

    show asuka annoyed

    asuka "I AM on your side."

    asuka "I'm just also sayin' maybe she was a little right."

    menu:
        "\"...Yeah.\"":
            $ day1_morning_jack_response_2 = "doubt"
            show jack tired
            j "...Yeah."
            n "Asuka looked at him."
        "\"I wasn't wrong.\"":
            $ day1_morning_jack_response_2 = "defensiveness"
            show jack guarded
            j "I wasn't wrong."
            asuka "I'm not saying ya were."
            j "Then what are you saying?"
            asuka "I'm saying maybe ya both were."
            j "That doesn't help."
            asuka "No. Probably not."
        "\"The cabin was the right call.\"":
            $ day1_morning_jack_response_2 = "doubling down"
            show jack guarded
            j "The cabin was the right call."
            asuka "Sure."
            j "It was."
            asuka "...Sure, aniki."
        "Nothing.":
            $ day1_morning_jack_response_2 = "shutting down"
            show jack tired
            j "..."
            show asuka annoyed
            asuka "Jack."
            j "..."
            asuka "Ya're infuriating, ya know that?"

    n "Asuka stood up."

    asuka "I gotta go. They're reassigning Mira's practicum slot and I said I'd —"

    n "She stopped. Her jaw tightened."

    pause 1.0

    asuka "I said I'd help cover it."

    j "Asuka."

    asuka "Don't. Don't do the voice."

    n "She hit his shoulder on the way past. Not hard."

    with hpunch

    asuka "You're so frustrating."

    j "I know."

    show asuka neutral

    asuka "I'm glad you're okay."

    show asuka leaving

    asuka "Don't do anything stupid while I'm gone."

    hide asuka with move

    n "She was around the corner before he could answer."

    n "The coffee was cold. The clipboard hadn't changed."

    stop music fadeout 3.0
    stop ambience fadeout 4.0

    return