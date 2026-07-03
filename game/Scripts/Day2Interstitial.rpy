# Day 2 Interstitial — Four paths from Day2Callback choice.
# Each is a self-contained midday scene demonstrating a different approach.
# Cascade: day1_briefing_describe_choice affects texture in each path.
#
# truth    → Crash-site reinspection with Raven. Unchanged.
# care     → Jack goes to Iria directly. Performed care. Complex.
#            Branches on initial approach choice + rupture_tone.
#            Optional second beat lets Jack push further or leave it.
#            Sets: day2_care_approach, day2_care_second
# boundary → Jack + Eli. Player-driven Q&A with repeating menu.
#            Player can ask Eli to relay a message to Iria.
#            Message meaning filters through Iria's current rupture lens.
#            Sets: eli_message_choice (string or None)
# silence  → Courtyard. Yuki. Unchanged.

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
    play sound "audio/rain_far.ogg" fadein 2.0

    n "Midday at the route edge. Recovery markers in wet soil where the ground had not swallowed them. The corridor through brush was narrower in daylight than it had felt in memory."

    show jack guarded at left
    show raven neutral at right
    with dissolve

    n "Raven stepped down first, checked the mud with one boot, and gestured Jack forward."

    raven "Watch the first step - it's a doozy!"

    j "...Doozy?"

    raven "Just watch your step."

    hide jack
    hide raven
    with dissolve

    n "They moved carefully through the broken brush. The downed craft loomed like an ugly scar in the undergrowth."
    n "Already, vines and plant life were moving in, reclaiming the space the wreck had carved out."
    n "The two of them stayed close. Jack's swords were drawn — relaxed, but ready. Raven was less tense, but his hand hovered near his pistol all the same."

    n "They'd only been out half an hour, but the rain was already building in the distance."
    n "Jack was about to say something when Raven called out."

    scene bg_ditch_line
    with dissolve

    show jack guarded at left
    show raven pragmatic at right
    with dissolve

    raven "There."

    n "Jack crouched by the flare scar. Raven stayed standing, watching the slope."

    j "She was out here. She got this far."

    raven "Looks like it."

    j "...We're closer to marker seven than eight."

    raven "So Iria went the wrong way."

    j "If she went down here in the dark, visibility would have been almost nothing."

    raven "Which means even if she had line of sight on the flare, she may not have spotted it."

    pause 1.0

    menu:
        "\"I still think splitting the cabin was the wrong call.\"":
            $ truth_conclusion = "hold_was_right"
            j "I still think splitting the cabin was the wrong call."
            raven "Could be."
            pause 0.5
            j "Doesn't change what she did or why."
            raven "I mean, she wasn't crazy for trying to search."
            j "I did not say crazy."
            raven "No. Not in so many words."

        "\"Iria was right.\"":
            $ truth_conclusion = "iria_was_right"
            j "Iria was right."
            n "Raven looked at him."
            raven "About what, exactly."
            j "Going. She was right to go."
            pause 0.5
            raven "Huh. I never thought I'd see the day you'd admit you were wrong."

        "\"Going out may not have made a difference.\"":
            $ truth_conclusion = "no_difference"
            j "Going out may not have made a difference."
            n "Raven didn't answer right away."
            pause 0.8
            raven "Maybe."

        "\"We need to keep looking.\"":
            $ truth_conclusion = "keep_looking"
            j "We need to keep looking."
            raven "Buddy, I'm with you. But I just repaired that skimmer and the weather's coming in fast."
            n "Jack looked at the darkening treeline. He knew Raven was right."
            j "...Now I know how Iria felt."

        "\"Do you think the weather will hold?\"":
            $ truth_conclusion = "weather_check"
            j "Do you think the weather will hold?"
            n "Raven shook his head."
            raven "No. You know better than I do how fast this stuff moves."

        "\"We need to go back.\"":
            $ truth_conclusion = "go_back"
            j "We need to go back."
            raven "Yeah. Sorry, buddy. Grab the flare — we can report what we found at least."

    n "The jungle pressed in around them. Both of them could hear the rain building at the treeline."

    raven "For what it's worth — I think you made the right call."

    n "The two paused a moment as Jack glanced back at his friend."

    raven "Look, I didn't know Mira like you, and I'm sure she was a good kid. But if I were the pilot on the skimmer that night, there is no way I would have let anyone out to check the area, no matter how much it sucked."

    j "That's... not what I was expecting to hear."

    show raven happy

    n "Raven gave him a lopsided smile."

    raven "Why, because I'm a reckless idiot?"

    j "Your words."

    raven "Fuck off."

    show raven neutral

    pause 0.5

    raven "Come on. We gotta get back."

    # Private conclusions move little on their own — Iria isn't here.
    # What's visible to her (he went out; the flare got reported) carries the
    # weight; the rest pays off only if it reaches the record on Day 4.
    if truth_conclusion == "iria_was_right":
        $ adjust_relationship_axes("iria", trust=0.03, motive_intelligibility=0.05, shared_reality=0.06)
    elif truth_conclusion == "hold_was_right":
        $ adjust_relationship_axes("iria", trust=0.02, motive_intelligibility=0.04, shared_reality=0.05)
    elif truth_conclusion == "no_difference":
        $ adjust_relationship_axes("iria", trust=0.015, motive_intelligibility=0.025, shared_reality=0.03)
    else:
        $ adjust_relationship_axes("iria", trust=0.015, motive_intelligibility=0.02, shared_reality=0.025)

    return


