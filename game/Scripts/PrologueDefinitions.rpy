# Prologue M1 — characters, transforms, and placeholder art until final assets land.

init -1 python:
    renpy.music.register_channel("ambience", "sfx", loop=True, stop_on_mute=True)


## Narrator and speaking roles
define n = Character(None, what_color="#dcdcdc")
define j = Character("Jack", color="#a8c0e8")
define i = Character("Iria", color="#e8b8c8")
define mira = Character("Mira", color="#c8e8b8")
define pilot = Character("Pilot", color="#b8b8d8")
define underclassman1 = Character("First-year", color="#a0a0a0")
define underclassman2 = Character("First-year", color="#909090")
define other_students = Character("Other students", color="#888888")
define scattered_laughter = Character(None, what_color="#a0a0a0")
define silence_beat = Character(None, what_color="#808080")

## Prologue choice flags (persist across the scene)
default prologue_tone = ""
default prologue_priority = ""
default rupture_tone = ""

## Positions for extras
transform offscreenleft:
    xalign 0.0
    xoffset -720

transform offscreenright:
    xalign 1.0
    xoffset 720

## Backgrounds — prologue (skimmer / crash sequence)
image black = Solid("#000000")
image bg_skimmer_evening      = "images/bg_skimmer_evening.png"
image bg_skimmer_window_storm = "images/bg_skimmer_window_storm.png"
image bg_skimmer_tilt         = "images/bg_skimmer_tilt.png"
image bg_crash_interior_dark  = "images/bg_crash_interior_dark.png"
image bg_rear_opening_rain    = "images/bg_rear_opening_rain.png"

define PROLOGUE_SPRITE_XY = (480, 880)

## Jack — prologue expressions
image jack neutral    = "images/jack_neutral.png"
image jack small_smile = "images/jack_happy.png"
image jack surprised  = "images/jack_happy.png"
image jack wary       = "images/jack_annoyed.png"
image jack hurt       = "images/jack_sad.png"
image jack shattered  = "images/jack_sad.png"

## Iria — prologue expressions
image iria neutral    = "images/iria_neutral.png"
image iria faint_smile = "images/iria_happy.png"
image iria caught     = "images/iria_neutral.png"
image iria grin       = "images/iria_happy.png"
image iria wary       = "images/iria_annoyed.png"
image iria turn       = "images/iria_annoyed.png"
image iria cold       = "images/iria_annoyed.png"
image iria hurt       = "images/iria_sad.png"   ## used in PrologueM1 crash sequence

## Mira — prologue only (single base image available)
image mira neutral    = "images/mira.png"
image mira annoyed    = "images/mira.png"

## Underclassmen — using Mira as standin until dedicated art is ready
image underclassman1 = "images/mira.png"
image underclassman2 = "images/mira.png"
