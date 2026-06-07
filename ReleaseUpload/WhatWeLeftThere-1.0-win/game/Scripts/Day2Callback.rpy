# Day 2 Callback — Jack + Raven. Route hangar, early morning.
# Raven has heard the general shape of what happened in the briefing.
# His read on Jack varies based on what Jack actually did in there.
# The choice at the end sets which interstitial path plays.
#
# TODO: bg_supply_room is a stand-in. A route hangar background is needed.
#
# Cascading flags read:
#   day1_briefing_describe_choice   → affects Raven's read of the briefing
#   day1_morning_jack_response_2    → affects Raven's opening observation
#   rupture_tone                    → affects Raven's read of what Iria heard

label day2_callback:

    scene bg_supply_room
    with dissolve

    play ambience "audio/hangar_exterior_ambience.ogg" fadein 2.0
    play music "audio/midday_transition_music.ogg" fadein 2.0

    n "Early morning in the route hangar. One skimmer sat open under maintenance light, side panel off. The concrete was still damp."

    show jack tired at left
    with dissolve

    n "Jack was at a workbench with a statement packet, a route map, and a cup of coffee he had not finished."

    show raven pragmatic at right
    with dissolve

    n "Raven came in through the side access door with a toolkit, saw Jack, and kept walking to the bench."

    raven "You look like you slept in a filing cabinet."

    j "Morning."

    raven "That bad, huh."

    n "He dropped the toolkit, glanced at the statement packet."

    raven "Heard the briefing was fun."

    j "It wasn't."

    raven "Yeah, that's what fun means when adults are involved."

    j "Raven."

    raven "I'm not here to make you feel better. I'm here because the skimmer needs its panel replaced and you're standing next to my wrench."

    n "He pulled the route map toward himself and looked over the corridor."

    # Raven's read varies based on what Jack did in the briefing.
    if day1_briefing_describe_choice == "generous":
        raven "You gave her a fair framing in there."
        j "It was accurate."
        raven "Same thing, in a room like that."
        j "She thought so."
        raven "I know. That's the point."
    elif day1_briefing_describe_choice == "directive":
        raven "They heard you sound certain."
        j "I was present."
        raven "She heard you sound done with her. Those are different things."
        j "I was not done."
        raven "Does not matter much if she cannot hear it."
    else:
        raven "So. You still think you were right."
        j "About keeping the cabin together. Yes."
        raven "That was not the whole question."
        j "No."
        raven "There it is."

    n "Raven tapped one point on the map, then another."

    raven "Marker eight is not far if the slope took her the way recovery says. Farther in that weather. Less far now."

    j "You are making a point."

    raven "Several."

    if day1_morning_jack_response_2 == "shutting down":
        raven "You've been going quiet since yesterday. That's also a choice, and it's not nothing, but it's not enough on its own."
    else:
        raven "Here is the real one. You can keep replaying that briefing room until your brain wears a groove in it. Or you can come look at the actual ground and find out if your version of that night holds up."

    j "And if it does?"

    raven "Then you are right for a real reason instead of a briefing-room reason."

    j "And if it doesn't?"

    raven "Then you have something to work with that is not just her word against yours."

    raven "Either way, better than the bench."

    j "I was not loud."

    if rupture_tone == "order":
        raven "You were to her. Which is the only volume that mattered."
    else:
        raven "You were to her. Which is the only volume that matters right now."

    n "Raven slid the statement packet back toward Jack."

    raven "Here is what you have."

    j "I am listening."

    raven "You can come out to the site. See the actual ground."

    raven "You can put the time into the crash survivors. Useful work, and it cools the room."

    if day1_briefing_describe_choice == "generous":
        raven "You already gave her something honest in that room. If you want to follow it through the record, there is a way to do that without making it a gesture."
    else:
        raven "You can make one clean move on the record without reopening the argument."

    if day1_morning_jack_response_2 == "shutting down":
        raven "Or you can keep your mouth shut and hope the pressure settles on its own. I'll tell you now that's the least likely of the four to do anything."
    else:
        raven "Or you can stay quiet and see if not pressing it makes the next room less stupid."

    j "That is your refined guidance?"

    raven "I contain multitudes."

    n "Jack looked down at the map."

    raven "One more thing. If you go to the site — do not go to prove she was wrong."

    j "I would not."

    raven "Good. Because you will come back with exactly the evidence you went looking for. Every time."

    j "And if I ask you to come?"

    raven "Then I bring boots."

    n "Raven picked up his toolkit."

    raven "Pick something. Anything. The workbench is not a plan."

    menu:
        "Go to the crash site with Raven.":
            $ day2_interstitial_choice = "truth"
            show raven neutral
            raven "Before noon. And wear something you don't mind getting muddy."
        "Spend the period with the crash survivors.":
            $ day2_interstitial_choice = "care"
            show raven neutral
            raven "Good. Don't make it look like penance."
        "Correct the record on something.":
            $ day2_interstitial_choice = "boundary"
            show raven neutral
            if day1_briefing_describe_choice == "generous":
                raven "You already moved in that direction. This is just whether you sharpen it."
            else:
                raven "Small move. Don't follow it up with a speech."
        "Stay out of it for now.":
            $ day2_interstitial_choice = "silence"
            show raven neutral
            raven "Your call. Don't call it strategy."

    hide raven
    with dissolve

    n "He left the route map open on the bench."

    return
