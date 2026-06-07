# Day 2 Support-Pressure — Jack + Yuki. Evening.
# Yuki delivers the seminar schedule. She has her own stake in the crisis.
# She gets one read wrong per branch — not a designed error, just a person
# applying her own framework to someone she doesn't have complete information about.

label day2_support_pressure:

    scene bg_records_classroom
    with dissolve

    stop ambience fadeout 2.0
    stop music fadeout 2.0
    play ambience "audio/records_room_ambience.ogg" fadein 2.0
    play music "audio/midday_transition_music.ogg" fadein 2.0

    n "Evening. A small records classroom near the route wing. Half the overheads off. A route map still projected on the front wall, washed pale."

    show jack tired at left
    with dissolve

    n "Jack was at one of the desks with a copied marker log and a pen he had not moved in several minutes."

    show yuki neutral at right
    with dissolve

    n "The door opened. Yuki stopped when she saw him, decided, came in. She set her binder on the front desk. She did not sit down."

    yuki "...I brought tea. But I drank it on the way here because I forgot I was bringing it for you."

    j "That sounds about right."

    yuki "I can get more."

    j "You don't have to."

    n "She stood near the projected map with her hands on the binder, looking at the route corridor."

    yuki "Today was a lot."

    j "Yeah."

    n "She shifted the binder."

    yuki "They reassigned Mira's practicum group. I was — I was supposed to be her peer mentor this term. She hadn't signed the form yet."

    n "She stopped."

    yuki "I keep thinking about the form. Which I know doesn't matter. It's just what my brain keeps—"

    n "She looked at the wall."

    j "I know."

    yuki "Yeah."

    n "She sat down on the edge of the front desk."

    yuki "Asuka told me a little. About yesterday."

    j "She talks too much."

    yuki "She was worried. That's different."

    # Conditional commentary based on which interstitial the player chose.
    if day2_interstitial_choice == "truth":

        yuki "Raven mentioned you went out there."

        j "He didn't have to. The mud did."

        yuki "Did it help?"

        j "The ground is worse than the room made it sound."

        yuki "Yeah. It usually is."

        pause 1.0

        show yuki concerned

        yuki "Just — wash the boots before tomorrow. Literally. She sees mud on your boots and she's going to think you went out there to build a case against her."

        j "That is not why I went."

        yuki "I know that. But if she thinks it, it doesn't matter what you found out there."

        j "That is not a fair read."

        yuki "No. But it's the one she might have."

        n "He had not thought about the boots. He had thought about the fabric in his pocket, the flare scar, what Raven said about the slope."

    elif day2_interstitial_choice == "care":

        yuki "You were in overflow all afternoon."

        j "There was work."

        yuki "Mm."

        pause 0.5

        yuki "She was there?"

        j "For a bit."

        yuki "Did she say anything to you?"

        j "She told me about an allergy thing. For one of the students."

        yuki "And you helped with it."

        j "Yes."

        yuki "..."

        show yuki concerned

        yuki "I think she noticed you were there. I'm just not sure she's figured out what to do with that yet."

        j "I didn't do it for her."

        yuki "I know. That's sort of the problem."

        j "What?"

        yuki "If you'd done it for her, she'd know how to read it. You didn't, so she doesn't."

        n "That was slightly off. He had seen Iria's face in the supply room — the small, careful pause before she passed him the allergy information."

    elif day2_interstitial_choice == "boundary":

        yuki "I heard you went to records."

        j "I corrected the statement."

        yuki "Which part?"

        j "That she left against the hold. Not against the cabin."

        yuki "That's a small thing."

        j "Yes."

        yuki "..."

        show yuki concerned

        yuki "Are you doing it because it needed doing, or because you're trying to — I don't know. I just want to make sure it's not—"

        j "It needed correcting."

        yuki "Okay. I believe you."

        pause 0.5

        yuki "I just don't want tomorrow to look like you've been building something. If she walks in and it looks like you've been working the record all day — that might not land the way you want it to."

        j "I know."

        yuki "Okay."

        n "She had not quite believed him."

    else:

        yuki "You were quiet today."

        j "Yes."

        yuki "The whole day."

        j "Yes."

        pause 1.0

        yuki "Was that what you wanted to do, or what you ended up doing?"

        j "..."

        j "Both, probably."

        yuki "Yeah."

        show yuki concerned

        yuki "She was quiet too, from what I saw. I don't know what she made of yours."

        j "Probably nothing."

        yuki "Maybe. Or maybe nothing is also something she's paying attention to."

        n "He had not been sending a message. He had just been — not pressing."

    # Shared continuation — the seminar assignment.
    show yuki neutral

    n "Yuki opened her binder and pulled out a printed schedule slip."

    yuki "You and Iria are both assigned to route reconstruction seminar tomorrow morning."

    j "Assigned."

    yuki "Vale and faculty safety. They decided that putting you in the same room with a task to complete counts as progress."

    n "Jack took the slip."

    yuki "It is not a hearing."

    j "It will not feel like it isn't."

    yuki "No."

    pause 1.0

    yuki "I just hope it goes okay. I know that doesn't give you anything to work with. But."

    n "She picked up the binder."

    menu:
        "Let her go first.":
            $ day3_seminar_approach = "listening"
            $ interpret_action("iria", "day2_approach_listening", action_tags=["repair_boundary_renegotiation"], context_tags=["low_stakes"])

        "Say what actually happened, plainly.":
            $ day3_seminar_approach = "clarifying"
            $ interpret_action("iria", "day2_approach_clarifying", action_tags=["repair_truth_disclosure"], context_tags=["low_stakes"])

        "Do the worksheet. Just do the worksheet.":
            $ day3_seminar_approach = "task_first"
            $ interpret_action("iria", "day2_approach_task_first", action_tags=["repair_time_space"], context_tags=["low_stakes"])

        "Get through it without making it worse.":
            $ day3_seminar_approach = "braced"
            $ interpret_action("iria", "day2_approach_braced", action_tags=["rupture_neglect"], context_tags=["low_stakes"])

    yuki "Don't rehearse. It never sounds the way you think it will."

    hide yuki
    with dissolve

    n "The route map was still on the wall."
    n "He had the slip."

    return

