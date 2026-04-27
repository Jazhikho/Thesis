# Day 2 Support-Pressure — Jack + Yuki.
# Evening scene. Yuki delivers the seminar assignment and reflects
# on what Jack did during the interstitial.
#
# COMMITTEE REVISION: Yuki has her own stake in the crisis (she's
# processing Mira's disappearance and the institutional response).
# She gets one read on Jack's situation wrong. Her language is
# concrete and personal rather than aphoristic.

label day2_support_pressure:

    scene bg_records_classroom
    with dissolve

    n "Evening in a small records classroom near the route wing. Half the overhead lights were off. A route map was still projected across the front wall, washed pale by the dimmed room."

    show jack tired at left
    with dissolve

    n "Jack was alone at one of the desks with a copied marker log, a blank statement supplement, and a pen he had not moved in several minutes."

    show yuki neutral at right
    with dissolve

    n "The classroom door opened. Yuki Mori stepped inside with a binder tucked against her chest. She stopped when she saw him, like she was deciding whether to come in or leave him alone."
    n "She came in. She set the binder on the front desk. She did not sit down."

    n "For a few seconds, neither of them said anything. Yuki stood near the projected map with her hands folded on the binder, looking at the route corridor like she was reading it."

    yuki "...I brought tea. But I drank it on the way here because I forgot I was bringing it for you."

    j "That sounds about right."

    yuki "I can get more."

    j "You don't have to."

    n "She stayed standing. She had a way of being in a room without taking up space — not shrinking, exactly, but waiting. Letting the room decide if it wanted her there."

    yuki "Today was... a lot."

    j "Yeah."

    n "Another silence. She shifted the binder in her arms."

    yuki "They reassigned Mira's practicum group. I was, um—"

    n "She stopped. Started again."

    yuki "I was supposed to be her peer mentor this term. She hadn't signed the form yet. I keep thinking about that. The form. Which is... I know it doesn't matter. It's just what my brain decided to—"

    n "She trailed off and looked at the wall."

    j "I know."

    yuki "Yeah."

    n "She sat down on the edge of the front desk, carefully, like she wasn't sure she was allowed."

    yuki "Asuka told me a little. About last night."

    j "She talks too much."

    yuki "She was worried. That's different."

    n "Jack didn't argue with that. Yuki had a way of saying true things so quietly that arguing with them felt cruel."

    # Conditional commentary based on which interstitial the player chose.
    if day2_interstitial_choice == "truth":
        yuki "Raven mentioned you went to the crash site."

        j "He mentioned that, did he."

        yuki "No. The mud did."

        j "The ground is worse than the room made it sound."

        yuki "That usually happens when people are trying to survive a room instead of a situation."

        j "She was not wrong that time mattered."

        yuki "And you were not wrong that a broken cabin was still a problem."

        j "Those do not seem to like each other."

        # REVISION: more concrete, less aphoristic.
        yuki "No. But they can both be in the same report without one of them having to lose."

        show yuki concerned

        # REVISION: Yuki gets one read WRONG — she assumes the site visit was about building a case.
        yuki "Just be careful tomorrow. Going to the site — that looks like preparation. Like you are gathering ammunition."

        j "That is not why I went."

        yuki "I believe you. But she might not. And if she sees mud on your boots and thinks you went out there to prove her wrong, the ground truth will not matter."

        n "He had not considered that. It was not what he had done. But Yuki was describing how it could look to someone who was already hurt, and the description was close enough to sting."

        j "That is not a fair reading."

        yuki "No. But... that does not mean she will see it the way you did."

    elif day2_interstitial_choice == "care":
        yuki "You spent the period in overflow."

        j "There was work."

        yuki "Yes."

        n "A beat."

        yuki "You were useful."

        j "That is not difficult."

        yuki "No. Staying useful when you are angry usually is."

        j "I was not angry."

        show yuki precise

        yuki "That sentence would land better if you were worse at jaw tension."

        j "..."

        yuki "For what it is worth, she noticed."

        j "I did not do it for her."

        yuki "I know."

        # REVISION: concrete language about what care does and does not accomplish.
        yuki "But here is the thing people get wrong about doing the work. They think it finishes the conversation. It does not. It earns you the right to have it without her thinking you are performing."

        # REVISION: Yuki wrong — she underestimates how much the care mattered to Iria.
        yuki "I am not sure she sees the difference yet. Between Jack-doing-penance and Jack-because-it-needed-doing."

        n "That was not quite right. Jack had seen Iria's face in the supply room — the brief, careful attention she gave the med kit information. That was not someone who could not see the difference. That was someone deciding whether to trust what she saw."
        n "But he did not correct Yuki. Partly because he was not sure enough. Partly because admitting he had noticed Iria noticing felt like claiming something he had not earned."

    elif day2_interstitial_choice == "boundary":
        yuki "I heard you amended your statement."

        j "That travels quickly."

        yuki "Most things do when people are looking for any new shape the story could take."

        j "It needed correcting."

        yuki "Yes."

        j "It was small."

        yuki "Also yes."

        show yuki precise

        # REVISION: concrete, not aphoristic.
        yuki "Small corrections are underrated. The first version of that statement was doing work you did not ask it to do."

        j "Meaning."

        yuki "Meaning it made staying sound like the whole answer instead of half of one. The addendum narrows that."

        # REVISION: Yuki wrong — she assumes the correction was strategic rather than genuine.
        yuki "Just make sure tomorrow does not look like a campaign. One correction followed by a seminar where you happen to sound reasonable — that starts to look like a strategy, not a conscience."

        n "It was not a strategy. But Jack could see how it might look that way to someone watching the sequence instead of living it. The problem was that Yuki was right about the optics and wrong about the motive, and both of those things were true at the same time."

    else:
        yuki "You were quiet today."

        j "That can happen."

        yuki "Not by accident, this time."

        j "I thought pressing it again would make it worse."

        yuki "Maybe."

        j "That is not especially helpful."

        yuki "It is still accurate."

        show yuki precise

        # REVISION: concrete rather than aphoristic.
        yuki "There is a version of quiet that gives someone room. And there is a version that just makes you invisible in a way that looks careful."

        j "What is the difference?"

        yuki "Whether she knows you are doing it on purpose."

        # REVISION: Yuki wrong — she reads his silence as avoidance when it was genuine restraint.
        yuki "From the outside, today looked like you decided not to be in the story for a while. And that can feel like its own kind of message."

        n "That was not what he had been doing. Or maybe it was. The line between restraint and retreat had been thinner than he wanted to admit since the briefing room."
        n "He did not have a rebuttal. Not because she was right. Because she was describing a version of him that was close enough to the real one to make the difference hard to locate."

    # Shared continuation — the seminar assignment.
    show yuki neutral

    n "Yuki opened her binder, removed a printed schedule slip, and set it on the desk in front of him."

    yuki "You and Iria are both assigned to route reconstruction seminar tomorrow morning."

    j "Assigned."

    yuki "That is the polite version."

    j "Vale?"

    yuki "And faculty safety. They decided putting you in the same room under fluorescent lights counts as progress."

    n "Jack picked up the slip and read it."

    yuki "It is not a hearing."

    j "That does not mean it will feel better."

    yuki "No. It does mean you should not treat it like closing argument."

    n "A beat."

    # REVISION: Yuki's own feeling surfaces here — she's worried, not just advising.
    yuki "I want this to go well, Jack. Not for the Academy. For you. And for her. Because if it does not, the version of this story where you are both just fine gets harder to maintain every day."

    j "Does she know that?"

    yuki "Probably not. Neither do you, most of the time."

    n "She took the binder back into her arms."

    yuki "Answer the question that is in front of you tomorrow. Not the whole week. Not the whole night. Just the question."

    # CHOICE: How does Jack intend to enter the seminar?
    n "How will Jack enter that room?"
    menu:
        "Prepared to listen before clarifying":
            $ day3_seminar_approach = "listening"
            $ interpret_action("iria", "day2_approach_listening", action_tags=["repair_boundary_renegotiation"], context_tags=["low_stakes"])

        "Prepared to make his reasoning plain":
            $ day3_seminar_approach = "clarifying"
            $ interpret_action("iria", "day2_approach_clarifying", action_tags=["repair_truth_disclosure"], context_tags=["low_stakes"])

        "Focused on the task, not the relationship":
            $ day3_seminar_approach = "task_first"
            $ interpret_action("iria", "day2_approach_task_first", action_tags=["repair_time_space"], context_tags=["low_stakes"])

        "Expecting the conversation to fail":
            $ day3_seminar_approach = "braced"
            $ interpret_action("iria", "day2_approach_braced", action_tags=["rupture_neglect"], context_tags=["low_stakes"])

    show yuki neutral

    yuki "Do not rehearse speeches in here all night. It makes the room unbearable for everyone else tomorrow."

    hide yuki
    with dissolve

    n "She exited."
    n "Jack looked at the printed assignment slip in his hand."
    n "Tomorrow he would be in the same room as Iria again, with a worksheet and fluorescent lights and the whole weight of the crash between them."
    n "He was not ready. He did not think she was either."
    n "That might have been the only thing they still agreed on."

    return
