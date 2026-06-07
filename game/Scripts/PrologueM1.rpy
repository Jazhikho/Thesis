# Prologue — Milestone 1 (skimmer crash). Call from `start` menu.

label prologue_m1:

    # Initialize the Jack-Iria relationship at a healthy baseline.
    # They are close before the crash — trust and warmth are high.
    python:
        iria_state = ensure_relationship_state("iria")
        iria_state.trust = 0.5
        iria_state.warmth = 0.5
        iria_state.boundary_respect = 0.7
        iria_state.motive_intelligibility = 0.5
        iria_state.shared_reality = 0.75
        iria_state.outcome_state = OutcomeState.RENEWED_TRUST
        iria_state.condition_band = "healthy"

    scene black
    play ambience "audio/rain_far.ogg" fadein 2.0

    n "The rains of Paradise's equitorial jungle were an entity unto themselves."
    n "Like a curtain drawn across the sky, they would gather in wait, watching the world below."
    n "The jungle itself was a living thing, a vast organism that breathed and moved and changed with the seasons."
    n "A misstep could always lead to disaster - could lead to being swallowed whole by the jungle."
    n "But it was the rains which would obscure the world from view, distorting reality, turning simple choices into dangerous ones."

    scene bg_skimmer_evening
    with dissolve

    play ambience "audio/skimmer_interior.ogg" fadein 2.0
    play music "audio/prologue_soft.ogg" fadein 1.5

    n "The skimmer back from Paradise City was nearly full, racing ahead of gathering thunderclouds back to the Academy, an elite collegiate enclave at the periphery of major powers, nestled firmly in no-man's-land between them."
    n "Upperclassmen in damp field jackets. First-years pretending not to stare. Two civic-track students asleep against their packs. Someone's shopping bag rolling back and forth every time the transport banked."
    n "Academy issue gray. Civilian color underneath. Mud on half the boots. City neon still caught in the seams of the windows."

    show jack neutral at left
    show iria neutral at right

    i "They're staring."

    j "They're first-years."

    i "And?"

    j "...Yes. They're staring."

    show iria annoyed
    i "Why."

    menu:
        "Who knows?":
            $ prologue_tone = "dense"
            j "I don't know. Maybe they're just curious."
            i "Maybe they're just stupid."
            j "Iria."
            show iria neutral
            $ interpret_action("iria", "prologue_tone_dense", action_tags=["rupture_neglect"], context_tags=["low_stakes"])
        "Maybe they think we're a couple.":
            $ prologue_tone = "tease"
            j "Maybe they think we're a couple."
            i "That's not a thing."
            j "Oh?"
            show iria happy
            $ interpret_action("iria", "prologue_tone_tease", action_tags=["care_maintenance"], context_tags=["low_stakes"])
        "Maybe I got something on my face?":
            $ prologue_tone = "deflect"
            j "Maybe I got something on my face?"
            show iria neutral
            i "What?"
            j "I don't know. Maybe it's just a coincidence."
            $ interpret_action("iria", "prologue_tone_deflect", action_tags=["repair_time_space"], context_tags=["low_stakes"])
        "It's not often they see their sempais outside of class.":
            $ prologue_tone = "direct"
            j "It's not often they see their sempais outside of class."
            show iria neutral
            i "Huh. I guess that makes sense."
            $ interpret_action("iria", "prologue_tone_direct", action_tags=["care_maintenance"], context_tags=["low_stakes"])

    n "With a shrug, she looked out the window."

    show mira neutral at center
    show iria neutral

    mira "For the record, if this was a date, I win the pool."

    if prologue_tone != "tease":
        show jack surprised
        j "Huh?"
        show iria slight_smile
        i "It was a swing and a miss, Mira."
        j "What?"
        show iria neutral
        i "What?"
        n "Jack studied Iria's blank expression, trying to read her thoughts. After a moment, he shrugged and looked back to Mira."
    else:
        show iria grin
        i "There's a pool?"

    n "Mira Santos sat two rows up with her harness unfastened halfway and her field notebook tucked under one leg like it might jump ship."
    n "Second-year. Eighteen and already too smart when she got nervous. Too brave when she got embarrassed."
    n "The kind of student faculty called promising when they meant exhausting."

    j "Harness."

    mira "It's fine."

    j "Santos."

    n "He didn't raise his voice. He didn't have to. Jack's shoulders were always set against an invisible burden, like he'd been born bracing against wind."
    n "His cloak of duty hung around him, a second skin. A natural leader, however reluctantly."

    show mira annoyed
    mira "Yes, sir."

    n "She clipped it back in."

    hide mira

    i "And there it is..."

    j "What?"

    i "You're good at making enemies, did you know that?"

    j "There's a right way to do things."

    i "You say that like there's a difference."

    n "The pilot's voice crackled overhead, chopped thin by old speakers."

    pilot "Approaching outer route marker seven. Weather cell has shifted east. We'll be taking the lower corridor."
    pilot "Remain seated and keep harnesses secured."

    scene bg_skimmer_window_storm
    with dissolve

    show jack neutral at left
    show iria neutral at right

    n "Beyond the glass, Paradise darkened by degrees."
    n "Not night. Not yet. Just cloud mass folding over the distant lights of the city, blue-white towers shrinking behind curtains of rain."
    n "Below, the forest spread in bruised greens and blue-violets, broadleaf canopies reflecting the last of the sky like oil on water."

    j "Better safe than sorry, right?"

    i "Please. Gag me with a spoon."

    pause 0.5

    show mira neutral

    mira "You think they'll cancel tomorrow's field block?"

    i "Not unless the relay tower falls over. And even then they'd make us write about resilience."

    mira "Would Professor Cooper really do that?"

    i "Pfft. Try three reflections and a journaling exercise."

    hide mira

    j "She'd be right to."

    i "God, you're such a narc."

    j "I'm consistent. There's a difference."

    i "There really isn't."

    play sound "audio/alarm_soft.ogg"

    pilot "Correction. Turbulence front ahead."
    pilot "All students, eyes forward. No movement unless instructed."

    with vpunch
    n "The skimmer shuddered."
    with vpunch
    n "One bounce. Then another, harder, the hull giving a metallic groan that ran under their feet."

    show iria wary
    show jack wary

    i "That's not good."

    j "No."

    play sound "audio/turbulence_hit.ogg"
    scene bg_skimmer_tilt
    with vpunch

    n "The skimmer dropped."
    n "Every stomach in the cabin went with it."

    play sound "audio/warning_alarm.ogg"

    pilot "Brace! Brace now!"

    play sound "audio/crash_sequence.ogg"
    n "A brief rush of green, then a hard black."

    scene black
    with vpunch
    play ambience "audio/ringing.ogg"

    pause 3.0

    scene bg_crash_interior_dark
    with dissolve

    stop music fadeout 1.0
    play music "audio/prologue_after.ogg" fadein 1.0
    stop ambience fadeout 0.5
    play ambience "audio/rain_near_hull.ogg" fadein 1.5

    n "The cabin hung crooked, nose buried, one side lower than the other."
    n "Emergency strips painted everyone in bruised red."
    n "Rain hammered the hull. Something hissed from a ruptured line."
    n "Someone was crying quietly like they were trying not to get in trouble for it."

    show jack hurt at left

    j "Iria?"

    show iria hurt at right

    i "Not dead."

    n "But certainly shaken."

    n "Rattled, Jack looked around the cabin. It was hard to see anything in the dark, but he could make out the forms of the other students in their seats, still strapped in."
    n "Then, with a flash of lightning, he saw that part of the cabin had been torn away, and beyond it, the jungle was visible in the distance."

    menu:
        "Secure the pilot":
            $ prologue_action = "secure_pilot"
            j "Check the others, I'm going to check the pilot."
            i "Yeah, I'm fine, nothing broken."
            j "I... I could see you're ok, I meant —"
            i "— Just go."
            n "After a beat, Jack moved toward the front of the cabin, but stopped - the door was jammed shut."
            n "Making a quick decision, Jack moved through the open hatch, and disappeared into the rain filled darkness."
            hide jack
            $ interpret_action("iria", "prologue_priority_pilot", action_tags=["care_maintenance"], context_tags=["high_effort", "costly"])
        "Check the outside for survivors":
            $ prologue_action = "check_outside"
            n "Jack moved through the open hatch, and disappeared into the rain filled darkness."
            hide jack
            i "Ugh. Typical."
            $ interpret_action("iria", "prologue_priority_cabin", action_tags=["rupture_neglect"], context_tags=["low_stakes"])

    n "She untangled her harness and began to call out to the others."
    i "Sound off if you can answer."
    n "One by one, the students responded, their voices echoing through the cabin."
    n "Jack returned as Iria was finishing her count."

    show jack neutral at left
    j "Everyone stay inside the transport. Do not move away from the crash site."
    j "Storm interference is severe, the beacon may not hold, and recovery will be tracking the hull. We stay together. We stay visible. Nobody leaves this cabin."
    n "He turned to Iria, seeing a look of concern on her face."

    j "Headcount?"

    i "I'm coming up short."

    n "They counted. They counted again. The number did not fix itself."

    j "Mira?"

    pause 0.5

    n "Silence echoed in reply."

    i "Mira!"

    n "Everyone's eyes turned to the open gash in the hull. The seat that Mira had been sitting in was missing, torn clean away from the hull."
    n "Her harness hung open. Not broken. Open. She had unclipped it. She had gotten up."

    show iria wary
    i "Mira!"

    n "Iria tried to move toward the breach. Jack stepped in front of it."

    show jack guarded
    pause 2.0

    j "Nobody leaves the cabin."

    pause 2.0

    i "She is out there."

    j "There was no sign of her. The jungle is not a place to go wandering, even if there wasn't a storm."

    show iria angry

    i "Go fuck yourself."

    j "Iria —"

    i "— Don't even try to be reasonable about this."

    j "I'm being rational."

    i "Oh, *I'm* being irrational?"

    show jack annoyed

    j "I'm trying not to turn one missing student into two."

    i "So she's a number now."

    j "That is not what I —"

    i "— It is what you meant."

    n "The cabin had gone still around them. The younger students were watching."

    i "You went outside!"

    j "That was different!"

    i "You FUCKING hypocrite!"

    j "I know the terrain. I had a purpose. I —"

    i "— And *I* have a purpose. Mira is out there."

    j "We have injured people —"

    i "— And Mira is one of our people."

    j "I know —"

    i "— Then move."

    j "No!"

    i "I FUCKING SAID MOVE!"

    j "There is the difference —"

    i "— What, your risk counts and mine doesn't?!"

    j "That is not—"

    i "— It is!"

    j "Iria —"

    i "— You've got one second."

    menu:
        "Try to calm her and think of a plan":
            $ rupture_tone = "calm"
            j "Just— wait. One minute. Let me think of something."
            i "One second's up."
            j "I know she is out there. I'm trying to—"
            i "—You stay and try, I'll *do.*"
            n "Iria moved past him, her eyes hard."
            hide iria
            $ interpret_action("iria", "prologue_rupture_calm", action_tags=["repair_boundary_renegotiation"], context_tags=["high_effort"])
        "Make it an order":
            $ rupture_tone = "order"
            j "I said no."
            show impact_flash
            with Dissolve(0.02)
            show jack hurt at hit_left
            with hpunch
            hide impact_flash
            with Dissolve(0.08)
            i "You're not the boss of me, Jack. You are not my *anything*."
            hide iria
            $ interpret_action("iria", "prologue_rupture_order", action_tags=["rupture_boundary"], context_tags=["high_impact", "public"])
        "Drop formality and plead":
            $ rupture_tone = "plead"
            show jack neutral
            j "Iria, please don't."
            show iria neutral
            n "She hesitated for one visible second. Then she hardened again."
            $ interpret_action("iria", "prologue_rupture_plead", action_tags=["care_maintenance"], context_tags=["high_effort", "costly"])
            show iria angry
            i "You stay, then. Keep them together. Keep them alive. Do the thing you're good at."
            with move
            hide iria
        "Move":
            $ rupture_tone = "move"
            n "Jack silently moved to the side, allowing Iria to pass."
            hide iria
            $ interpret_action("iria", "prologue_rupture_move", action_tags=["rupture_boundary"], context_tags=["high_impact", "public"])

    play sound "audio/hatch_forced.ogg"

    n "The storm erased her shape almost immediately."

    scene bg_rear_opening_rain
    with dissolve

    show jack hurt at left

    j "Iria!"

    pause 3.0

    n "Jack stared into the opening one beat too long. Then someone behind him cried out in pain."

    scene bg_crash_interior_dark
    with dissolve

    show jack shattered at left

    n "He turned back toward the remaining students. There was nothing left to do but wait."

    stop music fadeout 2.0
    scene black
    with dissolve

    return
