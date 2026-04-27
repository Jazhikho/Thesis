# SceneDefinitions.rpy — Characters, placeholders, and transforms for Acts 1-4.
# Prologue-specific definitions live in PrologueDefinitions.rpy.
# Replace Solid() placeholders with layered images when art is ready.


## Supporting cast — speaking roles introduced after the Prologue

define asuka = Character("Asuka", color="#e8c888")
define yuki = Character("Yuki", color="#b8c8e0")
define raven = Character("Raven", color="#a0b8a0")
define cooper = Character("Cooper", color="#c0a0a0")
define seminar_instructor = Character("Instructor", color="#b0b0c0")
define eli = Character("Eli", color="#a8b898")
define ginji = Character("Ginji", color="#98a8b0")
define vale = Character("Director Vale", color="#c0b0b0")
define safety_officer = Character("Safety Officer", color="#a0a0a8")
define radio = Character("Radio", color="#888890")
define faculty_officer = Character("Faculty Officer", color="#a0a0a8")


## Game-wide flags — set by story choices, read by gating logic

default jack_reads_iria_flag = ""
default jack_thinks_iria_reads_him_flag = ""
default day2_interstitial_choice = ""
default day3_joint_line_choice = ""
default day3_seminar_approach = ""
default day4_care_labor_choice = ""


## Sprite size constants

define SPRITE_XY = (480, 880)
define BUST_XY = (360, 720)


## Additional Jack expressions (Acts 1-4)
## Mapped to 4 available variants; replace with dedicated art when generated.

image jack guarded    = "images/jack_annoyed.png"
image jack tired      = "images/jack_sad.png"
image jack regret     = "images/jack_sad.png"
image jack resolve    = "images/jack_neutral.png"
image jack softened   = "images/jack_happy.png"
image jack shut_down  = "images/jack_sad.png"
image jack listening  = "images/jack_neutral.png"


## Additional Iria expressions (Acts 1-4)
## Mapped to 4 available variants; replace with dedicated art when generated.

image iria angry              = "images/iria_annoyed.png"
image iria skeptical          = "images/iria_annoyed.png"
image iria tired              = "images/iria_sad.png"
image iria focused            = "images/iria_neutral.png"
image iria vulnerable         = "images/iria_sad.png"
image iria controlled_distance = "images/iria_neutral.png"
image iria defensive          = "images/iria_annoyed.png"


## Asuka sprites
## Mapped to 4 available variants; replace with dedicated art when generated.

image asuka neutral  = "images/asuka_neutral.png"
image asuka annoyed  = "images/asuka_annoyed.png"
image asuka concerned = "images/asuka_sad.png"
image asuka blunt    = "images/asuka_annoyed.png"
image asuka leaving  = "images/asuka_neutral.png"


## Yuki sprites
## Mapped to 4 available variants; replace with dedicated art when generated.

image yuki neutral  = "images/yuki_neutral.png"
image yuki precise  = "images/yuki_neutral.png"
image yuki concerned = "images/yuki_sad.png"
image yuki wrong    = "images/yuki_sad.png"


## Raven sprites
## Only neutral/pragmatic used; single base image available for pragmatic.

image raven neutral   = "images/raven_neutral.png"
image raven pragmatic = "images/raven_neutral.png"


## Cooper sprites (bust only — procedural pressure role)
## Single base image available; stern shares it until dedicated art is generated.

image cooper neutral = "images/cooper.png"
image cooper stern   = "images/cooper.png"


## Vale — single base image (one expression)
image vale neutral = "images/vale.png"


## Eli — single image (dialogue-only role; no show call in scripts yet)
image eli = "images/Eli.png"


## Backgrounds — Academy interiors

image bg_infirmary_corridor = "images/bg_infirmary_corridor.png"
image bg_briefing_room      = "images/bg_briefing_room.png"
image bg_records_classroom  = "images/bg_records_classroom.png"
image bg_seminar_room       = "images/bg_seminar_room.png"
image bg_hearing_room       = "images/bg_hearing_room.png"
image bg_supply_room        = "images/bg_supply_room.png"
image bg_shower_room        = "images/bg_shower_room.png"


## Backgrounds — Academy exteriors

image bg_covered_walkway      = "images/bg_covered_walkway.png"
image bg_covered_walkway_rain = "images/bg_covered_walkway_rain.png"
image bg_crash_site_day       = "images/bg_crash_site_day.png"
image bg_ditch_line           = "images/bg_crash_site_day.png"  ## aliased to crash site — no separate scene


## Backgrounds — endings (art pending)

image bg_ending_walkway          = Solid("#101820")
image bg_ending_quiet_room       = Solid("#141a20")
image bg_ending_transit_platform = Solid("#0c1018")
