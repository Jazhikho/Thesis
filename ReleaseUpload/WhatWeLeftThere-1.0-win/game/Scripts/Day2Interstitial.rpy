# Day 2 Interstitial — Four paths from Day2Callback choice.
# Each is a self-contained midday scene demonstrating a different approach.
# Cascade: day1_briefing_describe_choice affects texture in each path.

label day2_interstitial:

    if day2_interstitial_choice == "truth":
        jump day2_interstitial_truth
    elif day2_interstitial_choice == "care":
        jump day2_interstitial_care
    elif day2_interstitial_choice == "boundary":
        jump day2_interstitial_boundary
    else:
        jump day2_interstitial_silence


# -------------------------------------------------------
# TRUTH: Crash-site reinspection with Raven
# -------------------------------------------------------

label day2_interstitial_truth:

    scene bg_crash_site_day
    with dissolve

    stop ambience fadeout 1.0
    play ambience "audio/rain_far.ogg" fadein 2.0

    n "Midday at the route edge. Recovery markers in wet soil where the ground had not swallowed them. The corridor through brush was narrower in daylight than it had felt in memory."

    show jack guarded at left
    show raven neutral at right
    with dissolve

    n "Raven stepped down first, checked the mud with one boot, and gestured Jack forward."

    raven "Careful. Ground's still thinking about sliding."

    j "You always narrate terrain like it insulted you personally."

    raven "It usually does."

    n "They moved along the marker line. Broken brush. One flare burn low to the ground near a ditch."

    scene bg_ditch_line
    with dissolve

    show jack guarded at left
    show raven pragmatic at right
    with dissolve

    raven "There."

    n "Jack crouched by the flare scar. Raven stayed standing, watching the slope."

    j "She got this far."

    raven "Looks like it."

    j "Recovery report said partial slide."

    raven "Recovery says 'partial' when nobody wants to commit to 'bad.'"

    j "If she went down here in the dark, visibility would have been almost nothing."

    raven "Yes."

    j "And if Iria saw the flare burn, she would have kept moving."

    raven "Yes."

    j "I still think splitting the cabin was the wrong call."

    raven "Probably was."

    pause 1.0

    raven "That does not make her crazy for making it."

    j "I did not say crazy."

    raven "No. You use cleaner words."

    n "Jack walked further along the ditch, stopped at a torn strip of Academy fabric caught on a branch."

    j "That from Santos?"

    raven "Could be. Could be Rodriguez. Could be somebody from recovery leaning where they should not."

    j "You are not helping."

    raven "I am helping exactly enough."

    n "Jack freed the fabric and folded it into his palm."

    raven "What are you going to do with that?"

    j "Log it."

    raven "Not 'show it to her.'"

    j "No."

    raven "Good."

    pause 1.0

    raven "So. What changed?"

    j "The ground is uglier than the room made it sound."

    raven "That one I could have told you for free."

    j "And she was not wrong that time mattered."

    if day1_briefing_describe_choice == "generous":
        raven "You said as much in the briefing."
        j "Saying it in a room is different from standing in it."
        raven "Yeah. Don't lose that."
    else:
        raven "There it is."
        j "I am still not giving her the whole argument."
        raven "You do not have to. Just stop pretending yours was the only real one."

    n "Jack pocketed the fabric."

    $ interpret_action("iria", "day2_truth_site_inspection", action_tags=["repair_truth_disclosure"], context_tags=["high_effort", "costly"])

    return


# -------------------------------------------------------
# CARE: Quiet work for the crash survivors
# -------------------------------------------------------

label day2_interstitial_care:

    scene bg_supply_room
    with dissolve

    stop ambience fadeout 1.0
    play ambience "audio/institutional_room_tone.ogg" fadein 2.0

    n "Midday in the infirmary overflow hall. Cots along one wall. Damp field jackets on improvised hooks. A box of ration packs and folded blankets near the nurses' station."

    show jack tired at left
    with dissolve

    n "Jack carried linens from one cot to the next. A first-year with a splinted wrist watched him and tried to sit straighter."

    "First-year" "You do not have to do that yourself."

    j "Apparently I do."

    n "He stripped a ruined blanket from the foot of the cot and replaced it with a dry one."

    "First-year" "Did they find her?"

    j "No."

    "First-year" "Are they still looking?"

    j "Yes."

    n "The student nodded and looked at the wall."

    n "Jack moved to the next cot. A second survivor asleep with dried mud on one sleeve. He folded the sleeve back so the nurse could reach the IV line."

    n "Across the room, Iria was at the supply counter signing for field gauze. She looked up once, saw him, said nothing."

    n "Jack took two meal packets from the box and left one on the edge of a cot where a student had been pretending not to be hungry."

    "Student" "Thanks."

    j "Eat while it is still warm enough to pretend."

    "Nurse" "Covier. Can you carry these to storage?"

    j "Yes."

    n "He lifted a crate of med kits and crossed the hall."

    show iria controlled_distance at right
    with dissolve

    n "Iria stepped out of the supply room at the same moment. They stopped short of colliding."

    i "You missed the easier route by about ten feet."

    j "So did you."

    show jack guarded

    j "How many more kits?"

    i "Three sealed. One half-gutted. One signed out to recovery."

    j "Fine."

    n "He started past her."

    i "Jack."

    n "He stopped."

    i "The girl in bed six is allergic to the standard field wrap adhesive. Blue tabs, not white."

    j "All right."

    pause 0.5

    j "Thank you."

    if day1_briefing_describe_choice == "generous":
        pause 0.8

    n "Iria nodded and went back into the supply room."
    n "Jack continued with the crate."

    hide iria
    with dissolve

    $ interpret_action("iria", "day2_care_labor", action_tags=["care_maintenance"], context_tags=["high_effort", "costly"])

    return


