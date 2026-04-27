# Day 2 Interstitial — Four paths based on the player's choice in Day2Callback.
# Each path is a self-contained scenelet that demonstrates a different
# repair strategy (or deliberate non-action) and calls interpret_action.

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

    n "Midday at the route edge. Recovery markers still stood in wet soil where the ground had not swallowed them. The broken corridor through brush was narrower in daylight than it felt in memory."

    show jack guarded at left
    show raven neutral at right
    with dissolve

    n "Raven stepped down first, checked the mud with one boot, and gestured Jack forward."

    raven "Careful. Ground's still thinking about sliding."

    j "You always narrate terrain like it insulted you personally."

    raven "It usually does."

    n "They moved along the marker line. Broken brush caught at their jackets. One flare burn was visible low to the ground near a ditch line."

    scene bg_ditch_line
    with dissolve

    show jack guarded at left
    show raven pragmatic at right
    with dissolve

    raven "There."

    n "Jack crouched by the flare scar. Raven stayed standing, scanning the slope."

    j "She did get this far."

    raven "Looks like it."

    j "Recovery report said partial slide."

    raven "Recovery reports also say 'partial' when nobody wants to commit to 'bad.'"

    j "If she went down here in the dark, visibility would have been almost nothing."

    raven "Yes."

    j "And if Iria saw the flare burn, she would have kept moving."

    raven "Yes."

    j "I still think splitting the cabin was the wrong call."

    raven "Probably was."

    n "A beat."

    raven "That does not make her crazy for making it."

    j "I did not say crazy."

    raven "No. You use cleaner words. They leave nicer bruises."

    n "Jack walked a little farther along the ditch line, then stopped at a torn strip of Academy fabric caught on a branch."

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

    n "They stood in the wet silence a moment longer."

    raven "So. What changed?"

    j "The ground is uglier than the room made it sound."

    raven "That one I could've told you for free."

    j "And she was not wrong that time mattered."

    raven "There it is."

    j "I am still not giving her the whole argument."

    raven "You do not have to. Just stop pretending yours was the only real one."

    n "Jack pocketed the strip of fabric."

    $ interpret_action("iria", "day2_truth_site_inspection", action_tags=["repair_truth_disclosure"], context_tags=["high_effort", "costly"])

    return


# -------------------------------------------------------
# CARE: Quiet work for the crash survivors
# -------------------------------------------------------

label day2_interstitial_care:

    scene bg_supply_room
    with dissolve

    n "Midday in the infirmary overflow hall. Cots lined one wall. Damp field jackets hung from improvised hooks. A box of ration packs and folded blankets sat open near the nurses' station."

    show jack tired at left
    with dissolve

    n "Jack carried a stack of clean linens from one cot to the next. A first-year with a splinted wrist watched him approach and tried to sit straighter."

    "First-year" "You do not have to do that yourself."

    j "Apparently I do."

    n "He stripped a ruined blanket from the foot of the cot and replaced it with a dry one."

    "First-year" "Did they find her?"

    j "No."

    "First-year" "Are they still looking?"

    j "Yes."

    n "The student nodded and looked away."

    n "Jack moved to the next cot. A second crash survivor was asleep with dried mud still on one sleeve. Jack folded the sleeve back carefully so the nurse could reach the IV line."

    n "Across the room, Iria was at the supply counter signing for field gauze. She looked up once, saw him, and said nothing."

    n "Jack took two sealed meal packets from the box and left one on the edge of a cot where a student had been pretending not to ask for food."

    "Student" "Thanks."

    j "Eat while it is still warm enough to pretend."

    n "The nurse at the station checked a list and glanced at Jack."

    "Nurse" "Covier. Can you carry these to storage?"

    j "Yes."

    n "He lifted a crate of replacement med kits and crossed the hall."

    show iria controlled_distance at right
    with dissolve

    n "Iria stepped out of the supply room at the same time. They stopped just short of colliding."

    i "You missed the easier route by about ten feet."

    j "So did you."

    n "She took that in without answering."

    show jack guarded

    j "How many more kits?"

    i "Three sealed. One half-gutted. One signed out to recovery."

    j "Fine."

    n "He started past her."

    i "Jack."

    n "He stopped."

    i "The girl in bed six is allergic to the adhesive on the standard field wrap. Use the blue tabs, not the white ones."

    j "All right."

    n "A beat."

    j "Thank you."

    n "Iria nodded once and went back into the supply room."
    n "Jack continued down the hall with the crate."

    hide iria
    with dissolve

    $ interpret_action("iria", "day2_care_labor", action_tags=["care_maintenance"], context_tags=["high_effort", "costly"])

    return