# -------------------------------------------------------
# CARE: Jack goes to Iria directly.
# -------------------------------------------------------
# Not every choice is the right one. This is performed care territory —
# Jack showing up because he needs to do something, and Iria knowing it.
# The complexity is in what he says, and whether he says the real thing.
#
# Branching:
#   First menu → what Jack leads with
#   rupture_tone → colors Iria's read on the "shouldn't have said it" path
#   Second beat → available on "check" and "information" approaches;
#                 lets Jack say something more honest or leave it alone

# -------------------------------------------------------
# CARE: Jack goes to Iria directly.
# -------------------------------------------------------
# Not every choice is the right one. This is performed care territory —
# Jack showing up because he needs to do something, and Iria knowing it.
# The complexity is in what he says, and whether he says the real thing.
#
# Menu structure:
#   Option A  — "Wanted to see how you were doing." (always)
#   Option B  — Search update, practical cover (always)
#   Option C  — Briefing-specific. One gates in based on
#               day1_briefing_describe_choice. Label and Iria's response
#               trace back to what was specifically said in that room.
#   Option D  — "I don't know why I came." (always)
#
#   Effective visible options per playthrough: 3–4.
#
# Second beat available on Options A and B.

label day2_interstitial_care:

    $ day2_care_approach = ""
    $ day2_care_second = ""

    scene bg_supply_room
    with dissolve

    stop ambience fadeout 1.0
    play ambience "audio/institutional_room_tone.ogg" fadein 2.0

    n "Midday. The infirmary supply hall. Crates stacked by the counter, inventory running three pages. Iria was at the far end checking items off a list."

    show jack guarded at left
    with dissolve

    n "She heard him before she turned."

    show iria controlled_distance at right
    with dissolve

    i "Jack."

    j "Rodriguez."

    n "She looked at him, her expression unreadable."

    i "You need something?"

    menu:

        # ── Option A: Thin. Always available. ──
        # Performed care. She reads it as such.
        # order: reads as penance — trust flat, warmth more negative.
        # other: small trust; she didn't dismiss it entirely, but it wasn't enough.

        "\"Wanted to see how you were doing.\"":
            $ day2_care_approach = "check_in"
            j "Wanted to see how you were doing."
            pause 0.5
            i "I'm fine."
            j "Okay."
            pause 0.8
            i "Is that it?"
            j "Yes."
            n "She held his gaze a moment."
            i "I'll let you know if that changes."
            n "She went back to the list."
            if rupture_tone == "order":
                $ adjust_relationship_axes("iria", warmth=-0.02)
            else:
                $ adjust_relationship_axes("iria", trust=0.02, warmth=-0.01)

            n "He was almost at the corridor."
            menu:
                "Leave it there.":
                    $ day2_care_second = "leave"
                    n "He kept walking."
                "\"I know that was not enough.\"":
                    $ day2_care_second = "not_enough"
                    j "I know that was not enough."
                    n "She did not turn."
                    pause 1.0
                    i "No."
                    n "He left."
                    if rupture_tone == "order":
                        $ adjust_relationship_axes("iria", shared_reality=0.01)
                    else:
                        $ adjust_relationship_axes("iria", shared_reality=0.03)

        # ── Option B: Practical cover. Always available. ──
        # Care dressed as information. She knows. Takes the info anyway.
        # Bringing accurate information is a deed, not words — earns shared_reality.
        # order: trust gain smaller; warmth on second beat not available yet.
        # other: standard gain.

        "\"Got an update on the search. Thought you should know.\"":
            $ day2_care_approach = "search_update"
            j "Got an update on the search. Thought you should know."
            show iria neutral at right
            i "What update."
            j "Recovery shifted the route parameters. Expanded the sweep east of marker nine."
            i "When."
            j "This morning. After the briefing files came through."
            n "She wrote something on the inventory sheet. Not looking at him."
            i "Is there a reason you're telling me?"
            pause 0.5
            j "I thought you'd want to know first."
            n "She was quiet a moment."
            i "Thank you."
            if rupture_tone == "order":
                $ adjust_relationship_axes("iria", trust=0.02, motive_intelligibility=0.03, shared_reality=0.01)
            else:
                $ adjust_relationship_axes("iria", trust=0.04, motive_intelligibility=0.03, shared_reality=0.02)

            n "He nodded and started for the door."
            menu:
                "Leave it there.":
                    $ day2_care_second = "leave"
                    n "He kept going."
                "\"That is not the only reason I came.\"":
                    $ day2_care_second = "not_only_reason"
                    j "That is not the only reason I came."
                    n "She looked up from the sheet."
                    pause 0.8
                    i "I know."
                    pause 0.5
                    i "Go finish the statement, Jack."
                    n "He left."
                    if rupture_tone == "order":
                        $ adjust_relationship_axes("iria", motive_intelligibility=0.03)
                    else:
                        $ adjust_relationship_axes("iria", motive_intelligibility=0.04, warmth=0.02)

        # ── Option C: Briefing-specific. One of these gates in. ──
        # Each label references what Jack actually said in that room.
        # Iria's response traces the specific language back.
        # rupture_tone is the primary modifier: order path suppresses or removes trust gains.

        # contained: Jack said "her reason was real. Her decision was still wrong."
        # He publicly separated them, with a recorder running.
        # order: partial acknowledgment earns shared_reality only — no trust.
        # other: full adjustment.
        "\"Your reason was real. I shouldn't have put 'wrong' on it in that room.\"" if day1_briefing_describe_choice == "contained":
            $ day2_care_approach = "contained_walkback"
            j "Your reason was real. I shouldn't have put 'wrong' on it in that room."
            n "She set down the pen."
            if rupture_tone == "order":
                show iria cold at right
                i "\"Her reason.\" \"Her decision.\" You separated them."
                j "Yes."
                i "You said it to a room with a recorder running."
                pause 0.5
                j "I know."
                i "Knowing doesn't take it back."
                n "She picked the pen up again."
                $ adjust_relationship_axes("iria", shared_reality=0.03)
            else:
                show iria controlled_distance at right
                i "You said \"her reason was real.\""
                j "It was."
                i "And that the decision was still wrong."
                pause 0.5
                j "I said that too."
                i "Do you know the expression \'having your cake and eating it too?\'"
                pause 0.5
                n "She went back to the list."
                $ adjust_relationship_axes("iria", trust=0.04, shared_reality=0.06, motive_intelligibility=0.03)

        # factual: Jack called it a "priorities disagreement" — clinical, erasing.
        # procedural: Jack listed terrain/conditions/injured and left Iria out entirely.
        # order + factual: shared_reality only — she echoes the word back, acknowledgment not credit.
        # order + procedural: motive_intelligibility + shared_reality — "too late for the record."
        # other: trust unlocked; she sees he heard himself.
        "\"I heard how that sounded. In that room.\"" if day1_briefing_describe_choice in ("factual", "procedural"):
            $ day2_care_approach = "heard_framing"
            j "I heard how that sounded. In that room."
            n "She looked at him."
            if day1_briefing_describe_choice == "factual":
                i "\"Priorities.\""
                pause 0.5
                j "I know."
                pause 0.5
                n "She turned back to the list."
                if rupture_tone == "order":
                    $ adjust_relationship_axes("iria", shared_reality=0.02)
                else:
                    $ adjust_relationship_axes("iria", trust=0.03, shared_reality=0.04)
            else:
                i "Visibility. Terrain. Injured students."
                j "Yes."
                i "You know what you left out."
                pause 0.8
                j "Mira. And you."
                n "She held his gaze."
                i "Say that again."
                j "I left out Mira and you."
                n "She looked away."
                i "Too late for the record. But all right."
                if rupture_tone == "order":
                    $ adjust_relationship_axes("iria", motive_intelligibility=0.03, shared_reality=0.03)
                else:
                    $ adjust_relationship_axes("iria", trust=0.04, shared_reality=0.05, motive_intelligibility=0.04)

        # generous: Jack framed her charitably in the room. He still thinks the hold was right.
        # "You can mean both. That's the part that's hard to work with."
        # order: sincerity harder to credit — crash-night memory colors the briefing.
        # other: she takes the complexity at face value.
        "\"I meant what I said in there.\"" if day1_briefing_describe_choice == "generous":
            $ day2_care_approach = "generous_meant"
            j "I meant what I said in there."
            n "She put down the pen."
            i "Which part."
            j "That your reason was real. That you weren't wrong to think time mattered."
            n "She looked at him a moment."
            pause 0.5
            i "And you still think the hold was right."
            j "..."
            i "You can mean both."
            n "She picked the pen back up."
            i "That's the part that's hard to work with."
            if rupture_tone == "order":
                $ adjust_relationship_axes("iria", motive_intelligibility=0.02, shared_reality=0.02)
            else:
                $ adjust_relationship_axes("iria", motive_intelligibility=0.05, shared_reality=0.04)

        # defer: Jack stepped back and gave Iria the floor. She noticed.
        # order: deference in a formal room doesn't repair breach aggression.
        #   boundary_respect removed — the crash was the boundary event, not the briefing.
        # other: small across-the-board gain.
        "\"I should have spoken up.\"" if day1_briefing_describe_choice == "defer":
            $ day2_care_approach = "defer_spoke"
            j "I should have spoken up."
            n "She looked at him."
            pause 0.5
            i "Yes."
            pause 0.8
            j "I didn't know how to say it."
            i "That's new."
            pause 0.5
            n "She turned back to the list."
            if rupture_tone == "order":
                $ adjust_relationship_axes("iria", motive_intelligibility=0.02)
            else:
                $ adjust_relationship_axes("iria", trust=0.02, boundary_respect=0.02, motive_intelligibility=0.03)

        # shared_split: Jack said "two emergencies, two decisions."
        # "Yes": she accepts the clarification.
        # "Partly": Jack quotes her own words back — shows he retained what she said.
        # order modifier applies to both sub-options.
        "\"Two decisions. That is what I meant in there.\"" if day1_briefing_describe_choice == "shared_split":
            $ day2_care_approach = "shared_split"
            j "Two decisions. That is what I meant in there."
            n "She looked up."
            i "I know what you meant."
            pause 0.5
            i "That's not how it felt."
            pause 0.5
            j "I know."
            pause 0.5
            i "Is that what you came to say?"
            menu:
                "\"Yes.\"":
                    $ day2_care_second = "yes"
                    j "Yes."
                    n "She held his gaze a moment."
                    i "Okay."
                    n "She went back to the list."
                    if rupture_tone == "order":
                        $ adjust_relationship_axes("iria", shared_reality=0.01)
                    else:
                        $ adjust_relationship_axes("iria", shared_reality=0.03, trust=0.02)
                "\"Partly.\"":
                    $ day2_care_second = "partly"
                    j "Partly."
                    pause 0.5
                    i "Then say the other part."
                    pause 0.5
                    j "Every minute we sat there was a minute she was alone in a storm."
                    n "A long pause."
                    n "She went back to the list without answering."
                    if rupture_tone == "order":
                        $ adjust_relationship_axes("iria", trust=0.02, shared_reality=0.03, motive_intelligibility=0.03)
                    else:
                        $ adjust_relationship_axes("iria", trust=0.04, shared_reality=0.05, motive_intelligibility=0.05)

        "\"I forgive you.\"":
            $ day2_care_approach = "forgive"
            j "I just wanted you to know that I forgive you."
            pause 2.0
            n "The temperature in the room seemed to drop by a few degrees."
            i "Jack. Get the fuck out of this room. Right now."
            n "There was a barely controlled rage in her voice."
            n "Jack opened his mouth to speak, but closed it again, thinking better of it."
            n "He left before she could say another word."
            # "I forgive you" is impression management, not care — it presumes she did
            # something wrong that requires his dispensation. Direct delivery makes it
            # worse than the indirect Eli path (boundary -0.03w/-0.02br/-0.02t).
            # order: confirms her read of the crash as Jack asserting authority — she
            # hears "you violated my command; I absolve you." Maximally enraging.
            if rupture_tone == "order":
                $ adjust_relationship_axes("iria", trust=-0.07, warmth=-0.07, boundary_respect=-0.05, motive_intelligibility=-0.03, shared_reality=-0.06)
            else:
                $ adjust_relationship_axes("iria", trust=-0.05, warmth=-0.06, boundary_respect=-0.04, motive_intelligibility=-0.02, shared_reality=-0.04)


        # ── Option D: Honest. Always available. ──
        # Iria names Jack's motive; he confirms it. That mutual naming is a shared_reality event.
        # Honesty earns across all contexts because she values truth over performance.
        # order: smaller gains — the door stays open but doesn't open.
        # other: larger; the disarmament lands more fully.

        "\"I don't know why I came.\"":
            $ day2_care_approach = "honest"
            j "I don't know why I came."
            n "She looked at him a long moment."
            i "Yes you do."
            j "..."
            i "You wanted to see if I'd tell you it's all right."
            pause 0.5
            j "Maybe."
            i "It's not. You already knew that."
            n "She went back to the list."
            i "Go or don't. Just don't bother me, I'm working."
            n "Jack stood there another beat, then left."
            n "She did not call him back."
            if rupture_tone == "order":
                $ adjust_relationship_axes("iria", trust=0.02, motive_intelligibility=0.03, shared_reality=0.01)
            else:
                $ adjust_relationship_axes("iria", trust=0.05, motive_intelligibility=0.05, shared_reality=0.02)
    hide iria
    with dissolve

    return