# -------------------------------------------------------
# BOUNDARY: One clean move on the record
# -------------------------------------------------------

label day2_interstitial_boundary:

    scene bg_records_classroom
    with dissolve

    stop ambience fadeout 1.0
    play ambience "audio/records_room_ambience.ogg" fadein 2.0

    n "Midday outside the records office. Low buzz of old lights. A ventilation grille scraping somewhere it shouldn't."

    show jack guarded at left
    with dissolve

    n "Jack stood at the counter with two statement forms. He signed his own. Then looked at the addendum sheet clipped beneath it."
    n "He wrote a short correction. Tore the sheet free. Folded it once."

    scene bg_supply_room
    with dissolve

    show jack guarded at left
    show iria controlled_distance at right
    with dissolve

    n "Iria was at a table inside, checking inventory against a printed list. Eli Jaeger stood near the door with a crate of bottled water."

    show eli at center
    with dissolve

    n "Jack stopped at the threshold."

    eli "If you are here for a fight, pick another room."

    j "I am not."

    n "He held up the folded page."

    j "Supplement for the record."

    i "You can leave it there."

    n "He stepped just far enough inside to place it on the corner of the table. Then backed out."

    i "What is it?"

    j "I corrected my statement."

    i "To what?"

    j "That you left against the hold and not against the cabin."

    n "Iria looked at the page. Did not touch it."

    if day1_briefing_describe_choice == "generous":
        i "That matches what you said in the briefing."
        j "Yes."
        i "Then why bring it here?"
        j "Because the written version needed to match."
        n "Eli shifted the crate in his hands."
        i "All right."
        j "All right."
    else:
        i "That is a very narrow act of conscience."
        j "Yes."
        i "Why do it?"
        j "Because the first version was cleaner than it should have been."
        n "Eli watched them both and said nothing."
        i "Are you asking for something?"
        j "No."
        pause 1.0
        i "Then leave it."
        j "All right."

    hide jack
    with dissolve

    hide jack
    with dissolve

    n "Eli waited until Jack was gone."

    eli "That was small."

    i "Yes."

    eli "Small is not the same as useless."

    hide eli
    with dissolve

    n "Iria unfolded the page."

    $ interpret_action("iria", "day2_boundary_statement_correction", action_tags=["repair_boundary_renegotiation"], context_tags=["high_effort"])

    return


# -------------------------------------------------------
# SILENCE: Do not press the conflict
# -------------------------------------------------------

label day2_interstitial_silence:

    scene bg_covered_walkway
    with dissolve

    stop ambience fadeout 1.5
    play ambience "audio/rain_far.ogg" fadein 3.0

    n "Midday in the outer courtyard. The rain had stopped, but water still slipped from the metal overhang in regular drops."

    show jack tired at left
    with dissolve

    n "Jack sat on a bench with a paper cup gone cold. Students crossed the courtyard in twos and threes."

    show yuki neutral at right
    with dissolve

    n "Yuki Mori came out the infirmary side door with a binder under one arm. She saw him, stopped, then came over."

    yuki "You are hiding in public."

    j "Then I am not hiding very well."

    yuki "No."

    yuki "Are you waiting for someone?"

    j "No."

    yuki "Good. That would make this sadder."

    n "A beat."

    yuki "They announced the practicum reassignment this morning."

    j "I heard."

    yuki "I know that is not the actual thing. It is just what I keep thinking about."

    pause 1.0

    yuki "So what are you doing?"

    j "Nothing for one period."

    yuki "On purpose?"

    j "Yes."

    yuki "That might be wise. Or lazy. Hard to tell."

    j "I get that a lot."

    n "A student came out of the infirmary carrying folded laundry. Jack stood and took half the stack without being asked, carried it to the hall table, came back."

    yuki "That looked almost human."

    j "Do not start rumors."

    show yuki precise

    yuki "If she sees you out here, do not make the face."

    j "What face?"

    yuki "The one that says you chose restraint and would like credit for it."

    n "She left before he could answer."

    hide yuki
    with dissolve

    n "A few minutes later, Iria crossed the far side of the courtyard with Eli. Jack saw her. He did not call out. She saw him. She did not stop."
    n "Both kept moving."

    $ interpret_action("iria", "day2_silence_restraint", action_tags=["repair_time_space"], context_tags=["boundary_respect", "low_stakes"])

    return
