# Day 2 Callback — Jack + Raven. Route hangar, early morning.
# Jack has statements to write. Raven has a skimmer panel and opinions.
# The briefing stays vague here ("rough"). Prior choices tint tone only.
# The closing menu sets day2_interstitial_choice (truth / care / boundary / silence).
#
#
# Cascading flags read (tone only):
#   day1_morning_jack_response_1/2 → Jack's openness at the bench
#   rupture_tone                    → Raven's read of how it landed with Iria

label day2_callback:

    scene bg_route_hangar
    with dissolve

    play music "audio/midday_transition_music.ogg" fadein 2.0

    n "Early morning in the hangar. One skimmer sat open under maintenance light, side panel off. The concrete was still damp."

    show jack tired at left
    with dissolve

    n "Jack was at a workbench with a statement packet, a route map, and a cup of coffee he had not finished."

    show raven pragmatic at right
    with dissolve

    n "Raven came in through the side access door with a toolkit, saw Jack, and kept walking to the bench."

    raven "You look like you slept in a filing cabinet."

    j "Morning."

    raven "That bad, huh."

    n "He dropped the toolkit, glanced at the digital display that Jack was working on."

    raven "Heard the briefing was rough."

    if day1_morning_jack_response_1 == "shutting down" and day1_morning_jack_response_2 == "shutting down":
        j "It was."
        n "He did not look up from the display."
    elif day1_morning_jack_response_2 == "doubling down":
        j "It was a review. Reviews are rough."
        raven "Sure."
    else:
        j "Yes."
        pause 0.5
        j "It was rough."

    raven "Well, buddy, I'd love to tell you that I'm here to make you feel better, but I'm not. My skimmer needs its panel replaced and you're standing next to my wrench."

    n "Jack looked down, and stepped back to allow Raven to retrieve his wrench."

    raven "I kinda need the tool bench too." 

    j "I have to write the statement."

    raven "You can sit on that bench and go nuts on the paperwork. "

    n "Jack moved back to the other bench without comment."

    n "A moment of silence passed as Raven set up his bench."

    raven "Weather's pretty clear today."
    
    n "Jack nodded distractedly without responding."
    
    raven "And, you know, marker eight ain't all that far off."
    
    n "Sensing that Raven was trying to say something, Jack looked up from the packet." 
    
    raven "I've been flying around that route lately - there's a couple of clearings out there, and some natural paths in the jungle visible even from the air."

    j "You are making a point?"

    raven "Several."

    if day1_morning_jack_response_1 == "shutting down" and day1_morning_jack_response_2 == "shutting down":
        raven "You gonna stay quiet like you've been since getting back, or you actually gonna get off your ass?"
    elif rupture_tone == "order":
        raven "Just saying. Why not do something decisive?"
    elif rupture_tone == "plead":
        raven "You wanted a good plan? There's never a better time."
    else:
        raven "Paperwork's not going anywhere. I'm just saying."

    j "You're suggesting I go out there and check it out?"

    raven "You got a better idea?"

    pause 0.5
    menu:
        "Go to the crash site with Raven.":
            $ day2_interstitial_choice = "truth"
            n "Jack sighed."
            j "You're a bad influence."
            show raven happy
            raven "I'll have the skimmer ready by noon. We'll have to go quick - rain won't let off forever."
            j "Fine."
        "Check in with Iria.":
            $ day2_interstitial_choice = "care"
            j "I'm going to talk with Iria."
            show raven neutral
            raven "Don't make it a speech."
            j "I won't."
        "Speak with someone else regarding Iria.":
            $ day2_interstitial_choice = "boundary"
            j "Maybe I can get someone else to talk with Iria."
            show raven neutral
            n "Raven shrugged."
            raven "Better than nothing."
        "Work on paperwork and stay out of it for now.":
            $ day2_interstitial_choice = "silence"
            show raven neutral
            j "I have to finish this statement."
            n "Raven shrugged."
            raven "Your call."

    hide raven
    with dissolve

    return