# -------------------------------------------------------
# BOUNDARY: Jack + Eli. Player-driven Q&A.
# -------------------------------------------------------
# Eli has no stake. He answers what he's asked, nothing more.
# The menu loops until the player is satisfied.
# Player can ask Eli to carry a message to Iria — the message
# is delivered in a brief cut, and how Iria reads it depends
# on rupture_tone (the lens she's been building since the crash).
#
# Sets: eli_message_choice ("understand" / "record" / "asked" / None)

label day2_interstitial_boundary:

    scene bg_infirmary_corridor
    with dissolve

    stop ambience fadeout 1.0
    play ambience "audio/institutional_room_tone.ogg" fadein 2.0

    n "Midday in the infirmary corridor. Students moving past with forms and field packs. The overflow cots were visible through the glass panel at the far end."

    show jack guarded at left
    with dissolve

    n "Eli Jaeger was at a wall bench with a water bottle and a printout he was not reading."

    show eli neutral at right
    with dissolve

    n "He saw Jack coming. Did not straighten, a glance the only evidence of recognition."

    j "Got a minute?"

    n "Eli shrugged."

    n "Jack sat down at the other end of the bench."

    $ eli_done = False
    $ eli_q_holding_up = False
    $ eli_q_was_wrong = False
    $ eli_q_night = False
    $ eli_q_message = False
    $ eli_message_choice = None
    $ eli_record_addendum = None

    while not eli_done:

        menu:

            "\"How is she holding up?\"" if not eli_q_holding_up:
                $ eli_q_holding_up = True
                j "How is she holding up?"
                n "Eli shrugged."
                pause 0.8

            "\"Was I wrong? The hold.\"" if not eli_q_was_wrong:
                $ eli_q_was_wrong = True
                j "Was I wrong? The hold."
                pause 0.5
                n "He held Jack's gaze."
                j "That's not an answer."
                n "Eli shrugged in response."

            "\"Did she say anything? About that night.\"" if not eli_q_night:
                $ eli_q_night = True
                j "Did she say anything? About that night."
                n "He shook his head."
                pause 0.5

            "Ask him to convey a message to Iria." if not eli_q_message:
                $ eli_q_message = True
                j "Can you convey a message to Rodriguez? From me."
                n "Eli tilted his head to the side."
                j "I take it that that is a yes?"
                n "Eli shrugged, and waited for Jack to continue."
                menu:
                    "\"Tell her I understand why she went.\"":
                        $ eli_message_choice = "understand"
                        j "Tell her I understand why she went."
                        pause 0.5
                        eli "Okay."
                    "\"Tell her I'm not blaming her for what she did.\"":
                        $ eli_message_choice = "record"
                        $ eli_record_addendum = None
                        j "Tell her I'm not blaming her for what she did."
                        n "Eli's stony expression did not change."
                        menu:
                            "\"And tell her I'm sorry.\"":
                                $ eli_record_addendum = "sorry"
                                j "And tell her I'm sorry."
                            "\"And tell her that I forgive her.\"":
                                $ eli_record_addendum = "forgive"
                                j "And tell her that I forgive her."
                            "\"And tell her that I'm not angry with her.\"":
                                $ eli_record_addendum = "not_angry"
                                j "And tell her that I'm not angry with her."
                            "\"And tell her that I wish she had stayed.\"":
                                $ eli_record_addendum = "wish_stayed"
                                j "And tell her that I wish she had stayed."
                        pause 0.5
                        n "Eli nodded without speaking."

            "That's all.":
                $ eli_done = True

    n "Jack stood."

    j "Thanks."

    n "Eli picked up the printout again and wordlessly went back to pretending to read it."

    hide jack
    with dissolve

    # Eli delivers the message off-screen.
    # Iria's read is filtered through rupture_tone and day1_briefing_describe_choice.
    # briefing tiers: erasure (procedural/factual) / mixed (contained) / supportive (generous/defer/shared_split)

    if eli_message_choice is not None:

        $ adjust_relationship_axes("iria", boundary_respect=0.03)

        if eli_message_choice == "understand":
            # "He understands why you went."
            # Credibility tested against the briefing — claim contradicts erasure; consistent with supportive.
            if rupture_tone == "order" and day1_briefing_describe_choice not in ("procedural", "factual"):
                $ adjust_relationship_axes("iria", motive_intelligibility=0.01)
            elif rupture_tone != "order":
                if day1_briefing_describe_choice == "contained":
                    $ adjust_relationship_axes("iria", motive_intelligibility=0.02)
                elif day1_briefing_describe_choice not in ("procedural", "factual"):
                    # supportive: generous/defer/shared_split
                    $ adjust_relationship_axes("iria", motive_intelligibility=0.04)
                # erasure (procedural/factual): inconsistency makes it flat

        elif eli_message_choice == "record":
            # "Not contesting what you did." + optional addendum.
            # "forgive" is always negative — presumes she did something wrong regardless of context.
            if eli_record_addendum == "forgive":
                if rupture_tone == "order":
                    $ adjust_relationship_axes("iria", warmth=-0.03, boundary_respect=-0.02, trust=-0.02)
                else:
                    $ adjust_relationship_axes("iria", warmth=-0.03, boundary_respect=-0.02, trust=-0.01)
            elif rupture_tone == "order":
                if eli_record_addendum == "sorry":
                    $ adjust_relationship_axes("iria", motive_intelligibility=0.01)
                # not_angry / wish_stayed / None: flat under order filter
            else:
                if eli_record_addendum == "sorry":
                    if day1_briefing_describe_choice in ("procedural", "factual"):
                        # apology surprising given briefing erasure — more meaningful
                        $ adjust_relationship_axes("iria", trust=0.01, motive_intelligibility=0.02)
                    else:
                        $ adjust_relationship_axes("iria", trust=0.02, motive_intelligibility=0.02)
                elif eli_record_addendum == "wish_stayed":
                    # honest: names what he felt. More meaningful after briefing erasure.
                    if day1_briefing_describe_choice in ("procedural", "factual"):
                        $ adjust_relationship_axes("iria", shared_reality=0.02)
                    else:
                        $ adjust_relationship_axes("iria", shared_reality=0.03, motive_intelligibility=0.02)
                elif eli_record_addendum is None:
                    if day1_briefing_describe_choice in ("procedural", "factual"):
                        $ adjust_relationship_axes("iria", trust=0.01, motive_intelligibility=0.01)
                    elif day1_briefing_describe_choice == "contained":
                        $ adjust_relationship_axes("iria", trust=0.02, motive_intelligibility=0.01)
                    else:
                        $ adjust_relationship_axes("iria", trust=0.03, motive_intelligibility=0.02)
                # not_angry: flat — self-focused; she didn't ask if he was angry

    return


# -------------------------------------------------------
# SILENCE: Player chose not to act.
# -------------------------------------------------------

label day2_interstitial_silence:

    return
