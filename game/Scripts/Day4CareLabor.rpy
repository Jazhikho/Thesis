# Day 4 Care-Labor — Quiet repair through action.
# Maps to storyboard S8. After the hearing, practical work.
# The player chooses how Jack uses the afternoon.
# Last scene where repair through conduct (not speech) is possible.

label day4_care_labor:

    scene bg_supply_room
    with dissolve

    n "Afternoon. The joint logistics assignment turned out to mean inventory, transport prep, and crash-site equipment recovery. Cooper had not been lying. It was not a reward."

    show jack tired at left
    with dissolve

    n "Jack stood in the equipment bay with a manifest, a crate of replacement relay parts, and the knowledge that Iria was somewhere in the same building doing the same work."

    n "The hearing was two hours old. His hands still felt like they belonged to someone who had said too much or not enough."

    n "How does he spend the afternoon?"

    menu:
        "Work alongside Iria without talking about it":
            $ day4_care_labor_choice = "alongside"

            scene bg_supply_room
            with dissolve

            show jack tired at left
            show iria tired at right
            with dissolve

            n "He found her in the secondary supply room sorting emergency beacon batteries by charge date. He picked up the other end of the manifest without asking."

            n "She looked at him. He didn't explain. She didn't tell him to leave."

            n "They worked."

            n "It wasn't comfortable. The first twenty minutes were bad — every time he reached for something near her, one of them flinched. Every time she needed him to move a crate, she pointed instead of asking, and he moved it without speaking."

            n "But the work was real. The batteries had to be sorted. The manifest had to be accurate. The med kits had to go to storage. None of that cared about the crash."

            n "He handed her a crate lid. She pointed out a mislabeled battery. He moved a heavy box from a high shelf. She told him his count on line fourteen was off by two."

            n "Somewhere around the third crate, the flinching stopped. Not because anything was fixed. Because their hands knew how to work even when the rest of them didn't know how to talk."

            # Small moment.
            n "She handed him a pen when his ran out. Their fingers touched for half a second. Neither flinched."

            if get_relationship_state("iria").warmth >= 0.35:
                i "Your handwriting is still terrible."
                j "It is functional."
                i "Those are not the same thing."
                n "Almost. Almost a smile."
            else:
                n "She pulled her hand back at normal speed. He noticed that. Normal speed, not fast. That was something."

            $ interpret_action("iria", "day4_care_alongside", action_tags=["care_maintenance"], context_tags=["high_effort", "costly"])

        "Use the time to prepare what he wants to say to her":
            $ day4_care_labor_choice = "prepare"

            scene bg_records_classroom
            with dissolve

            show jack listening at left
            with dissolve

            n "He took the manifest to the records classroom and worked alone. But he was not really working on the manifest."

            n "He kept starting sentences in his head and stopping them. 'I should have—' No. 'When you left, I—' No. 'I was not trying to—' No."

            n "Everything he came up with sounded like it was asking for something. Forgiveness, maybe. Or just for her to say he was not wrong. He did not know which was worse."

            n "He put the pen down. Picked it up. Finished the manifest. The sentences stayed unfinished."

            $ interpret_action("iria", "day4_care_prepare", action_tags=["repair_boundary_renegotiation"], context_tags=["low_stakes"])

        "Work separately and maintain distance":
            $ day4_care_labor_choice = "distance"

            scene bg_covered_walkway_rain
            with dissolve

            show jack tired at left
            with dissolve

            n "He took the equipment list and the outdoor crates and worked on the covered walkway where the rain muffled everything to a manageable distance."

            n "He could have gone inside. The work did not require being out here. But inside meant proximity, and proximity meant the possibility of conversation, and he did not trust himself to have the right one yet."

            n "Or maybe he did not trust her to hear it."

            n "Or maybe the difference between those two things had collapsed and he did not want to find out which side he was standing on."

            n "He finished the manifest. The rain continued. He went back inside when the crates were done and took the long way around."

            $ interpret_action("iria", "day4_care_distance", action_tags=["repair_time_space"], context_tags=["low_stakes"])

    return
