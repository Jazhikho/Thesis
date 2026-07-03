# Day 3 — Jack + Yuki. Evening.
# The hearing is tomorrow. Jack tells Yuki what he did on Day 2.
# Yuki reads the structural situation correctly but misreads Iria's threshold —
# tells Jack something situationally premature. She gets one read wrong. By design.

label day3_evening:

    scene bg_dorm
    with dissolve

    stop ambience fadeout 2.0
    stop music fadeout 2.0
    play ambience "audio/records_room_ambience.ogg" fadein 2.0
    play music "audio/midday_transition_music.ogg" fadein 2.0

    n "It was the third day since the crash."
    n "Jack was in his dorm room, playing cards against an imagined opponent in an attempt to distract himself."

    show jack tired at left
    with dissolve

    n "Right now, he was contemplating his next move, and had been for the last few minutes."
    n "A knock on the door granted him a reprieve."
    j "It's open."

    show yuki neutral at right
    with dissolve

    n "The door opened to admit Yuki."
    yuki "I brought tea."
    j "She comes bearing gifts. He welcomes the distraction, but it won't last long."
    n "Yuki rolled her eyes slightly at the impromptu haiku, but set the tea down and sat opposite him."
    yuki "I... yes, it's a pretext. I was just... hoping to check on you."

    show jack happy
    with dissolve

    n "Jack felt the corners of his mouth work muscles that had been tense for days."

    show jack neutral
    with dissolve

    n "The effort was tiring, and his face sagged back into tiredness."
    j "I'm fine, Yukes."
    yuki "You look fine."
    n "The tone hinted at sarcasm, though not unkindly."
    n "There was silence for a few minutes as Yuki served them both tea in ceremonial manner. The ancient ritual was soothing despite the mood. Jack's thoughts briefly drifted to wondering the source of the ritual, then remembered the distraction for what it was."
    n "Still, the ritual was soothing, and Jack felt more calm than he had in days."
    j "Thank you."
    n "Yuki smiled and nodded quietly, sipping her tea."
    n "A few more minutes of silence passed before Yuki spoke."
    yuki "I... understand that there's supposed to be a hearing tomorrow."
    n "A beat, and Jack sighed."
    j "Yukes, I know you're trying to be gentle. Just tell me what you want to say."

    show yuki annoyed
    with dissolve

    n "Yuki looked flustered, then gathered herself."

    show yuki neutral
    with dissolve

    yuki "They're calling off the search."

    pause 1.0

    yuki "They're going to keep the relay active for forty-eight hours in case... But the active sweep is done."

    pause 1.0

    menu:

        "\"When.\"":
            $ day3_search_response = "procedural"
            j "When."
            yuki "Around 1600 this afternoon. Order came through the main office."
            pause 0.5
            if day2_interstitial_choice == "truth":
                if truth_conclusion == "keep_looking":
                    j "She... she could still be out there..."
                    n "Just yesterday, he had seen a potential sign of life. And now..."
                elif truth_conclusion == "iria_was_right":
                    n "The news came like a gut punch."
                    n "Jack swore in Khukuvai, the language of his grandmother."
                else:
                    n "Jack closed his eyes and took a deep breath."
                    j "So that's it then."
            elif day2_interstitial_choice == "care":
                n "He thought back to yesterday's conversation with Iria."
                n "At the time, it had felt like his words might have made a difference. Jack wondered how Iria would react to this news."
            elif day2_interstitial_choice == "boundary":
                n "He thought back to the message he had tried to convey through Eli."
                n "At the time, it had felt like his words might have made a difference. Jack wondered how Iria would react to this news."
            else:
                n "Jack closed his eyes and took a deep breath."
                j "So that's it then."

        "\"No. They can't do that.\"":
            $ day3_search_response = "objection"
            j "No. They can't do that."
            n "Jack's voice was flat."
            yuki "... Jack..."
            pause 0.5
            if day2_interstitial_choice == "truth":
                if truth_conclusion == "keep_looking":
                    n "He had seen signs of life just yesterday. It was too soon to give up."
                elif truth_conclusion == "iria_was_right":
                    n "Jack felt an out of body moment, and suddenly felt as if he were watching himself telling Iria to stay."
                elif truth_conclusion == "hold_was_right":
                    n "The surge of emotion behind the objection surprised him. He had been right to keep everyone together, so why did he feel this way?"
                else:
                    n "It seemed to be a slap in the face, so soon after seeing a sign of life. He had reported that position, and now it was being discarded."
            elif day2_interstitial_choice in ("care", "boundary"):
                n "He had spent yesterday trying to do something. The search ending made the size of what he had tried feel small."
            else:
                n "He didn't say anything else. The outburst surprised him, and left him at a loss for words."

        "Say nothing.":
            $ day3_search_response = "shut_down"
            show jack shut_down at left
            n "He didn't say anything."
            pause 1.0
            yuki "Yeah."
            pause 0.5
            if day2_interstitial_choice == "truth":
                if truth_conclusion == "keep_looking":
                    n "He had said they needed to keep looking, and then let the  weather stop him."
                elif truth_conclusion == "iria_was_right":
                    n "Numbness set in."
                elif truth_conclusion == "hold_was_right":
                    n "There seemed to be no point in saying anything. He knew that this was a possible outcome. There wasn't anything that would have changed it."
                else:
                    n "The two sat in silence for a few minutes."

        "\"Does Iria know?\"":
            $ day3_search_response = "defers_to_iria"
            j "Does Iria know?"
            yuki "Yes. I was visiting Ginji... he's been working with the student recovery team. Iria was there too, when the notification came through I mean."
            j "Haganeshi. Of course she'd be there..."
            yuki "He's not a bad guy..."
            n "Jack waved it off. Ginji wasn't the point."
            j "How'd she take it?"
            yuki "She..."
            n "Yuki tried to find the right words."
            yuki "She's upset."
            j "I should go see her."
            yuki "I don't think that's a good idea right now."
            n "Jack read between the lines, and declined to push the issue."

    if day2_interstitial_choice == "truth":

        j "I went back out."
        yuki "To the crash site?"
        j "Raven had route data. He figured we might be able to find something."
        yuki "What did you find?"
        j "We found a flare, closer to marker seven than eight."
        yuki "Oh. That's why they changed the search order..."
        j "Yeah. And now they're calling it off."
        n "Yuki was quiet for a moment."
        yuki "Does she know you went?"
        n "Jack shrugged."
        pause 0.5
        yuki "She'll hear about it. Someone in records, Raven — it'll get back to her."
        j "Probably."

    elif day2_interstitial_choice == "care":

        j "I spoke with her yesterday."

        if day2_care_approach == "check_in":

            j "Asked how she was doing."
            yuki "And?"
            j "She said she was fine. I left."

            if day2_care_second == "not_enough":
                yuki "And?"
                j "Well, I told her on the way out that I knew that wasn't enough."
                show yuki annoyed
                with dissolve
                yuki "So eloquent."
                j "What was I supposed to say?"
                if rupture_tone == "order":
                    yuki "Showing up with nothing to say? You could have said SOMETHING."
                else:
                    show yuki neutral at right
                    with dissolve
                    n "Yuki sighed."
                    yuki "Well, it's not nothing."
            else:
                show yuki annoyed
                with dissolve
                yuki "Jack, I love you. But sometimes you are just so..."

        elif day2_care_approach == "search_update":

            j "Told her recovery shifted the sweep east of marker nine."
            yuki "And?"
            j "She asked why I was telling her."
            j "I said I thought she'd want to know first. She said thank you."
            if day2_care_second == "not_only_reason":
                j "On the way out I said that wasn't the only reason I came."
                yuki "What did she do?"
                j "Said she knew."
                yuki "Well... that's a good sign, right?"
                j "I think so."

        elif day2_care_approach == "contained_walkback":

            j "Told her her reason was real. That I shouldn't have put wrong on it in that room."

            if rupture_tone == "order":
                yuki "I don't think she believes you."
                j "I know."
            else:
                yuki "And?"
                j "I think she think's I'm not being sincere."

        elif day2_care_approach == "heard_framing":

            j "I apologized for my framing."

            if day1_briefing_describe_choice == "factual":
                yuki "Priorities."
                j "Yeah."
            else:
                yuki "And?"
                j "I think she accepted my apology? It was hard to tell."

        elif day2_care_approach == "generous_meant":

            j "Told her I meant what I said in the briefing. That her reason was real. That she wasn't wrong to think time mattered."
            yuki "And the hold."
            j "She said I still think it. I didn't answer."
            yuki "What did she say."
            j "That I can mean both. That that's the part that's hard to work with."

        elif day2_care_approach == "defer_spoke":

            j "Told her I should have spoken up in the briefing."
            yuki "After letting her carry the room."
            j "I said I didn't know how to say it. She said that was new."

            show yuki wrong at right

            if rupture_tone == "order":
                yuki "You gave an order at the breach and an apology in a hallway. Those aren't the same size."
                j "I know."
            else:
                yuki "She noticed you gave her the floor. She told you it was new. From her, that's a lot."
                j "Maybe."

        elif day2_care_approach == "shared_split":

            j "Told her two decisions was what I meant in the briefing."

            yuki "Did she accept that?"

            if day2_care_second == "partly":
                j "I said partly. She asked for the other part."
                j "I told her every minute we sat there was a minute Mira was alone in a storm."
                yuki "And?"
                j "She went back to the list without answering."
            else:
                j "She said that's not how it felt. I said I knew. She asked if that's what I came to say. I said yes."
                yuki "And?"
                j "She said okay and went back to the list."

            show yuki wrong at right

            yuki "You put the two decisions next to each other. She can do something with that."

            j "She didn't, though."
            yuki "Not yet."

        elif day2_care_approach == "forgive":

            j "I went to see her. Told her I forgave her."

            n "Yuki was quiet."

            pause 1.0

            show yuki concerned at right

            yuki "How did she take that."

            j "She asked me to leave."

            pause 0.5

            yuki "Yeah."

            n "She didn't try to dress it up. He was glad."
            show jack guarded at left

        elif day2_care_approach == "honest":

            j "Told her I didn't know why I came."

            yuki "That's honest."

            j "She said yes I did. That I wanted her to tell me it was all right."

            j "I said maybe. She said it wasn't, and I already knew that."

            yuki "Harsh."

            j "She told me to go or stay, but not to bother her. She was working."

            show yuki wrong at right

            yuki "She named it and you didn't deny it. That's more than you had yesterday."

            j "It didn't feel like that."

            yuki "No. I imagine it didn't."

        else:

            j "We talked. Briefly."

            yuki "About what?"

            j "The briefing. What I said in there."

            show yuki concerned at right

            yuki "And?"

            j "Not much else."

        show jack guarded at left

    elif day2_interstitial_choice == "boundary":

        if eli_message_choice == "understand":

            j "Talked to Eli Jaeger. Asked him to tell her I understand why she went."

            yuki "Eli. He's in her corridor group."

            j "Yes."

            n "Yuki was quiet for a moment."

            show yuki concerned at right

            yuki "That's generous. Given how it's read for you officially."

            j "It's accurate."

            yuki "I know. But you said it anyway."

            pause 0.5

            show yuki wrong at right
            yuki "She'll hear that differently than an apology. It's not asking for anything back."

            j "If it reaches her the way I said it."

            yuki "Eli's careful."
            show jack guarded at left

        elif eli_message_choice == "record":

            if eli_record_addendum == "sorry":

                j "Asked Eli to tell her I'm not blaming her for what she did. And that I'm sorry."

                n "Yuki looked at him."

                yuki "You sent an apology through Eli."

                j "Yes."

                show yuki wrong at right

                yuki "Through him is lower-stakes. She doesn't have to react in front of you."

                j "Or easier to set aside."

                yuki "Maybe. I don't think she will."
                show jack guarded at left

            elif eli_record_addendum == "forgive":

                j "Asked Eli to tell her I'm not blaming her for what she did. And that I forgive her."

                n "Yuki went still."

                show yuki concerned at right

                yuki "..."

                pause 1.0

                yuki "How did Eli take that?"

                j "He delivered it."

                yuki "Right."

                pause 0.5

                show yuki wrong at right
                yuki "It reached her. She has something concrete to react to now."

                j "That's one way to put it."

                n "Yuki didn't offer another."
                show jack guarded at left

            elif eli_record_addendum == "not_angry":

                j "Asked Eli to tell her I'm not blaming her for what she did. And that I'm not angry with her."

                show yuki concerned at right

                yuki "Not angry. That's specific."

                j "It's true."

                yuki "Yeah."

                pause 0.5

                show yuki wrong at right
                yuki "She didn't ask if you were angry. You said it anyway. I think she'll hear that."

                j "Maybe."
                show jack guarded at left

            elif eli_record_addendum == "wish_stayed":

                j "Asked Eli to tell her I'm not blaming her for what she did. And that I wish she had stayed."

                n "Yuki looked at her tea for a moment."

                show yuki concerned at right

                yuki "You told her you wish she had stayed."

                j "Yes."

                yuki "That's honest."

                j "Yes."

                pause 0.5

                show yuki wrong at right
                yuki "She'll know that cost you something. That matters."

                n "Jack didn't answer."
                show jack guarded at left

            else:

                j "Asked Eli to tell her I'm not blaming her for what she did."

                show yuki concerned at right

                yuki "Not blaming. That's quiet."

                j "It's accurate."

                show yuki wrong at right
                yuki "No case made. Just clearing it. That's different from saying nothing."

                j "If she heard it."

                yuki "She heard it."
                show jack guarded at left

        else:

            j "Sat with Eli Jaeger in the infirmary corridor."

            yuki "And?"

            j "Asked how she was holding up. Whether I was wrong about the hold. Whether she'd said anything about that night."

            yuki "Did you send a message?"

            j "No."

            pause 0.5

            j "He didn't have answers either. I left."

            show yuki concerned at right

            yuki "You showed up without asking him to carry anything."

            pause 0.5

            show yuki wrong at right

            yuki "That's restraint. She might read it as you not making her corridor group do your work."

            j "I wasn't sending a message."

            yuki "I know. It might still read as one."
            show jack guarded at left

    else:

        j "Stayed at the hangar. Finished the statement."

        yuki "You didn't go out."

        j "No."

        yuki "Not to the site. Not to her."

        j "Raven had things to say about marker eight. I had paperwork."

        pause 0.5

        yuki "Did you see her at all?"

        j "In passing."

        yuki "Did you say anything?"

        j "No."

        n "Yuki absorbed this."

        show yuki concerned at right

        pause 0.5

        show yuki wrong at right
        yuki "She might read the quiet as deliberate. Space is space."

        j "I wasn't giving her space. I was at a desk."

        yuki "She doesn't know that."
        show jack guarded at left

        j "Maybe."

        yuki "Maybe."

        n "She didn't push it."

    stop music fadeout 2.0
    show jack neutral at left
    show yuki neutral at right

    n "She was quiet for a moment. Then she took a thin binder out of her bag."

    yuki "The formal review is tomorrow morning."

    j "I know."

    yuki "Both of you. Co-respondents. Same room."

    n "He had known. He had been not-thinking about it all day."

    j "Who's presiding?"

    yuki "Vale. Route safety panel under him."

    pause 0.5

    yuki "Same as your preliminary. The Academy keeps a route incident in one set of hands."

    j "And Iria."

    yuki "And Iria."

    n "He picked up a card, then set it down."

    yuki "They'll have the incident report, the Day 1 briefing transcript, your statement and hers."

    j "I know."

    yuki "The question they're asking isn't who was right. It's whether the account is accurate and the sequence holds."

    pause 0.5

    j "What if it doesn't hold."

    yuki "Then you correct it in the room. There's also a pre-hearing amendment window — tonight, before tomorrow morning. If anything in your statement needs to change, that's the last window where it doesn't read as reactive."

    pause 0.5

    yuki "The safest position for your record is consistency."

    pause 0.5

    yuki "What you said on Day 1 is on transcript. If you say the same thing tomorrow, the panel has a clean account. They note it, they move on."

    j "And if I change it."

    yuki "Then they want to know why it changed. And the 'why' becomes what they're actually reviewing."

    if day1_briefing_describe_choice in ("procedural", "factual"):
        n "His Day 1 account had been clinical. Conditions, terrain, injured count. He had not named Iria specifically in it. If he named her now — her reasons, her read of the situation — the gap between the two accounts would be plain to anyone looking."
    elif day1_briefing_describe_choice == "contained":
        n "He had said her reason was real and her decision was still wrong. Amending that now wasn't walking it back — but it would look like it from certain angles."
    else:
        n "He had been careful in there. More generous than the minimum. That gave him a little room now. Not much, but some."

    pause 0.5

    yuki "Asuka thinks you should defend the hold. She told me to tell you."

    j "..."

    yuki "She's not wrong about the math."

    j "I know."

    pause 0.5

    yuki "They'll acknowledge the search suspension at the start. Relay's still running, but the active sweep is done. That's going to sit under everything anyone says in that room."

    n "Mira was still out there. The review would happen anyway."

    pause 0.5

    yuki "Can I ask you something?"

    j "Go ahead."

    yuki "Do you think you made the right call?"

    n "He had been thinking about it for three days."

    menu:

        "\"Yes.\"":
            $ day3_jack_self_assessment = "right"
            j "Yes."
            n "Yuki held it."
            yuki "Then say that. Clearly. Don't let the room make you soft on it."
            pause 0.5
            yuki "If you hedge tomorrow, the hedge is what they'll review."

        "\"No.\"":
            $ day3_jack_self_assessment = "wrong"
            j "No."
            n "Yuki was quiet a moment."
            yuki "Then say that. And be prepared for what it changes."
            pause 0.5
            yuki "Amending the record has a cost. Make sure what you're saying is true — not just easier to say in that room."

        "\"I don't know.\"":
            $ day3_jack_self_assessment = "uncertain"
            j "I don't know."
            n "She looked at the binder."
            yuki "That's a problem."
            pause 0.5
            yuki "Not because you shouldn't have doubts. Because you're walking in there tomorrow and they are going to pull on that thread."
            pause 0.5
            yuki "Get clear on something tonight. Even if what you're clear on is 'I don't know for certain.'"

    pause 0.5

    show yuki neutral at right

    yuki "Asuka would have held the cabin with you."

    j "I know."

    yuki "And she'd have hated herself for it. That's not the same as thinking you were wrong."

    pause 0.5

    n "He turned a card over. Put it back."

    yuki "I'm telling you to commit to something because you will not be able to stay in the middle of it in that room."

    pause 0.5

    show yuki concerned at right

    yuki "I was with Ginji when the suspension order came through. Iria was there."

    if day3_search_response == "defers_to_iria":
        j "You said."
    else:
        j "How was she?"

    yuki "She didn't say anything. She checked the relay schedule and went back to work."

    pause 0.5

    yuki "I don't know her the way Ginji does. I'm not going to pretend I know what's going on in her head."

    n "She stopped. Then said it anyway."

    yuki "I think you might have been right to hold the cabin."

    pause 0.5

    yuki "I haven't told her that."

    j "She'd want to know."

    yuki "Maybe. Not from me. Not this week."

    pause 1.0

    yuki "I want this to go okay for you. Not for the Academy. For you."

    j "Yeah."

    pause 0.5
    yuki "And for her."

    n "He didn't answer that."

    show yuki neutral at right

    menu:

        "\"Get the record right. Whatever that costs.\"":
            $ day4_hearing_approach = "disclosure"
            j "Get the record right. Whatever that costs."
            n "Yuki looked at him."
            yuki "Then know what you're trading."
            pause 0.5
            yuki "Go in and say the accurate thing. Even the parts that don't help you."
            j "Yes."

        "\"Protect what I can without lying.\"":
            $ day4_hearing_approach = "protective"
            j "Protect what I can without lying."
            n "Yuki was quiet a beat."
            yuki "There's not a lot of room in there."
            j "I know."
            pause 0.5
            yuki "Know the line before you're in the room."

        "\"Say what's required. Nothing more.\"":
            $ day4_hearing_approach = "minimum"
            j "Say what's required. Nothing more."
            n "Yuki looked at the wall."
            yuki "That's a strategy."
            j "Yes."
            pause 0.5
            yuki "Don't let it show."

        "\"I don't know yet.\"":
            $ day4_hearing_approach = "uncertain"
            j "I don't know yet."
            n "Yuki didn't try to talk him out of it."
            pause 0.5
            yuki "Get some sleep. You might know in the morning."

    yuki "Don't rehearse. It never sounds the way you think it will."

    hide yuki
    with dissolve

    n "The cards were still on the table, mid-game."
    n "The tea had gone cold."
    n "Tomorrow."

    return
