# Day 2 Pressure Callback — Jack + Raven.
# Raven presents options. The choice at the end determines which
# interstitial path the player takes.

label day2_callback:

    scene bg_infirmary_corridor
    with dissolve

    n "Early morning in the route hangar. One skimmer sat open under maintenance light with its side panel removed. The concrete was still damp from tracked-in rain."

    show jack tired at left
    with dissolve

    n "Jack was standing at a workbench with a statement packet, a route map, and a cup of coffee he had not finished."

    show raven pragmatic at right
    with dissolve

    n "Raven Stark came in through the side access door carrying a toolkit and stopped when he saw Jack already there."

    raven "You look like you slept in a filing cabinet."

    j "Morning."

    raven "That bad, huh."

    n "Raven dropped the toolkit onto the bench, glanced at the statement packet, and whistled low through his teeth."

    raven "Heard the briefing was fun."

    j "It wasn't."

    raven "Yeah, that's what fun means when adults are involved."

    j "Raven."

    raven "Okay, okay. I'm not here to make you feel better. I'm here because the skimmer still needs its panel replaced and you're standing next to my wrench."

    n "Raven pulled the route map toward himself and looked over the marked corridor."

    raven "So. You still think you were right."

    j "About keeping the cabin together. Yes."

    raven "That was not the whole question."

    j "No."

    raven "There it is."

    n "Raven tapped one point on the map, then another."

    raven "You know what people heard in there."

    j "I was present."

    raven "They heard you sound certain. She heard you sound finished."

    j "I was not finished."

    raven "Does not matter much if she cannot hear the difference."

    j "..."

    raven "You want the ugly version?"

    j "You always assume I do."

    raven "Only when you are already halfway there."

    n "Raven looked at the map again."

    raven "Marker eight is not far if the slope took her the way recovery says. Farther in that weather. Less far now."

    j "You are making a point."

    raven "Several. Here's the fun one. You can keep replaying that briefing room in your head until your brain wears a groove in it. Or you can come look at the actual ground and find out if your version of that night matches what's there."

    j "And if it does?"

    raven "Then you're right for a real reason instead of a briefing-room reason. Those are different, by the way."

    j "I wasn't loud."

    raven "You were to her. Which is the only volume that matters right now, and you know it."

    n "Raven slid the statement packet back toward Jack."

    raven "Here is the rest of it. You have options."

    j "I am listening."

    raven "You can go back out and inspect the site with somebody who knows the route and does not panic when mud gets opinions."

    raven "You can do something useful for the crash survivors and let the room cool off."

    raven "You can stop trying to win the shape of the story and make one clean move that does not ask anything from her."

    raven "Or you can keep your mouth shut for once and see whether not pressing it makes the next conversation less stupid."

    j "That is your refined guidance?"

    raven "I contain multitudes."

    n "Jack looked down at the map."

    raven "Do not answer yet. I am still being annoying."

    raven "If you go back out there, do not do it to prove she was wrong."

    j "I would not."

    raven "Good. Because if you do, you will come back with exactly the evidence you were already planning to find."

    j "And if I do not go?"

    raven "Then do not hide in paperwork and call it restraint."

    j "If I ask you to come with me?"

    raven "Then I bring boots."

    n "Raven picked up his toolkit."

    raven "Pick something, Jack. Anything. Just stop standing here pretending the workbench is a career."

    # CHOICE: Which interstitial path does the player take?
    n "What does Jack do with the free period?"
    menu:
        "Go with Raven to re-inspect the crash site":
            $ day2_interstitial_choice = "truth"
        "Take on practical work for the crash survivors":
            $ day2_interstitial_choice = "care"
        "Make one clean move without reopening the fight":
            $ day2_interstitial_choice = "boundary"
        "Say little and let the pressure settle":
            $ day2_interstitial_choice = "silence"

    show raven neutral

    raven "If you want the site, find me before noon."

    hide raven
    with dissolve

    n "He left the route map open on the bench."

    return
