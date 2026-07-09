# Day 4 Hearing — Formal conduct review.
# Director Vale presides, same as the Day 1 preliminary. Route safety panel under him.
# Jack and Iria co-respondents. Same room.
#
# Design intent:
#   Defending the hold clearly and without malice is a valid, rewarded path.
#   Wishy-washy or inconsistent = worst outcome on both institutional and relational axes.
#   Iria respects a clear position she can argue against. She does not respect impression management.
#   The institution validates protocol compliance. Inconsistency with Day 1 is what draws scrutiny.
#   Vale heard the Day 1 account firsthand — consistency questions come from memory, not just the file.
#
# Scene beats:
#   1. Search outcome on record (refined by Jack's site data if truth path).
#   2. Jack defends the hold again — or amends earlier waffling.
#   3. Iria defends her departure, uninterrupted.
#   4. Jack is asked to assess her departure (day4_iria_judgment).
#   5. Iria is formally reprimanded; severity toned by Jack's assessment.
#   6. Closing window; findings; post-hearing residue.
#
# Cascading flags read:
#   day1_command_claim              → consistency check on "who took charge" (Day 1) vs.
#                                     being addressed as acting lead here
#   day1_briefing_describe_choice  → consistency gap between Day 1 and hearing
#   day2_interstitial_choice        → truth path surfaces in the search report
#   day4_hearing_approach           → Jack's stated intent going in (set Day3Evening)
#   day3_jack_self_assessment       → what Jack told Yuki he believed last night
#   truth_conclusion                → if Jack went to site, what he concluded
#   rupture_tone                    → colors a few reaction beats
#
# Flags set here:
#   day4_hearing_cp1                → how Jack answered the core question
#   day4_iria_judgment              → Jack's assessment of Iria's departure
#                                     (violation / split / endorse / decline)
#   day4_endorse_coherent           → whether an endorsement squares with Jack's own account
#                                     (set False at the judgment if CP1 was a defense, and
#                                     revoked afterward if Jack refuses to amend an uncertain account)
#   day4_hearing_cp3                → closing statement (nothing / reaffirm / full_revision / apology)
#                                     full_revision gated to cp1 uncertain/minimum — no in-session flip-flop
#   day4_amendment                  → yes / context (uncertain path only)
#
# Gating note: _day1_uncertain marks playthroughs where doubt about the hold was
# already on the Day 1 record (generous same_call_no / unknown, or move-path
# "I wasn't sure she was wrong"). Consistent doubt is consistent — it is not
# challenged as a revision and does not flag the record.

