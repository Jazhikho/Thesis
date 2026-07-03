# Prologue M1 — characters, transforms, and placeholder art until final assets land.

init -1 python:
    renpy.music.register_channel("ambience", "sfx", loop=True, stop_on_mute=True)


## Narrator and speaking roles
define n = Character(None, what_color="#dcdcdc")
define j = Character("Jack", color="#4c3bec")
define i = Character("Iria", color="#be2a2a")
define mira = Character("Mira", color="#c8e8b8")
define pilot = Character("Pilot", color="#b8b8d8")
define tom = Character("Tom", color="#a8a8a8")
define underclassman1 = Character("First-year", color="#a0a0a0")
define underclassman2 = Character("First-year", color="#909090")
define other_students = Character("Other students", color="#888888")
define scattered_laughter = Character(None, what_color="#a0a0a0")

## Prologue choice flags (persist across the scene)
default prologue_tone = ""
default prologue_priority = ""
default prologue_action = ""
default rupture_tone = ""

## Positions for extras
transform hit_left:
    xalign -0.1
    yalign 1.0

    linear 0.03 xoffset 45
    linear 0.04 xoffset -25
    linear 0.04 xoffset 12
    linear 0.04 xoffset 0

## Backgrounds — prologue (skimmer / crash sequence)
image black = Solid("#000000")
image bg_skimmer_evening      = thesis_bg("images/bg_skimmer_evening.png")
image bg_skimmer_window_storm = thesis_bg("images/bg_skimmer_window_storm.png")
image bg_skimmer_tilt         = thesis_bg("images/bg_skimmer_tilt.png")
image bg_crash_interior_dark  = thesis_bg("images/bg_crash_interior_dark.png")
image bg_rear_opening_rain    = thesis_bg("images/bg_rear_opening_rain.png")
image impact_flash = Solid("#ffffff88")

define PROLOGUE_SPRITE_XY = (480, 880)

## Jack — prologue expressions
image jack neutral    = thesis_sprite("images/jack_neutral.png")
image jack small_smile = thesis_sprite("images/jack_happy.png")
image jack surprised  = thesis_sprite("images/jack_happy.png")
image jack wary       = thesis_sprite("images/jack_annoyed.png")
image jack hurt       = thesis_sprite("images/jack_sad.png")
image jack shattered  = thesis_sprite("images/jack_sad.png")
image jack annoyed   = thesis_sprite("images/jack_annoyed.png")
image jack angry     = thesis_sprite("images/jack_annoyed.png")

## Iria — prologue expressions
image iria neutral    = thesis_sprite("images/iria_neutral.png")
image iria faint_smile  = thesis_sprite("images/iria_happy.png")
image iria slight_smile = thesis_sprite("images/iria_happy.png")
image iria happy        = thesis_sprite("images/iria_happy.png")
image iria caught     = thesis_sprite("images/iria_neutral.png")
image iria grin       = thesis_sprite("images/iria_happy.png")
image iria wary       = thesis_sprite("images/iria_annoyed.png")
image iria turn       = thesis_sprite("images/iria_annoyed.png")
image iria hurt       = thesis_sprite("images/iria_sad.png")   ## used in PrologueM1 crash sequence
image iria angry     = thesis_sprite("images/iria_annoyed.png")
image iria cold      = thesis_sprite("images/iria_annoyed.png")
image iria annoyed   = thesis_sprite("images/iria_annoyed.png")

## Mira — prologue only (single base image available)
image mira neutral    = thesis_sprite("images/mira.png")
image mira annoyed    = thesis_sprite("images/mira.png")

## Underclassmen — using Mira as standin until dedicated art is ready
image underclassman1 = thesis_sprite("images/mira.png")
image underclassman2 = thesis_sprite("images/mira.png")
