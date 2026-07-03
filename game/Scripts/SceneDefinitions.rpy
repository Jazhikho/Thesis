# SceneDefinitions.rpy — Characters, placeholders, and transforms for Acts 1-4.
# Prologue-specific definitions live in PrologueDefinitions.rpy.
# Replace Solid() placeholders with layered images when art is ready.

init -3 python:

    def thesis_bg(path):
        """
        Purpose: Scale a background image to the full logical stage size.

        Parameters:
            path: Path to the image file (relative to the game/ directory).

        Returns:
            A Ren'Py Transform for use in `scene` / `show` on the background layer.
        """
        return Transform(path, xysize=(1920, 1080), fit="cover")

    def thesis_sprite(path):
        """
        Purpose: Scale a character sprite to a consistent on-screen height.

        Parameters:
            path: Path to the image file (relative to the game/ directory).

        Returns:
            A Ren'Py Transform for use with `show` and built-in positions (left, right, center).
        """
        return Transform(path, ysize=880, fit="contain")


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

default day1_morning_jack_response_1 = ""
default day1_morning_jack_response_2 = ""


## Sprite size constants

define SPRITE_XY = (480, 880)
define BUST_XY = (360, 720)


## Additional Jack expressions (Acts 1-4)
## Mapped to 4 available variants; replace with dedicated art when generated.

image jack neutral    = thesis_sprite("images/jack_neutral.png")
image jack happy      = thesis_sprite("images/jack_happy.png")
image jack annoyed    = thesis_sprite("images/jack_annoyed.png")
image jack guarded    = thesis_sprite("images/jack_annoyed.png")
image jack wary       = thesis_sprite("images/jack_annoyed.png")
image jack surprised  = thesis_sprite("images/jack_neutral.png")
image jack tired      = thesis_sprite("images/jack_sad.png")
image jack sad        = thesis_sprite("images/jack_sad.png")
image jack hurt       = thesis_sprite("images/jack_sad.png")
image jack shattered  = thesis_sprite("images/jack_sad.png")
image jack regret     = thesis_sprite("images/jack_sad.png")
image jack shut_down  = thesis_sprite("images/jack_sad.png")
image jack resolve    = thesis_sprite("images/jack_neutral.png")
image jack softened   = thesis_sprite("images/jack_happy.png")
image jack listening  = thesis_sprite("images/jack_neutral.png")


## Additional Iria expressions (Acts 1-4)
## Mapped to 4 available variants; replace with dedicated art when generated.

image iria neutral         = thesis_sprite("images/iria_neutral.png")
image iria happy           = thesis_sprite("images/iria_happy.png")
image iria grin            = thesis_sprite("images/iria_happy.png")
image iria slight_smile    = thesis_sprite("images/iria_happy.png")
image iria cold            = thesis_sprite("images/iria_neutral.png")
image iria guarded         = thesis_sprite("images/iria_neutral.png")
image iria focused         = thesis_sprite("images/iria_neutral.png")
image iria controlled_distance = thesis_sprite("images/iria_neutral.png")
image iria annoyed         = thesis_sprite("images/iria_annoyed.png")
image iria wary            = thesis_sprite("images/iria_annoyed.png")
image iria angry           = thesis_sprite("images/iria_annoyed.png")
image iria skeptical       = thesis_sprite("images/iria_annoyed.png")
image iria defensive       = thesis_sprite("images/iria_annoyed.png")
image iria tired           = thesis_sprite("images/iria_sad.png")
image iria hurt            = thesis_sprite("images/iria_sad.png")
image iria vulnerable      = thesis_sprite("images/iria_sad.png")


## Asuka sprites
## Mapped to 4 available variants; replace with dedicated art when generated.

image asuka neutral  = thesis_sprite("images/asuka_neutral.png")
image asuka annoyed  = thesis_sprite("images/asuka_annoyed.png")
image asuka concerned = thesis_sprite("images/asuka_sad.png")
image asuka sad      = thesis_sprite("images/asuka_sad.png")
image asuka blunt    = thesis_sprite("images/asuka_annoyed.png")
image asuka leaving  = thesis_sprite("images/asuka_neutral.png")


## Yuki sprites
## Mapped to 4 available variants; replace with dedicated art when generated.

image yuki neutral  = thesis_sprite("images/yuki_neutral.png")
image yuki precise  = thesis_sprite("images/yuki_neutral.png")
image yuki concerned = thesis_sprite("images/yuki_sad.png")
image yuki wrong    = thesis_sprite("images/yuki_sad.png")
image yuki happy    = thesis_sprite("images/yuki_happy.png")
image yuki annoyed  = thesis_sprite("images/yuki_annoyed.png")


## Raven sprites
## Mapped to 4 available variants.

image raven neutral   = thesis_sprite("images/raven_neutral.png")
image raven pragmatic = thesis_sprite("images/raven_neutral.png")
image raven happy     = thesis_sprite("images/raven_happy.png")
image raven honest    = thesis_sprite("images/raven_annoyed.png")  ## dry/blunt
image raven annoyed   = thesis_sprite("images/raven_annoyed.png")
image raven concerned = thesis_sprite("images/raven_sad.png")


## Cooper sprites (bust only — procedural pressure role)
## Single base image available; stern shares it until dedicated art is generated.

image cooper neutral = thesis_sprite("images/cooper.png")
image cooper stern   = thesis_sprite("images/cooper.png")


## Vale — single base image (one expression)
image vale neutral = thesis_sprite("images/vale.png")


## Eli — single image (shown as "eli neutral" in Day2Interstitial boundary path)
image eli = thesis_sprite("images/Eli.png")
image eli neutral = thesis_sprite("images/Eli.png")


## Backgrounds — Academy interiors

image bg_infirmary_corridor = thesis_bg("images/bg_infirmary_corridor.png")
image bg_briefing_room      = thesis_bg("images/bg_briefing_room.png")
image bg_records_classroom  = thesis_bg("images/bg_records_classroom.png")
image bg_seminar_room       = thesis_bg("images/bg_seminar_room.png")
image bg_hearing_room       = thesis_bg("images/bg_hearing_room.png")
image bg_supply_room        = thesis_bg("images/bg_supply_room.png")
image bg_route_hangar       = thesis_bg("images/bg_hanger.png")
image bg_shower_room        = thesis_bg("images/bg_shower_room.png")


## Backgrounds — Academy exteriors

image bg_covered_walkway      = thesis_bg("images/bg_covered_walkway.png")
image bg_covered_walkway_rain = thesis_bg("images/bg_covered_walkway_rain.png")
image bg_crash_site_day       = thesis_bg("images/bg_crash_site_day.png")
image bg_ditch_line           = thesis_bg("images/bg_flare.png")  ## flare scar / ditch line
image bg_crash_interior_dark  = thesis_bg("images/bg_crash_interior_dark.png")
image bg_rear_opening_rain    = thesis_bg("images/bg_rear_opening_rain.png")
image bg_skimmer_evening      = thesis_bg("images/bg_skimmer_evening.png")
image bg_skimmer_tilt         = thesis_bg("images/bg_skimmer_tilt.png")
image bg_skimmer_window_storm = thesis_bg("images/bg_skimmer_window_storm.png")
image bg_dorm                 = thesis_bg("images/bg_dormroom.png")


## Backgrounds — endings

image bg_ending_walkway          = thesis_bg("images/bg_ending_walkway.png")
image bg_ending_quiet_room       = thesis_bg("images/bg_ending_quiet_room.png")
image bg_ending_transit_platform = thesis_bg("images/bg_ending_transit_platform.png")