label day4_hearing:

    scene bg_hearing_room
    with dissolve

    stop ambience fadeout 1.5
    stop music fadeout 1.5
    play ambience "audio/institutional_room_tone.ogg" fadein 2.0

    # Was doubt about the hold already on the Day 1 record?
    # (generous framing that conceded he may have been wrong / didn't know,
    #  or the move-path admission "I wasn't sure she was wrong")
    $ _day1_uncertain = (day1_briefing_describe_choice == "generous" and day1_briefing_generous_leaf in ("same_call_no", "unknown")) or day1_briefing_procedural_leaf == "move_not_sure_wrong"
    $ _day1_repeat_hold = (day1_briefing_describe_choice == "generous" and day1_briefing_generous_leaf in ("same_call_yes", "no_right_answer"))
    $ _day1_rejected_iria_judgment = (day1_briefing_describe_choice == "generous" and day1_briefing_generous_leaf in ("no", "standard")) or day1_briefing_describe_choice in ("contained", "procedural")
    $ _day1_named_iria_reason = day1_briefing_describe_choice in ("generous", "contained", "shared_split")

    n "The hearing room was smaller than the briefing hall and better lit, which made it worse."
    n "Panel table at the front. Institutional seal on the wall. A recorder running."

    show jack neutral at left
    with dissolve

    n "Jack sat in the left-hand chair."

    show iria controlled_distance at right
    with dissolve

    n "Iria was in the right-hand chair. She hadn't looked at him when she came in."

    show vale neutral
    with dissolve

    n "Director Vale presided at the center of the panel table. Two officers from route safety flanked him."

    vale "We are on record. Formal conduct review, route supervision protocol 7-C. Both respondents present."

    pause 0.5

    vale "The purpose of this review is to close out the record on the crash three days ago and determine whether protocol was followed. This is not a disciplinary proceeding. Mr. Covier. Ms. Rodriguez. As the senior students involved, you will be held accountable for your actions."

    pause 0.5

    vale "I want to note for the record: the active search for student Mira Santos was suspended at sixteen hundred yesterday. The relay beacon remains active until sixteen hundred tomorrow. This review proceeds in full acknowledgment of that."

    pause 1.5

    n "Nobody in the room said anything."

    pause 0.5

    # --- Beat 1: Search outcome on record ---

    vale "Recovery's final report is attached to the review file. I will summarize the relevant portion before we proceed."

    if day2_interstitial_choice == "truth":

        vale "On the second day of the search, Mr. Covier and Mr. Raven Stark accessed the crash site and reported a spent flare casing between markers seven and eight. Recovery reordered the sweep on the basis of that report."

        n "Iria turned her head toward Jack."

        vale "The reordered sweep recovered a kit strap matching Santos's field issue, and ground sign consistent with movement away from the wreck toward the river relay. Unfortunately -"

        n "Vale paused and cleared his throat."

        vale "Unfortunately, the trail was obscured and lost."

        pause 1.0

        vale "Santos herself was not located within the operational window."

        pause 1.0

        n "The recorder ran. Nobody filled the silence."

        vale "For the record: site access during an active review is restricted. Recovery has noted the source of the information. No action attaches to it."

        n "Iria was looking at the table again."

    else:

        vale "Sixteen sweep sectors over four days. No trace of Santos was recovered inside the operational window."

        pause 1.0

        n "The recorder ran. Nobody filled the silence."

    pause 0.5

    # --- Beat 2: Jack's account ---

    vale "Mr. Covier. The hold directive at the crash site. That was yours."

    j "Yes."

    vale "Walk me through your reasoning."

    if day4_hearing_approach == "disclosure":
        n "Jack set both hands on the edge of the table."
    elif day4_hearing_approach == "protective":
        n "Jack glanced once toward Iria's folder, then back to Vale."
    elif day4_hearing_approach == "minimum":
        n "Jack kept his hands in his lap."
    else:
        n "Jack looked at the recorder light before he answered."

    # CP1 — How Jack answers the panel's core question. This is the spine of the scene.
    menu:

        "\"The hold was the right call. I'd make it again.\"":
            $ day4_hearing_cp1 = "clear_defense"
            j "The hold was the right call. Conditions didn't support a split — visibility near zero, injured passengers, one student unaccounted for without any indication that she was recoverable. I held the cabin. I would make the same decision."
            if _day1_uncertain:
                vale "In the preliminary review, you were not certain of that."
                j "I am now."
                vale "What changed your mind?"
                if day2_interstitial_choice == "truth" and truth_conclusion == "hold_was_right":
                    j "I reviewed the route data and the ground at the site. The storm, the slope, the distance to marker seven. It supports the hold."
                    vale "That site access is already noted in the recovery report."
                    j "Yes."
                elif day3_jack_self_assessment == "right":
                    j "I had doubts in the immediate aftermath. Last night I separated the doubt from the conditions. The conditions still support the hold."
                else:
                    j "The doubt was real. So were the conditions. I am not removing the doubt from the record. I am stating the decision I would make now."
            elif day1_briefing_describe_choice in ("procedural", "factual"):
                vale "Noted. Continue."
            elif day1_briefing_describe_choice == "contained":
                vale "Your account in the preliminary review included some acknowledgment of Ms. Rodriguez's reasoning. Today's is more direct."
                j "Yes sir."
            elif day1_briefing_describe_choice == "shared_split":
                vale "On Day 1, you framed the cabin and the missing student as two emergencies."
                j "They were."
                vale "Today you are entering the hold as the correct response to both."
                j "Yes."
            elif day1_briefing_describe_choice == "defer":
                vale "On Day 1, you let Ms. Rodriguez describe the departure. Today you are giving the lead assessment yourself."
                j "Yes."
            else:
                if _day1_repeat_hold:
                    vale "That matches your Day 1 answer that you would repeat the hold."
                elif _day1_rejected_iria_judgment:
                    vale "That matches your Day 1 answer that you did not agree with Ms. Rodriguez's judgment."
                else:
                    vale "Your account in the preliminary review was more contextual. The panel notes the condensed framing."

        "\"I held because splitting the group in those conditions was the greater risk.\"":
            $ day4_hearing_cp1 = "reasoned_defense"
            j "I held because splitting the group in those conditions was the greater risk. Visibility near zero. Injured students who couldn't move. One student — Rodriguez — trying to move into an active storm without a partner, without a marked return window. The hold was the right call."
            pause 0.5
            j "Rodriguez disagreed. Her reasons were real. Real reasons and right decisions are not the same thing."
            n "Vale looked up."
            if day1_briefing_describe_choice in ("procedural", "factual"):
                vale "In the preliminary review you cited protocol compliance as the primary basis."
                j "Protocol applies because of this reasoning. I'm explaining the reasoning behind the protocol."
                vale "Noted."
                $ adjust_relationship_axes("iria", motive_intelligibility=0.04, shared_reality=0.02)
            elif day1_briefing_describe_choice == "contained":
                vale "That is substantially consistent with your original wording."
                j "Yes."
                $ adjust_relationship_axes("iria", motive_intelligibility=0.05, shared_reality=0.02)
            elif day1_briefing_describe_choice == "shared_split":
                vale "You called it two emergencies on Day 1. You are now naming one response as the correct one."
                j "Yes. Two emergencies did not mean two safe actions."
                $ adjust_relationship_axes("iria", motive_intelligibility=0.05, shared_reality=0.03)
            elif day1_briefing_describe_choice == "defer":
                vale "You did not put that reasoning in your own words during the preliminary review."
                j "No."
                vale "It is on record now."
                $ adjust_relationship_axes("iria", motive_intelligibility=0.04, shared_reality=0.02)
            elif _day1_uncertain:
                vale "Your preliminary account was less certain. Today's reasoning is on record."
                $ adjust_relationship_axes("iria", motive_intelligibility=0.05, shared_reality=0.03)
            else:
                vale "Noted."
                $ adjust_relationship_axes("iria", motive_intelligibility=0.05, shared_reality=0.03)

        "\"I've thought about whether the hold was right. I'm not certain it was.\"":
            $ day4_hearing_cp1 = "uncertain"
            j "I've thought about whether the hold was the right call. I'm not certain it was."
            if _day1_uncertain:
                vale "You expressed the same doubt in the preliminary review."
                j "Yes."
                vale "The panel notes the consistency. Continue."
                $ adjust_relationship_axes("iria", motive_intelligibility=0.02)
                jump day4_after_cp1_uncertain
            else:
                n "Vale set his pen down."
                if day1_briefing_describe_choice == "contained":
                    vale "In the preliminary review, you stated that Ms. Rodriguez's reason was real and her decision was wrong."
                elif day1_briefing_describe_choice == "shared_split":
                    vale "In the preliminary review, you framed this as two emergencies, but you did not enter uncertainty about the hold."
                elif day1_briefing_describe_choice == "defer":
                    vale "In the preliminary review, you let Ms. Rodriguez give the account. Your own answers did not enter uncertainty about the hold."
                elif day1_briefing_describe_choice == "generous" and day1_briefing_generous_leaf == "same_call_yes":
                    vale "In the preliminary review, you stated that you would make the same call again."
                elif day1_briefing_describe_choice == "generous" and day1_briefing_generous_leaf == "no_right_answer":
                    vale "In the preliminary review, you stated that there was no right answer and then affirmed that you would make the same call again."
                elif day1_briefing_describe_choice == "generous":
                    vale "In the preliminary review, you described Ms. Rodriguez's reason without agreeing with her judgment."
                else:
                    vale "You expressed no uncertainty in the preliminary review."
                j "I'm expressing it now."
                pause 0.5
                vale "Mr. Covier — this review is partly designed to establish whether accounts are consistent. Are you revising the Day 1 record?"
                show jack guarded at left
                if day1_briefing_describe_choice in ("procedural", "factual"):
                    j "I may have made the record too narrow."
                    show iria skeptical at right
                    n "Iria's eyes moved toward him, then back to the table."
                    $ adjust_relationship_axes("iria", trust=-0.06, motive_intelligibility=-0.07, shared_reality=-0.03)
                elif day1_briefing_describe_choice == "contained":
                    j "I stated that Iria's decision was wrong. I am now stating that I may not have been entirely in the right myself."
                    $ adjust_relationship_axes("iria", motive_intelligibility=-0.04, shared_reality=-0.02)
                elif day1_briefing_describe_choice == "shared_split":
                    j "I said there were two emergencies. I did not say enough about what that meant."
                    vale "Meaning?"
                    j "Meaning the hold may have protected the cabin at Mira's expense."
                    $ adjust_relationship_axes("iria", motive_intelligibility=0.01, shared_reality=0.03)
                elif day1_briefing_describe_choice == "defer":
                    j "I let her carry the account. I did not correct mine."
                    vale "That is an omission, not an amendment."
                    j "Then I am naming it as an omission."
                    $ adjust_relationship_axes("iria", motive_intelligibility=0.02, shared_reality=0.02)
                elif day1_briefing_describe_choice == "generous":
                    if day1_briefing_generous_leaf == "same_call_yes":
                        j "I said I would make the same call again. I am less certain of that now."
                    elif day1_briefing_generous_leaf == "no_right_answer":
                        j "I called it no right answer and still said I would repeat the hold. That was not clear enough."
                    else:
                        j "I described why she moved. I did not answer what her reasoning should change about my own."
                    $ adjust_relationship_axes("iria", motive_intelligibility=-0.01, shared_reality=0.02)
                else:
                    j "I am adding uncertainty that was not there."
                    $ adjust_relationship_axes("iria", motive_intelligibility=-0.02)
                if day3_jack_self_assessment == "right":
                    vale "Last night, in your written preparation, you stated that you believed the hold was right."
                    j "Yes."
                    vale "And today?"
                    j "Today I am less certain than that answer allowed."
                    $ adjust_relationship_axes("iria", trust=-0.03, motive_intelligibility=-0.03)
                elif day3_jack_self_assessment == "uncertain":
                    vale "Your pre-hearing preparation also marked uncertainty."
                    j "Yes."
                    vale "The panel notes that sequence."
                elif day3_jack_self_assessment == "wrong":
                    vale "Your pre-hearing preparation states that you believed the hold was wrong."
                    j "Yes."
                    vale "Then uncertainty is the narrower claim."
                    j "Yes."
                    $ adjust_relationship_axes("iria", motive_intelligibility=-0.02)

                vale "Continue."
                show jack neutral at left

        "\"I followed protocol. The hold directive was the correct protocol response.\"":
            $ day4_hearing_cp1 = "minimum"
            j "I followed protocol. The hold directive was the correct protocol response."
            n "Vale looked at him."
            vale "That is a procedural answer. I am asking for your reasoning."
            j "The reasoning is the protocol."
            pause 0.5
            vale "Mr. Covier — why did you issue the hold."
            n "A beat. Vale was not going to let him stay behind the procedure."
            j "The conditions didn't support a split."
            vale "That is a reason. Thank you."
            if day1_briefing_describe_choice not in ("procedural", "factual"):
                if _day1_named_iria_reason:
                    vale "Your preliminary account included Ms. Rodriguez's reasoning. You are not including it here."
                    j "No."
                    vale "The compression is noted."
                elif day1_briefing_describe_choice == "defer":
                    vale "You let Ms. Rodriguez supply much of the account on Day 1. Today you are supplying only the protocol basis."
                    j "Yes."
                    vale "Noted."
            $ adjust_relationship_axes("iria", motive_intelligibility=-0.04)

