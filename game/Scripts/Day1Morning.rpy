# Day 1 Morning — Jack + Asuka. The first interpretation scene.
# Jack frames how he reads Iria's decision and how he thinks she reads him.
# Committee revision: Asuka has her own stake in Mira's disappearance,
# gets one read on Iria wrong, and speaks in concrete personal terms
# rather than thematic aphorisms.

label day1_morning:

    scene bg_infirmary_corridor
    with dissolve

    n "Early morning. The infirmary overflow corridor smelled like antiseptic, wet fabric, and something electrical that had burned hours ago and nobody had found yet."
    n "Students from the crash were on cots. Some sleeping. Some pretending."
    n "The storm had passed. Everything it left behind was gray."

    show jack tired at left
    with dissolve

    n "Jack had not slept."
    n "He was sitting against the wall with a paper cup of coffee that had gone lukewarm sometime around four. A clipboard on one knee. Three forms he had read enough times that the words had stopped meaning anything."
    n "He kept lifting the cup anyway. Not to drink. Just to have something in his hands that was not the memory of the hatch."

    show asuka concerned at right
    with dissolve

    n "Asuka Creed came down the corridor too fast for the hour. Jacket over one shoulder, hair pulled back badly, and the expression she got when anger was doing the work worry usually did."

    asuka "Aniki."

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

    asuka "Don't 'noted' me either."

    n "She grabbed the coffee cup out of his hand, sniffed it, and put it back with visible contempt."

    asuka "They find Mira?"

    j "No."

    n "Asuka went quiet for exactly one second. On her, that was the equivalent of a collapse."

    asuka "She was in my practicum group. Last term."

    j "I know."

    asuka "No ya don't. She was— she was loud, right, and she'd talk when she shoulda been listening, and her field notes were better than mine, which pissed me off, and she—"

    n "She stopped. Swallowed something. Kept going."

    asuka "Whatever. They're still looking, ne?"

    j "Yes."

    asuka "Good."

    n "She rubbed her face with one hand. When she dropped it, she was angry again, which was easier."

    asuka "And Iria?"

    j "Recovery found her near marker eight. Cuts. Nothing serious."

    asuka "She find anything?"

    j "No."

    show asuka blunt

    asuka "So she ran out alone. In a storm. At night. Into terrain she didn't know. And came back with nothing."

    j "Yes."

    asuka "That's insane, Jack."

    j "Asuka—"

    asuka "No, seriously, that's— what was she thinking? She just left ya? Left the whole cabin? For what?"

    n "He didn't answer. Because 'she was trying to find Mira' was true but it wasn't the whole thing, and the whole thing was a shape he couldn't hold yet."

    asuka "I woulda punched her."

    j "No you wouldn't."

    asuka "Okay, I woulda yelled. A lot. Which is basically the same thing."

    n "She kicked the leg of his chair."

    asuka "Talk to me. Whacha think she was thinking?"

    # CHOICE 1: How Jack reads Iria's decision to leave.
    # This sets the interpretation frame for the entire game.
    n "Why did she go?"
    menu:
        "She couldn't leave Mira out there":
            $ jack_reads_iria_flag = "duty_driven"

            j "Not looking would have felt like... like leaving him to die."

            show asuka annoyed
            asuka "Doesn' make it smart."

            j "I didn't say smart."

            asuka "Nah, ya said it like it was noble. Which is worse, 'cause now ya making her the hero and ya the guy who watched."

            n "That wasn't what he meant. But he could hear how it sounded."

            j "..."

            asuka "Look, maybe she meant it that way. Maybe she just couldn't stand sitting still. Those ain't the same thing and ya don't get to pick which one it was for her."

            $ interpret_action("iria", "jack_reads_duty_driven", action_tags=["repair_truth_disclosure"], context_tags=["low_stakes"])

        "She stops seeing obstacles once a person comes first":
            $ jack_reads_iria_flag = "impulsive_loyal"

            j "Once Iria decides a person comes first, she will blow through anything in the way. Orders. Terrain. Common sense. Whatever is there."

            asuka "Sounds closer."

            j "Closer is not cleaner."

            asuka "No, but at least ya calling it what it was. Dangerous."

            j "She was not careless."

            asuka "Neva said careless. Said dangerous. Those ain't the same thing and ya know it."

            n "He did know it. He just did not want to be the one holding that word next to her name."

            $ interpret_action("iria", "jack_reads_impulsive_loyal", action_tags=["rupture_misunderstanding"], context_tags=["low_stakes"])

        "She thought I was wrong":
            $ jack_reads_iria_flag = "defiant"

            j "She thought I was wrong. And she wanted me to know it."

            asuka "So this is about you now?"

            j "That's not—"

            asuka "Sounds like it. Sounds like 'she defied me and I'm mad about it.'"

            j "That's not what I said."

            asuka "It's what it sounds like from here, aniki."

            n "He wanted to take it back. Not because it was wrong. Because hearing Asuka say it back made it sound petty, and the night had been too big for petty."

            $ interpret_action("iria", "jack_reads_defiant", action_tags=["rupture_value_conflict"], context_tags=["low_stakes"])

        "I don't know":
            $ jack_reads_iria_flag = "refuses_read"

            j "I don't know."

            asuka "Bullshit."

            j "Asuka."

            asuka "No, seriously, bullshit. Ya sat in that cabin all night. Ya had nothin' to do but think. And ya tellin' me ya got no read on her at all?"

            j "I'm telling you I don't have one I trust."

            asuka "Well that's different. That's just ya being scared to pick wrong."

            n "He didn't have anything to say to that."

            $ interpret_action("iria", "jack_reads_refuses_read", action_tags=["repair_boundary_renegotiation"], context_tags=["low_stakes"])

    # Shared transition — Asuka shifts to the second question.
    n "She studied him for a second that felt longer than it was."

    asuka "Whacha think she tellin' people ya did?"

    # CHOICE 2: How Jack thinks Iria is telling the story of him.
    # This sets his self-protective frame for future scenes.
    n "What story is Iria telling about him?"
    menu:
        "That I chose the cabin over Mira":
            $ jack_thinks_iria_reads_him_flag = "chose_cabin"

            j "That I chose the cabin over Mira."

            asuka "Did ya?"

            j "I chose the people I still had in front of me."

            asuka "That not a no."

            j "No."

            # REVISION: less polished narration — rawer.
            n "He wanted a version of that sentence that did not sound like a confession. He could not find one."

            asuka "'Course she gonna be angry."

        "That I hid behind procedure":
            $ jack_thinks_iria_reads_him_flag = "procedural"

            j "That I hid behind procedure."

            asuka "Did ya?"

            j "No."

            asuka "Then don't start talkin' like her version gotta be the final one."

            j "That is not how doubt works."

            asuka "No, but it's how ya work. Ya hear one bad story about yaself and ya start furnishing the room."

        "That I was trying to keep everyone alive, and she hated me for it":
            $ jack_thinks_iria_reads_him_flag = "care_rejected"

            j "That I was trying to keep everyone alive, and she hated me for what that meant."

            asuka "Tha's either generous or stupid."

            j "Those are not mutually exclusive."

            asuka "With ya, it's prolly both."

            n "He almost said 'maybe,' which would have proved her point so thoroughly it circled back around into something worse."

        "That I was just in the way":
            $ jack_thinks_iria_reads_him_flag = "beyond_reaching"

            j "That I was just... the thing standing between her and the door."

            asuka "Jack."

            j "That's what it looked like."

            asuka "Don't do that. Don't make yaself smaller than ya were."

            j "I'm not."

            asuka "Ya are. Ya literally just described yaself as furniture."

    # Closing — shared across all branches.
    show asuka concerned

    n "Asuka stood up. She looked like she wanted to hit something."

    asuka "Look."
    asuka "Ya don't owe anybody a prettier version of yaself than whatever ya were in that cabin. But ya also don't get to just— sit here and dissolve into the wall, okay?"

    j "I'm not dissolving."

    asuka "Ya literally blending into the paint, aniki."

    n "She punched his shoulder. Not gently."

    asuka "I gotta go. They're reassigning Mira's practicum slot and somebody's gotta—"

    n "She stopped. Her jaw tightened."

    asuka "Somebody's gotta cover it."

    j "Asuka."

    asuka "Don't. Don't do the nice voice. I'll start crying and then I'll have to kill ya and that's a lot of paperwork."

    show asuka leaving

    n "She was already moving. That was how Asuka handled things — she moved. Standing still was someone else's skill."

    asuka "Don't be stupid while I'm gone."

    n "She was around the corner before he could answer."
    n "The corridor went quiet. The forms on his knee hadn't changed. The coffee was cold."
    n "He sat there and tried to think about something that had a shape he could hold. Nothing came."

    hide asuka
    with dissolve

    return
