# Prologue — Milestone 1 (skimmer crash). Call from `start` menu.

label prologue_m1:

    # Initialize the Jack-Iria relationship at a healthy baseline.
    # They are close before the crash — trust and warmth are high.
    python:
        iria_state = ensure_relationship_state("iria")
        iria_state.trust = 0.7
        iria_state.warmth = 0.75
        iria_state.boundary_respect = 0.7
        iria_state.motive_intelligibility = 0.6
        iria_state.shared_reality = 0.65
        iria_state.outcome_state = OutcomeState.RENEWED_TRUST
        iria_state.condition_band = "healthy"

    scene black
    play ambience "audio/rain_far.ogg" fadein 2.0

    n "On Paradise, weather never really arrived."
    n "It gathered."
    n "It leaned on windows. It pressed against route glass. It waited over the tree line like it had somewhere to be and all the time in the world."

    scene bg_skimmer_evening
    with dissolve

    play ambience "audio/skimmer_interior.ogg" fadein 2.0
    play music "audio/prologue_soft.ogg" fadein 1.5

    show jack neutral at left
    show iria neutral at right

    n "The skimmer back from Paradise City was nearly full."
    n "Upperclassmen in damp field jackets. First-years pretending not to stare. Two civic-track students asleep against their packs. Someone’s shopping bag rolling back and forth every time the transport banked."
    n "Academy issue gray. Civilian color underneath. Mud on half the boots. City neon still caught in the seams of the windows."

    i "They’re staring."

    j "They’re first-years."

    i "And?"

    j "...Yes. They’re staring."

    show iria faint_smile
    i "Good. Let them."

    show jack small_smile
    j "You’re enjoying this."

    i "I enjoy most things that make other people uncomfortable. You know this."

    n "She said it flat, the way she said everything that mattered — like she was daring you to notice."

    n "How do you answer?"
    menu:
        "Match her energy":
            $ prologue_tone = "tease"
            j "Academy-funded outreach. Very noble."
            i "Somebody has to civilize you."
            j "Bold claim from someone who ordered three appetizers."
            i "I was hungry. Don’t make it a thing."
            $ interpret_action("iria", "prologue_tone_tease", action_tags=["care_maintenance"], context_tags=["low_stakes"])
        "Say it straight":
            $ prologue_tone = "direct"
            j "It was good. Tonight."
            show iria caught
            n "She looked at him like he had said something in the wrong language. Not angry. Just caught off guard, because Jack did not usually say things like that out loud."
            i "...Yeah. It was."
            $ interpret_action("iria", "prologue_tone_direct", action_tags=["repair_truth_disclosure"], context_tags=["low_stakes", "high_effort"])
        "Change the subject":
            $ prologue_tone = "deflect"
            j "You picked the place."
            i "And you’re dodging."
            j "I’m acknowledging your taste in restaurants."
            i "You’re doing that thing where you turn sideways so nobody can tell you’re facing anything."
            n "He didn’t answer. She was right and they both knew it."
            $ interpret_action("iria", "prologue_tone_deflect", action_tags=["rupture_neglect"], context_tags=["low_stakes"])

    n "Across the aisle, two underclassmen were losing a battle with subtlety."

    show mira neutral at center
    show underclassman1 at offscreenleft
    show underclassman2 at offscreenright

    mira "You two done pretending we can’t hear you?"

    show jack surprised
    j "Were we pretending?"

    mira "Not well."
    mira "Also, for the record, if this was a date, Santos wins the pool."

    show iria grin
    i "There’s a pool?"

    underclassman1 "There was."
    underclassman1 "Mira started it after practicum three."

    mira "That is a slanderous abuse of my good name."

    underclassman2 "Your good name charged entry."

    n "Mira Santos sat two rows up with her harness unfastened halfway and her field notebook tucked under one leg like it might jump ship."
    n "Second-year. Eighteen and already too smart when she got nervous. Too brave when she got embarrassed."
    n "The kind of student faculty called promising when they meant exhausting."

    j "Harness."

    mira "It’s fine."

    j "Santos."

    n "He didn’t raise his voice. He didn’t have to. Local accent flattened by discipline, shoulders already set like he’d been born bracing against wind."

    show mira annoyed
    mira "Yes, sir."

    n "She clipped it back in."

    i "You’re making enemies."

    j "I’m preventing paperwork."

    i "You say that like there’s a difference."

    n "The pilot’s voice crackled overhead, chopped thin by old speakers."

    pilot "Approaching outer route marker seven. Weather cell has shifted east. We’ll be taking the lower corridor."
    pilot "Remain seated and keep harnesses secured. If your bag rolls away, consider it a donation to public order."

    scattered_laughter "..."

    n "A few students laughed. More checked the windows."

    scene bg_skimmer_window_storm
    with dissolve

    n "Beyond the glass, Paradise darkened by degrees."
    n "Not night. Not yet. Just cloud mass folding over the distant lights of the city, blue-white towers shrinking behind curtains of rain."
    n "Below, the forest spread in bruised greens and blue-violets, broadleaf canopies reflecting the last of the sky like oil on water."

    i "You ever think the planet resents being studied?"

    j "Constantly."

    i "One word. Very you."

    n "She leaned her shoulder against his when the skimmer dipped. Not an accident. Not quite a statement either."
    n "He didn’t move away. He noticed himself not moving away, which was different from choosing to stay."
    n "That was the thing about Iria. She closed distance without asking, and he let her, and he never quite knew if that meant something was changing or if he was just too slow to stop it."

    underclassman2 "You think they’ll cancel tomorrow’s field block?"

    mira "Not unless the relay tower falls over."
    mira "And even then they’d make us write about resilience."

    underclassman1 "You joke, but Cooper would."

    i "Cooper would assign three reflections and a journaling exercise."

    j "She’d be right to."

    i "God, you’re such a narc."

    j "I’m consistent. There’s a difference."

    i "There really isn’t."

    n "A few younger students grinned. Jack did not smile back, but he didn’t mind that they saw it."

    play sound "audio/alarm_soft.ogg"

    pilot "Correction. Turbulence front ahead."
    pilot "All students, eyes forward. No movement unless instructed."

    n "The skimmer shuddered."
    n "One bounce. Then another, harder, the hull giving a metallic groan that ran under their feet."

    show iria wary
    show jack wary

    i "That’s not good."

    j "No."

    n "He was already looking, not at the window, but at people. Harnesses. A loose case in the back. The first-year with white knuckles. Mira sitting up too straight."

    j "Santos. Stay clipped in."

    mira "I am clipped in."

    play sound "audio/turbulence_hit.ogg"
    scene bg_skimmer_tilt
    with hpunch

    underclassman1 "Shit!"

    n "The skimmer dropped."
    n "Every stomach in the cabin went with it."

    play sound "audio/warning_alarm.ogg"

    pilot "Brace. Brace now."

    n "Then the world turned mean."

    scene black
    with vpunch
    play ambience "audio/ringing.ogg"

    play sound "audio/crash_sequence.ogg"

    n "A scream."
    n "Glass spidering."
    n "Metal shrieking through wet branches."
    n "A hard white flash from somewhere overhead."
    n "His hand catching the back of her seat."
    n "Her shoulder slamming into his chest."
    n "Then mud. Tilt. Silence trying and failing to happen."

    pause 1.0

    scene bg_crash_interior_dark
    with dissolve

    stop music fadeout 1.0
    play music "audio/prologue_after.ogg" fadein 1.0
    play ambience "audio/rain_near_hull.ogg" fadein 1.0

    n "The cabin hung crooked, nose buried, one side lower than the other."
    n "Emergency strips painted everyone in bruised red."
    n "Rain hammered the hull. Something hissed from a ruptured line."
    n "Someone was crying quietly like they were trying not to get in trouble for it."

    show jack hurt at left
    show iria hurt at right

    i "Jack."

    j "I’m here."

    n "He shouldn’t have sounded that relieved. She heard it anyway."

    n "What is your immediate response?"
    menu:
        "Check Iria first":
            $ prologue_priority = "iria"
            j "Are you hurt?"
            i "You’re bleeding."
            j "That wasn’t the question."
            i "I’m fine enough. Don’t make it weird."
            $ interpret_action("iria", "prologue_priority_iria", action_tags=["care_maintenance"], context_tags=["high_effort", "costly"])
        "Start triage and cabin assessment":
            $ prologue_priority = "cabin"
            j "Sound off if you can answer."
            "Student voices" "Here. Here. I am okay. My arm. I cannot get this loose."
            $ interpret_action("iria", "prologue_priority_cabin", action_tags=["rupture_neglect"], context_tags=["low_stakes"])
        "Check on the others first":
            $ prologue_priority = "others"
            i "You do the people. I have the straps."
            j "You are not supposed to issue me orders right after a crash."
            i "I can if they are good orders."
            $ interpret_action("iria", "prologue_priority_others", action_tags=["rupture_neglect"], context_tags=["low_stakes"])

    n "They moved. He got the nearest students answering in sequence. She freed a jammed harness, steadied a first-year’s breathing, and got a med kit into the hands of someone less hurt than frightened."
    n "Different instincts. Same speed."

    play sound "audio/intercom_static.ogg"

    # Pilot gives the hold order but is weakening — pinned by the console.
    pilot "Stay inside the transport. Do not move away from the crash site."
    pilot "Storm interference is severe, the beacon may not hold, and recovery will be tracking the hull. We stay together. We stay visible. Nobody leaves this cabin."

    # Jack takes charge because the pilot is pinned.
    # CRITICAL: Jack goes outside briefly — perimeter sweep, brings students back,
    # drags the pilot out. This is what makes him hypocritical later.
    n "The pilot’s voice was weaker on the second sentence. Jack could see why — Venn was pinned behind the console, conscious but not moving."

    j "Iria, keep them stable. I’m going to check the perimeter."

    n "He went out. Brief. Controlled. He checked the immediate area around the hull, found two students who had been thrown clear, and brought them back inside. Then he went back for Venn and dragged the pilot free of the console."

    n "When he came back in, rain-soaked and breathing hard, he looked at the cabin and made the call."

    j "Nobody leaves. Storm interference is heavy, beacon may not hold, and visibility is collapsing. We stay together. We stay visible."

    n "He was repeating the pilot’s words. But the pilot was unconscious now, and Jack was the one standing."

    j "Headcount."

    i "Already on it."

    n "They counted. They counted again. The number did not fix itself."

    j "Mira?"

    silence_beat "..."

    i "Mira!"

    n "A few students twisted to look toward the rear. The split panel near the hatch was half forced open. Rain lashed through it. Mira’s notebook was on the floor three seats back, pages swelling in the wet. Her harness hung open. Not broken. Open."

    underclassman2 "She got up when we went down. I think she was trying to get to Tom because he was screaming."

    underclassman1 "I did not scream."

    underclassman2 "You absolutely screamed."

    i "Mira!"

    j "Nobody leaves the cabin."

    i "She is out there."

    j "Which is exactly why nobody leaves the cabin blind in a storm line."

    show iria turn

    i "Do not do that."

    j "Iria—"

    i "Do not make this sound reasonable."

    j "It is reasonable."

    i "She is missing in a storm and you are telling me the reasonable thing is to wait."

    j "The reasonable thing is not turning one missing student into four."

    i "She is not a number."

    j "That is not what I said."

    i "It is what you meant."

    n "The cabin had gone still around them. The younger students were watching."

    i "You went outside."

    j "That was different."

    i "You went outside. You checked the perimeter. You dragged Venn out. And now you are standing in my way telling me nobody leaves."

    j "I had line of sight. I had a purpose. I came back."

    i "And I have a purpose. Mira is out there."

    j "We have injured people here."

    i "And Mira is one of our people."

    j "I know that."

    i "Then move."

    j "No."

    n "He stepped between her and the torn opening. He did not touch her. He did not order her like an officer. He just became an obstacle."

    i "You don't get to do this. You went outside and now you're blocking me."

    j "I came back. That is the difference."

    i "The difference is you decided your risk counted and mine doesn't."

    j "That is not—"

    i "It is."

    j "Iria, if you go out blind, I may have to send more people after you."

    i "Then do not send them. I am going."

    n "What do you say?"
    menu:
        "Try to calm her and explain the terrain risk":
            $ rupture_tone = "calm"
            j "Just— wait. One minute. Let me think of something."
            i "There is nothing to think of. She is out there."
            j "I know she is out there. I’m trying to—"
            i "There is nothing to think of that ends with me staying here."
            $ interpret_action("iria", "prologue_rupture_calm", action_tags=["repair_boundary_renegotiation"], context_tags=["high_effort"])
        "Make it an order":
            $ rupture_tone = "order"
            j "I said no."
            i "You are not my commanding officer, Jack. You are not my anything."
            $ interpret_action("iria", "prologue_rupture_order", action_tags=["rupture_boundary"], context_tags=["high_impact", "public"])
        "Drop formality and plead":
            $ rupture_tone = "plead"
            j "Iria. Don’t."
            n "She hesitated for one visible second. Then she hardened again."
            $ interpret_action("iria", "prologue_rupture_plead", action_tags=["care_maintenance"], context_tags=["high_effort", "costly"])

    i "You stay, then. Keep them together. Keep them alive. Do the thing you are good at."

    j "Iria—"

    i "If she is alive and we waste the minutes she has because everyone wanted to be correct, I will not forgive that. Move."

    n "For one second it looked like he might catch her wrist. He did not."

    show iria cold at right
    with move

    play sound "audio/hatch_forced.ogg"

    n "Iria forced herself through the split hatch into rain and darkness. The storm erased her shape almost immediately."

    # Core rupture event: Iria left. Jack stayed. Both read it differently.
    $ interpret_action("iria", "prologue_core_rupture", action_tags=["rupture_value_conflict"], context_tags=["high_impact", "public"])

    scene bg_rear_opening_rain
    with dissolve

    j "Iria!"

    silence_beat "..."

    n "Jack stared into the opening one beat too long. Then someone behind him cried out in pain, and duty got there first."

    scene bg_crash_interior_dark
    with dissolve

    show jack shattered at left

    n "He turned back. Toward the bleeding. Toward the frightened. Toward the students who had not left."

    n "Outside, somewhere beyond the ruined frame and the hammering rain, Paradise swallowed sound."

    stop music fadeout 2.0
    scene black with dissolve

    n "Later, both of them would remember this differently. Not the crash. The choice."

    return
