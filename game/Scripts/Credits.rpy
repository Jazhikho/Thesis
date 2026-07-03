# Credits.rpy - End credits sequence for What We Left There.
# Called after endings. Plays audio/end_credits.ogg while credits scroll.

define credits_roll_duration = 92.0

transform credits_roll(duration=credits_roll_duration):
    ypos config.screen_height + 80
    linear duration ypos -2850

style credits_title_text:
    color "#ffffff"
    size 44
    bold True
    text_align 0.5
    xalign 0.5
    outlines []

style credits_role_text:
    color "#a8a8a8"
    size 19
    italic True
    text_align 0.5
    xalign 0.5
    outlines []

style credits_name_text:
    color "#f4f4f4"
    size 28
    text_align 0.5
    xalign 0.5
    outlines []

style credits_note_text:
    color "#b0b0b0"
    size 19
    text_align 0.5
    xalign 0.5
    outlines []

style credits_small_text:
    color "#898989"
    size 17
    text_align 0.5
    xalign 0.5
    outlines []

screen credit_section(role, names):
    vbox:
        xalign 0.5
        spacing 12
        if role:
            text role style "credits_role_text"
        for index, name in enumerate(names):
            if index == 0:
                text name style "credits_name_text"
            else:
                text name style "credits_note_text"

screen rolling_credits():
    timer credits_roll_duration action Return()
    key "dismiss" action Return()
    key "K_ESCAPE" action Return()

    add Solid("#000000")

    vbox:
        at credits_roll()
        xalign 0.5
        xmaximum 1400
        spacing 64

        null height 40

        text "WHAT WE LEFT THERE" style "credits_title_text"
        text "A FORGEWALKER STUDIOS PRODUCTION" style "credits_note_text"

        null height 34

        use credit_section(
            "GAME DESIGN AND PRODUCTION",
            [ "Christopher Del Gesso" ]
        )

        use credit_section(
            "NARRATIVE DESIGN AND WRITING",
            [ "Christopher Del Gesso" ]
        )

        use credit_section(
            "AI-ASSISTED SCRIPTING AND DEVELOPMENT",
            [
                "Anthropic Claude and OpenAI Codex",
                "Narrative systems, Ren'Py development, and script structure",
            ]
        )

        use credit_section(
            "VISUAL ART",
            [
                "OpenAI GPT-4",
                "AI image generation",
                "Art direction and integration by Christopher Delgesso",
            ]
        )

        use credit_section(
            "MUSIC",
            [
                "Kevin MacLeod",
                "\"Floating Cities\", \"Lost Frontier\", \"Disquiet\", \"Despair and Triumph\"",
                "\"Heavy Heart\", \"Leaving Home\", \"Private Reflection\", \"Long Note Three\"",
                "Adapted by Forgewalker Studios",
            ]
        )

        use credit_section(
            "SOUND DESIGN AND AMBIENT AUDIO",
            [
                "All sounds used under Creative Commons 0 (Freesound.org)",
                "Adapted by Forgewalker Studios",
                "audeption — Rain on Hull",
                "sandermotions — Distant Rain",
                "mikhalin1992 — Crash Sequence, Turbulence Impact",
                "ilmari_freesound — Emergency Hatch",
                "dsg — Warning Alarm",
                "skrafft — Skimmer Cabin Interior",
                "xkeril — Institutional Room Tone, Records Room",
                "blaastaal — Hangar Exterior Ambience",
                "CaptainYulef — Punch Impact",
            ]
        )

        use credit_section(
            "BUILT WITH",
            [
                "Ren'Py Visual Novel Engine",
                "renpy.org",
            ]
        )

        null height 36

        text "WHAT WE LEFT THERE" style "credits_title_text"

        null height 36

label credits:

    $ quick_menu = False
    window hide

    scene black
    with Dissolve(2.0)

    stop music fadeout 1.5
    stop ambience fadeout 1.5
    pause 0.5
    play music "audio/end_credits.ogg" fadein 3.0
    play sound "audio/rain_far.ogg"

    call screen rolling_credits

    stop music fadeout 4.0
    pause 3.0

    $ quick_menu = True
    window show

    return