# -------------------------------------------------------
# BOUNDARY: One clean move without reopening the fight
# -------------------------------------------------------

label day2_interstitial_boundary:

    scene bg_records_classroom
    with dissolve

    n "Midday outside the records office. The corridor was quiet except for the low buzz of old lights and the scrape of a ventilation grille that needed fixing."

    show jack guarded at left
    with dissolve

    n "Jack stood at the narrow counter with two written statement forms in front of him. He signed his own, then looked at the blank addendum sheet clipped beneath it."
    n "He wrote a short correction in the incident margin."
    n "He tore the addendum free, folded it once, and walked it down the corridor toward the temporary supply room."

    scene bg_supply_room
    with dissolve

    show jack guarded at left
    show iria controlled_distance at right
    with dissolve

    n "Iria was inside at a table, checking inventory against a printed list. Eli Jaeger stood near the door with a crate of bottled water in both hands."

    n "Jack stopped at the threshold."

    eli "If you are here for a fight, pick another room."

    j "I am not."

    n "Jack held up the folded page."

    j "Supplement for the record."

    i "You can leave it there."

    n "He stepped just far enough inside to place it on the corner of the table, then backed away again."

    i "What is it?"

    j "I corrected my statement."

    i "To what?"

    j "That you left against the hold and not against the cabin."

    n "Iria looked at the folded page but did not touch it."

    i "That is a very narrow act of conscience."

    j "Yes."

    i "Why do it?"

    j "Because the first version was cleaner than it should have been."

    n "Eli watched both of them and said nothing."

    i "Are you asking for something?"

    j "No."

    n "A beat."

    i "Then leave it."

    j "All right."

    n "Jack turned and went."

    hide jack
    with dissolve

    n "Eli waited until Jack was out of earshot."

    eli "That was small."

    i "Yes."

    eli "Small is not the same as useless."

    n "Iria unfolded the page."

    $ interpret_action("iria", "day2_boundary_statement_correction", action_tags=["repair_boundary_renegotiation"], context_tags=["high_effort"])

    return


# -------------------------------------------------------
# SILENCE: Do not press the conflict
# -------------------------------------------------------

label day2_interstitial_silence:

    scene bg_covered_walkway
    with dissolve

    n "Midday in the outer courtyard between the infirmary wing and the maintenance hall. The rain had stopped, but water still slipped from the metal overhang in regular drops."

    show jack tired at left
    with dissolve

    n "Jack sat on a bench with a paper cup gone cold in his hands. Students crossed the courtyard in twos and threes, speaking quietly when they spoke at all."

    show yuki neutral at right
    with dissolve

    n "Yuki Mori stepped out from the infirmary side door with a binder under one arm. She noticed him, hesitated, then came over."

    yuki "You are hiding in public."

    j "Then I am not hiding very well."

    yuki "No."

    yuki "Are you waiting for someone?"

    j "No."

    yuki "Good. That would make this sadder."

    n "Jack almost smiled."

    yuki "You are not going to fix this by saying the exact correct sentence at speed."

    j "I know."

    yuki "You also are not going to fix it by refusing to exist until the room is safer."

    j "I know."

    n "She looked toward the infirmary door."

    yuki "So what are you doing?"

    j "Nothing for one period."

    yuki "Intentionally?"

    j "Yes."

    yuki "That might be wise. Or lazy. Hard to tell with you."

    j "I get that a lot."

    yuki "You should."

    n "A student exited the infirmary carrying folded laundry. Jack stood and took half the stack without being asked, then carried it to the hall table and returned to the bench without comment."

    yuki "That looked almost human."

    j "Do not start rumors."

    show yuki precise

    yuki "If she sees you, do not make the face."

    j "What face?"

    yuki "The one that says 'I have chosen restraint and would like credit immediately.'"

    n "She left before he could answer."

    hide yuki
    with dissolve

    n "A few minutes later, Iria crossed the far side of the courtyard with Eli. Jack saw her. He did not call out. She saw him. She did not stop."
    n "Both kept moving."

    $ interpret_action("iria", "day2_silence_restraint", action_tags=["repair_time_space"], context_tags=["low_stakes"])

    return