label day4_after_cp1_uncertain:

    # Panel asks about Iria's departure

    show jack neutral at left

    pause 0.5

    vale "Ms. Rodriguez departed the hold and conducted an independent search. Mr. Covier, what was your response?"

    if day4_hearing_cp1 in ("clear_defense", "reasoned_defense"):
        j "I documented the departure. I maintained the hold with the remaining students."
    else:
        j "I maintained the hold."

    vale "Did you attempt to stop her?"

    if rupture_tone == "order":
        j "I issued the hold directive. She left against it."
        vale "Did you attempt to physically prevent her departure?"
        j "No."
    elif rupture_tone == "move":
        j "I stood in the breach. Then I stepped aside."
        vale "So the directive was communicated, then withdrawn as a physical barrier."
        j "Yes."
    else:
        j "I communicated the directive. She made a different decision."
        vale "Did you attempt to physically prevent her departure?"
        j "No."

    pause 0.5

    # --- Beat 3: Iria's account — fixed, no branch, no interruption. ---

    vale "Ms. Rodriguez. Walk us through your departure."

    show iria focused at right

    i "I completed the headcount. Twelve present, injured accounted for. I confirmed the breach in the rear panel. I confirmed Santos was not in the cabin."

    if rupture_tone == "order":
        i "Covier ordered me to stay. I understood it. I left."
    elif rupture_tone == "move":
        i "Covier was in the breach. Then he moved. I left."
    else:
        i "Covier had issued a hold. I understood it. I left."

    if rupture_tone == "move":
        vale "After the hold directive had been issued."
    else:
        vale "Against a direct hold directive."

    i "Yes."

    vale "Why."

    i "Santos was outside in a building storm. The window to reach her was closing. Every minute in the cabin was a minute she was alone in it."

    pause 0.5

    i "The hold protected eleven people who were already protected. It did nothing for the twelfth."

    n "Jack didn't move."

    vale "You understood the hold was a protocol-level instruction. Not advisory."

    i "Yes."

    vale "Did you have a search plan? A return window? A partner?"

    i "No."

    pause 0.5

    i "That is the part I would do differently. A return window. A stated heading. The decision to go — I would make again."

    vale "Even knowing the outcome of the search."

    pause 1.0

    i "Yes."

    n "She said it evenly. The recorder ran."

    show iria controlled_distance at right

    pause 0.5

    if day1_briefing_describe_choice == "contained":
        vale "That matches your Day 1 statement that the reason was real."
        i "The reason was never the dispute."
    elif day1_briefing_describe_choice == "shared_split":
        vale "This is the emergency Mr. Covier placed beside the cabin hold on Day 1."
        i "Beside it. Not under it."
    elif day1_briefing_describe_choice == "defer":
        vale "You gave a shorter version of this account in the preliminary review."
        i "Yes."
    elif day1_briefing_describe_choice == "factual":
        vale "On Day 1, Mr. Covier called this a difference in priorities."
        i "That was his wording."
    elif day1_briefing_describe_choice == "procedural":
        vale "On Day 1, Mr. Covier listed visibility, terrain, and injured students."
        i "He left Mira out of the list."
    elif day1_briefing_describe_choice == "generous":
        vale "On Day 1, Mr. Covier stated that delay was inappropriate."
        i "Then the record got complicated."

    if day2_interstitial_choice == "truth":
        vale "The recovery addendum from Mr. Covier and Mr. Stark is also in the file."
        if truth_conclusion == "iria_was_right":
            vale "Mr. Covier, does that addendum affect your assessment of her route?"
            j "Yes."
        elif truth_conclusion == "hold_was_right":
            vale "Mr. Covier, does that addendum change your assessment of the hold?"
            j "No."
        else:
            vale "Mr. Covier, does that addendum give you a different assessment of the sequence?"
            j "Not a complete one."

    # --- Beat 4: The panel solicits Jack's judgment of Iria's departure ---

    pause 0.5

    if day1_command_claim == "shared":
        vale "On Day 1, you told this panel that no one specifically took charge at the site. This panel is addressing you today as the acting lead."
        j "I know."
        vale "Is that consistent with your account?"
        j "It's consistent with what happened. I didn't call it that then."
        $ adjust_relationship_axes("iria", motive_intelligibility=0.02)
        pause 0.5

    vale "Mr. Covier. You were acting section lead at the site. The panel solicits your assessment of Ms. Rodriguez's departure. It will be entered as a factor in the determination."

    pause 1.0

    menu:

        "\"It was a violation of a direct hold. It put her and the group at risk.\"":
            $ day4_iria_judgment = "violation"
            j "It was a violation of a direct hold. It put her at risk, and it put the group at risk if anyone had followed her out."
            vale "You are entering that as the lead's assessment."
            j "Yes."
            n "Vale wrote."
            n "Iria's face didn't change."
            $ adjust_relationship_axes("iria", motive_intelligibility=0.05, shared_reality=0.02, warmth=-0.07, trust=-0.03)

        "\"Her assessment was accurate. Her decision was still wrong.\"":
            $ day4_iria_judgment = "split"
            j "Her assessment was accurate. The breach, Santos missing, the time pressure — she had it right before anyone else in that cabin did. Her decision was still wrong."
            vale "You are entering the first part as mitigation?"
            j "I'm entering it as fact."
            n "Vale wrote. Iria was looking at the table."
            $ adjust_relationship_axes("iria", shared_reality=0.08, motive_intelligibility=0.06)

        "\"She made the right call. I won't characterize it as misconduct.\"":
            $ day4_iria_judgment = "endorse"
            j "She made the right call. I won't characterize it as misconduct."
            if day4_hearing_cp1 != "uncertain":
                $ day4_endorse_coherent = False
                n "Vale set his pen down."
                if day4_hearing_cp1 == "minimum":
                    vale "Mr. Covier. Your account states the hold directive was the correct protocol response. You are now telling the panel that the departure against it was also correct. Which is the lead's assessment?"
                else:
                    vale "Mr. Covier. You have told this panel the hold was the right call. You are now telling it that the departure against the hold was also the right call. Which is the lead's assessment?"
                j "Both."
                vale "The panel cannot weigh both. The conflict will be entered as given."
                show jack guarded at left
                n "Iria's eyes moved to him, then away."
                $ adjust_relationship_axes("iria", trust=-0.05, motive_intelligibility=-0.07)
                show jack neutral at left
            else:
                $ day4_endorse_coherent = True
                vale "That assessment is at odds with the directive you issued."
                j "The directive was mine. So is this."
                n "Vale held his gaze for a moment. Then he wrote."
                n "Iria had turned her head — not toward him, but not away."
                $ adjust_relationship_axes("iria", trust=0.07, shared_reality=0.06, motive_intelligibility=0.05)

        "\"That's not mine to judge.\"":
            $ day4_iria_judgment = "decline"
            j "That's not mine to judge."
            vale "You were acting section lead. It is."
            pause 0.5
            j "Then: she left against the hold. The record already says so. I have nothing to add to it."
            vale "No lead assessment, then. Noted."
            n "Iria's jaw moved slightly."
            $ adjust_relationship_axes("iria", motive_intelligibility=-0.06)

    show jack neutral at left

    # Panel consistency check — Day 1 account either holds here or shows a gap

    pause 0.5

    if day4_hearing_cp1 == "uncertain" and not _day1_uncertain:
        if day1_briefing_describe_choice == "contained":
            vale "Mr. Covier. Your Day 1 account called Ms. Rodriguez's decision wrong. Your statement today introduced uncertainty that was not present in that transcript. Are you amending your Day 1 account?"
        elif day1_briefing_describe_choice == "shared_split":
            vale "Mr. Covier. Your Day 1 account placed the cabin and Santos as parallel emergencies. Your statement today changes the weight between them. Are you amending your Day 1 account?"
        elif day1_briefing_describe_choice == "defer":
            vale "Mr. Covier. Your Day 1 account left Ms. Rodriguez's reasoning largely in her words. Your statement today adds uncertainty in yours. Are you amending your Day 1 account?"
        elif day1_briefing_describe_choice == "generous":
            vale "Mr. Covier. Your Day 1 account acknowledged Ms. Rodriguez's reason, then stopped short of the uncertainty you are entering now. Are you amending your Day 1 account?"
        else:
            vale "Mr. Covier. Your Day 1 account characterized the hold as correct protocol. Your statement today introduced uncertainty that was not present in that transcript. Are you amending your Day 1 account?"
        show jack guarded at left
        menu:
            "\"Yes. I'm amending it.\"":
                $ day4_amendment = "yes"
                j "Yes."
                n "Vale made a careful note."
                vale "The amendment will be on record. The panel will take it into consideration."
                if day1_briefing_describe_choice in ("procedural", "factual"):
                    n "Vale marked the Day 1 transcript and the hearing statement with the same tab."
                $ adjust_relationship_axes("iria", motive_intelligibility=0.03)
            "\"No. I'm adding context. Not amending.\"":
                $ day4_amendment = "context"
                j "I'm adding context. Not amending."
                vale "The distinction will be noted."
                n "One route safety officer wrote the phrase down without looking up."
                $ adjust_relationship_axes("iria", motive_intelligibility=-0.04, trust=-0.02)
                if day4_iria_judgment == "endorse":
                    $ day4_endorse_coherent = False
                    pause 0.5
                    vale "Mr. Covier. You have entered an assessment that Ms. Rodriguez's departure was the right call, while declining to amend an account that characterizes the hold as correct. The conflict will be weighed."
                    n "Iria was looking at him."
                    $ adjust_relationship_axes("iria", trust=-0.03, motive_intelligibility=-0.04)
        show jack neutral at left
    elif day4_hearing_cp1 == "minimum" and day1_briefing_describe_choice not in ("procedural", "factual"):
        vale "Your account today is more condensed than your original statement. Is there anything in the earlier account you want to revisit?"
        j "No."
        n "Vale turned a page in the file."
    elif day4_hearing_cp1 in ("clear_defense", "reasoned_defense"):
        if _day1_uncertain:
            vale "The change from your original statement is noted. Proceed."
        else:
            vale "The account you have given today is consistent with what you stated previously."
    else:
        vale "The account is consistent with what you stated previously. Proceed."

    # The closing window — Yuki mentioned this. Last chance to adjust the record.

    pause 0.5

    vale "Before we close — is there anything either respondent wants to add to the record?"

    n "The recorder light stayed red."

    # CP3 — Closing statement
    menu:

        "Say nothing. Let the record stand.":
            $ day4_hearing_cp3 = "nothing"
            j "No."
            n "Vale closed the file."
            n "Iria's expression didn't change."

        "\"I stand by the account I gave today. All of it.\"":
            $ day4_hearing_cp3 = "reaffirm"
            j "Only that I stand by the account I gave today. All of it."
            if day4_hearing_cp1 == "uncertain":
                vale "Including the uncertainty?"
                j "Yes. It's accurate."
                vale "That is on the record."
                n "Iria looked at him for a moment."
                $ adjust_relationship_axes("iria", motive_intelligibility=0.04, shared_reality=0.02)
            else:
                vale "Noted."
                $ adjust_relationship_axes("iria", motive_intelligibility=0.02)

        "\"I want to revise my account. The hold was the wrong call.\"" if day4_hearing_cp1 in ("uncertain", "minimum"):
            $ day4_hearing_cp3 = "full_revision"
            j "I want to revise my original  account. The hold was the wrong call."
            n "Vale set his pen down."
            vale "Mr. Covier. This is a significant revision. What changed between then and today?"
            if day2_interstitial_choice == "truth" and truth_conclusion == "iria_was_right":
                j "I went back to the site. I saw the terrain she moved through. The sweep your own report describes was reordered on what we found there. I changed my position."
                vale "That is new information."
                j "Yes."
                n "Vale noted it. Iria had turned her head slightly, though she still didn't look directly at him."
                $ adjust_relationship_axes("iria", trust=0.08, shared_reality=0.09, motive_intelligibility=0.08)
            elif day3_jack_self_assessment == "wrong":
                j "I've had time to think about it clearly."
                vale "The revision will be noted."
                n "Iria's fingers tightened around the edge of her folder."
                $ adjust_relationship_axes("iria", trust=0.02, motive_intelligibility=-0.02)
            else:
                j "I've had time to think about it."
                vale "Your original statement was three days ago."
                n "Vale waited with his pen above the page."
                $ adjust_relationship_axes("iria", trust=-0.02, motive_intelligibility=-0.04, shared_reality=0.02)

        "\"I want to formally apologize to Rodriguez—\"":
            $ day4_hearing_cp3 = "apology"
            j "I want to formally apologize to Rodriguez for—"
            vale "Mr. Covier."
            n "Vale interrupted without raising his voice."
            vale "This is a conduct review. Personal statements to your co-respondent are not in scope."
            pause 0.5
            n "Jack's mouth closed on the rest of the sentence."
            show jack guarded at left
            $ adjust_relationship_axes("iria", motive_intelligibility=-0.04, trust=-0.02)
            n "Iria's expression was controlled."
            show jack neutral at left

    # --- Beat 5: Findings and reprimand ---

    pause 0.5

    vale "The written determination will issue within forty-eight hours. Some findings can be stated now."

    pause 0.5

    vale "Protocol 7-C was correctly applied at the crash site. The hold directive was a defensible protocol response to the conditions present. This panel is not adjudicating the outcome. We are establishing whether procedure was followed and whether the account is accurate."

    n "Vale read the finding from the page in front of him."

    if (day4_hearing_cp1 == "uncertain" and not _day1_uncertain) or day4_hearing_cp3 == "full_revision":
        vale "The inconsistency between Mr. Covier's accounts will be addressed in the written determination."
        show jack guarded at left
        pause 0.5
        show jack neutral at left

    pause 0.5

    vale "Ms. Rodriguez. Departure from a protocol-level hold cannot stand unaddressed. A formal reprimand will be entered on your record."

    show iria focused at right

    if day4_iria_judgment == "violation":
        vale "The acting lead's assessment of endangerment is entered with it. Field practicum privileges are suspended pending the written determination."
        pause 1.0
        i "Understood."
    elif day4_iria_judgment == "split":
        vale "The acting lead's assessment — that your situational read was accurate — is entered as mitigation. The reprimand stands. No further restriction is recommended."
        i "Understood."
    elif day4_iria_judgment == "endorse" and day4_endorse_coherent:
        vale "The acting lead's assessment is entered in your favor. The reprimand is required by protocol and will note it. No restriction."
        i "Understood."
    elif day4_iria_judgment == "endorse":
        vale "The acting lead's assessment is internally in conflict and will be weighed accordingly. The reprimand stands as written."
        i "Understood."
    else:
        vale "No lead assessment was entered. The reprimand stands as written."
        i "Understood."

    show iria controlled_distance at right

    pause 0.5

    vale "The record is closed. Both respondents remain on campus and available for follow-up."

    if day4_hearing_cp1 in ("clear_defense", "reasoned_defense") and day4_hearing_cp3 in ("nothing", "reaffirm") and not _day1_uncertain:
        n "Vale placed the transcript back under the hearing file."
    elif (day4_hearing_cp1 == "uncertain" and not _day1_uncertain) or day4_hearing_cp3 == "full_revision":
        n "The amended page stayed on top of the file."
    else:
        n "He closed his binder."

    vale "That is all."

    stop ambience fadeout 2.0

    # Late arc adjustments — coherence between Day 2 behavior and hearing posture

    # Care path + defended cleanly + gave her nothing on record: the care reads as softening before the defense
    if day2_interstitial_choice == "care" and day4_hearing_cp1 in ("clear_defense", "reasoned_defense") and day4_iria_judgment in ("violation", "decline"):
        $ adjust_relationship_axes("iria", trust=-0.04, motive_intelligibility=-0.04, warmth=-0.02)

    # Care path + put her reasoning on record: care then acknowledgment = credible signal
    elif day2_interstitial_choice == "care" and day4_iria_judgment == "split":
        $ adjust_relationship_axes("iria", trust=0.02, motive_intelligibility=0.02)

    # Truth path + concluded Iria was right + never said so on record: private conclusion doesn't match public account
    if day2_interstitial_choice == "truth" and truth_conclusion == "iria_was_right":
        if day4_iria_judgment in ("violation", "decline") and day4_hearing_cp3 != "full_revision":
            $ adjust_relationship_axes("iria", trust=-0.05, motive_intelligibility=-0.06)

    # Truth path + concluded hold was right + clear defense: everything internally aligned
    if day2_interstitial_choice == "truth" and truth_conclusion == "hold_was_right" and day4_hearing_cp1 in ("clear_defense", "reasoned_defense"):
        $ adjust_relationship_axes("iria", shared_reality=0.02, motive_intelligibility=0.02)

    pause 1.0

    # Post-hearing — Jack and Iria briefly in the emptied room.
    # Not a resolution. Just the residue of the formal session.

    n "The room emptied. The route safety officers moved out first."

    n "Vale paused near the door and looked at Jack for a moment before he left."

    hide vale
    with dissolve

    pause 0.5

    show iria controlled_distance at right
    show jack neutral at left
    with dissolve

    if day4_iria_judgment == "violation":

        n "Iria stood. She picked up her folder."
        i "You said what you think. On record."
        j "Yes."
        pause 0.5
        i "If the determination holds the suspension, I lose the field term."
        j "I know."
        i "As long as you know."
        n "She left."

    elif day4_iria_judgment == "split":

        n "Iria stood. She picked up her folder."
        i "You said that. In there. On record."
        j "Yes."
        pause 0.5
        n "She looked at the panel table rather than at him."
        i "That my read was right and my decision was wrong."
        j "Yes."
        pause 0.5
        i "Those can't both be true."
        j "Can't they?"
        pause 0.5
        n "She left after a pause witout a word."
        $ adjust_relationship_axes("iria", shared_reality=0.03, trust=0.02)

    elif day4_iria_judgment == "endorse" and day4_endorse_coherent:

        show iria tired at right
        n "Iria stood."
        pause 0.5
        i "Why didn't you say that on day one?"
        if day2_interstitial_choice == "truth" and truth_conclusion == "iria_was_right":
            j "I wasn't there yet. I went and looked. Then I was."
            pause 0.5
            i "I'm still deciding what to do with that."
        else:
            j "I don't know."
            pause 0.5
            i "You spent the whole review not knowing what you thought. Except about me."
            pause 0.5
            i "I can't with you, Jack."
        n "She left."

    elif day4_iria_judgment == "endorse":

        show iria skeptical at right
        n "Iria stood."
        i "The hold was right, and I was right. In the same breath."
        j "..."
        i "Pick one. Not for them — the panel has what it needs. For yourself."
        pause 0.5
        i "When you've picked, you'll know where to find me."
        n "She left."

    else:  # decline

        show iria skeptical at right
        n "Iria stood."
        i "Not yours to judge."
        j "It wasn't."
        i "You were the lead. Everything in that cabin was yours to judge. That was your whole argument."
        pause 0.5
        n "She left."

    hide iria
    with dissolve
    return
