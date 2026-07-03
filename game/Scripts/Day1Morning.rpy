# Day 1 Morning — Jack + Asuka.
# Asuka shows up because she needed to see him, not because she planned an intervention.
# She has her own stake — Mira was in her practicum group.
# Jack has four modes available depending on where the player takes him.
# Downstream: day1_morning_jack_response_1 and _2 affect how Jack sounds in the briefing.

label day1_morning:

    scene bg_infirmary_corridor
    with dissolve

    stop ambience fadeout 2.0
    play music "audio/day1_morning_music.ogg" fadein 3.0

    n "The infirmary overflow corridor smelled like antiseptic and something electrical that had burned hours ago and nobody had found yet."
    n "Students from the crash were on cots along the far wall. Some sleeping. Some not."

    show jack tired at left
    with dissolve

    n "Jack had not slept."
    n "Paper cup of coffee gone lukewarm around four. A form on a clipboard he'd read enough times that the words had stopped meaning anything. He was still fiddling with the cup."

    show asuka concerned at right
    with dissolve

    n "Asuka Creed came down the corridor too fast for the hour. Jacket over one shoulder, hair pulled back badly."
    n "Abruptly she hugged Jack wordlessly, holding him wordlessly. He returned the hug, and then let her go as she stepped back."
    n "She dropped into the chair beside him hard enough to rattle the clipboard off his knee, caught it before it hit the floor, and shoved it back."

    play sound "audio/chair_scrape.ogg" volume 0.7
    with hpunch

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
        asuka "I'm gonna get that B—"
        j "Asuka."
        asuka "She —"
        j "Please drop it."
        n "Asuka's jaw stayed tight."

    show asuka sad

    asuka "They find Mira?"

    pause 2.5

    j "No."

    n "Asuka went quiet."

    pause 2.0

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

    asuka "...maybe if you'd gone with her, ya know?"

    menu:
        "\"... would that have made a difference?\"":
            $ day1_morning_jack_response_1 = "doubt"
            show jack sad
            j "... would that have made a difference?"
            asuka "Well, you kinda grew up here, ne? I mean... maybe... with the two of ya..."
            n "Jack rubbed his face with one hand without responding."
            asuka "...I didn't mean -"
            j "- No, I know... The whole situation is... just..."
            n "Uncomfortably, Asuka shifted in her seat, looking away."
            n "Jack looked down at his hands, then briefly shook his head, trying to clear his thoughts."
            show jack neutral
        "\"It wouldn't have made a difference.\"":
            $ day1_morning_jack_response_1 = "defensiveness"
            show jack angry
            j "It wouldn't have made a difference."
            show asuka neutral
            asuka "... you can't know that, aniki..."
            j "There's no point in hypotheticals."
            asuka "..."
            j "Don't."
            asuka "I didn't say anything."
            j "You don't have to, I know that look."
            asuka "Yeah, so what? Still thinking she might be right..."
            j "That's one opinion."
            asuka "Not saying you didn't-"
            j "- Good."
            n "They sat in uncomfortable silence for a moment."
            show jack neutral
        "\"I know what you mean. But that wasn't the right call.\"":
            $ day1_morning_jack_response_1 = "doubling down"
            show jack neutral
            j "I know what you mean. But that wasn't the right call."
            asuka "If you say so, aniki..."
            n "Jack shrugged. There wasn't much more to say."
        "Say nothing":
            $ day1_morning_jack_response_1 = "shutting down"
            show jack sad
            j "..."
            asuka "Aniki, talk to me."
            j "Nothing to say."
            asuka "But—"
            j "I'm not going to talk about this."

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

    j "I thought you were on my side."

    show asuka blunt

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
        "\"A little right is not the same as right.\"":
            $ day1_morning_jack_response_2 = "doubling down"
            show jack guarded
            j "A little right is not the same as right."
            asuka "Oh come on, aniki."
            j "Asuka, I wish Iria had found her."
            pause 1.0
            j "That still doesn't mean it was the right call."
            asuka "...Sure, aniki."
        "Nothing.":
            $ day1_morning_jack_response_2 = "shutting down"
            show jack shut_down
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

    play sound "audio/punch.ogg" volume 0.3
    with hpunch

    asuka "You're so frustrating."

    j "I know."

    show asuka neutral

    asuka "I'm glad you're okay."

    show asuka leaving

    asuka "Don't do anything stupid while I'm gone."

    hide asuka with move

    n "She was around the corner before he could answer."

    stop music fadeout 3.0
    return