# Credits.rpy — End credits sequence for What We Left There.
# Called from game_start after endings and accessible from scene hooks.
# Music: end_credits.ogg

## ── Credit display screen ────────────────────────────────────────────────────
##
## credit_block(role, names)
##   role  — small gray italic header (department/category label). Pass "" to omit.
##   names — list of strings. First entry is rendered larger/brighter;
##           subsequent entries are smaller and dimmer (sub-credits, notes).
##
## title_card(text)
##   Full-width centered title treatment — larger, bolder. Used for game title
##   and studio name.

screen credit_block(role="", names=[]):
    frame:
        background None
        xalign 0.5
        yalign 0.5
        vbox:
            xalign 0.5
            spacing 14
            if role:
                text role:
                    xalign 0.5
                    text_align 0.5
                    color "#6e6e6e"
                    size 16
                    italic True
                    outlines []
            for idx, name in enumerate(names):
                $ name_color = "#f0f0f0" if idx == 0 else "#888888"
                $ name_size = 22 if idx == 0 else 15
                text name:
                    xalign 0.5
                    text_align 0.5
                    color name_color
                    size name_size
                    bold False
                    outlines []


screen title_card(line=""):
    frame:
        background None
        xalign 0.5
        yalign 0.5
        vbox:
            xalign 0.5
            spacing 0
            text line:
                xalign 0.5
                text_align 0.5
                color "#ffffff"
                size 30
                bold True
                outlines []


## ── Credits label ────────────────────────────────────────────────────────────

label credits:

    $ quick_menu = False
    window hide

    scene black
    with Dissolve(2.0)

    stop music fadeout 1.5
    stop ambience fadeout 1.5
    pause 0.5
    play music "audio/end_credits.ogg" fadein 3.0

    pause 1.5

    ## ── Game title ──────────────────────────────────────────────────────────
    show screen title_card("WHAT WE LEFT THERE")
    with Dissolve(1.8)
    pause 4.0
    hide screen title_card
    with Dissolve(1.2)
    pause 0.8

    ## ── Studio ──────────────────────────────────────────────────────────────
    show screen title_card("A FORGEWALKER STUDIOS PRODUCTION")
    with Dissolve(1.2)
    pause 3.5
    hide screen title_card
    with Dissolve(1.0)
    pause 0.8

    ## ── Design and Production ───────────────────────────────────────────────
    show screen credit_block(
        role="GAME DESIGN AND PRODUCTION",
        names=["Christopher Delgesso"]
    )
    with Dissolve(1.2)
    pause 3.5
    hide screen credit_block
    with Dissolve(1.0)
    pause 0.8

    ## ── Narrative Design ────────────────────────────────────────────────────
    show screen credit_block(
        role="NARRATIVE DESIGN AND WRITING",
        names=["Christopher Delgesso"]
    )
    with Dissolve(1.2)
    pause 3.5
    hide screen credit_block
    with Dissolve(1.0)
    pause 0.8

    ## ── AI Development Tools ────────────────────────────────────────────────
    ## Claude: scripting, system design, Ren'Py development
    show screen credit_block(
        role="AI-ASSISTED SCRIPTING AND DEVELOPMENT",
        names=["Anthropic Claude", "Narrative Systems  ·  Ren'Py Development  ·  Script Structure"]
    )
    with Dissolve(1.2)
    pause 4.0
    hide screen credit_block
    with Dissolve(1.0)
    pause 0.8

    ## GPT: visual art generation
    show screen credit_block(
        role="VISUAL ART",
        names=["OpenAI GPT-4  (AI Image Generation)", "Art direction and integration by Christopher Delgesso"]
    )
    with Dissolve(1.2)
    pause 4.0
    hide screen credit_block
    with Dissolve(1.0)
    pause 0.8

    ## ── Music ───────────────────────────────────────────────────────────────
    ## Only files present in game/audio/ at time of release are credited here.
    show screen credit_block(
        role="MUSIC",
        names=[
            "Prologue  ·  Aftermath  ·  Morning After  ·  Midday",
            "Renewed Trust  ·  Cautious Trust",
            "Functional Cooperation  ·  Distance",
            "End Credits",
            "Adapted by Forgewalker Studios",
        ]
    )
    with Dissolve(1.2)
    pause 5.5
    hide screen credit_block
    with Dissolve(1.0)
    pause 0.8

    ## ── Sound Design ────────────────────────────────────────────────────────
    show screen credit_block(
        role="SOUND DESIGN AND AMBIENT AUDIO",
        names=[
            "Skimmer Cabin Interior  ·  Distant Rain  ·  Rain on Hull",
            "Crash Sequence  ·  Turbulence Impact  ·  Emergency Hatch",
            "Warning Alarm  ·  Institutional Room Tone",
            "Adapted by Forgewalker Studios",
        ]
    )
    with Dissolve(1.2)
    pause 5.0
    hide screen credit_block
    with Dissolve(1.0)
    pause 0.8

    ## ── Engine ──────────────────────────────────────────────────────────────
    show screen credit_block(
        role="BUILT WITH",
        names=["Ren'Py Visual Novel Engine", "renpy.org"]
    )
    with Dissolve(1.2)
    pause 3.0
    hide screen credit_block
    with Dissolve(1.0)
    pause 0.8

    ## ── Title reprise ────────────────────────────────────────────────────────
    show screen title_card("WHAT WE LEFT THERE")
    with Dissolve(1.8)
    pause 3.5
    hide screen title_card
    with Dissolve(1.5)

    pause 1.0

    ## ── Final card ───────────────────────────────────────────────────────────
    show screen credit_block(
        names=["Mira Santos was not found.", "The search continues."]
    )
    with Dissolve(1.8)
    pause 5.0
    hide screen credit_block
    with Dissolve(2.5)

    stop music fadeout 4.0
    pause 3.0

    $ quick_menu = True
    window show

    return
