# Ren'Py Audit — *What We Left There*
**Date:** 2026-06-07

---

## Part 1 — BUGS (will crash or show broken assets)

### BUG 1 — `SceneDefinitions.rpy` truncated (hard crash)
The file ends mid-statement at line 158:
```
image bg_e
```
This is an incomplete `image` definition. Ren'Py will fail to parse the file entirely. The ending background definitions were never written. **Fix:** Complete the ending background block — see Part 3 (image assets) for what's needed.

### BUG 2 — Three ending backgrounds not defined or present
`Endings.rpy` calls `scene` on three backgrounds that don't exist in `game/images/` and aren't defined anywhere:

| Background tag | Used in |
|---|---|
| `bg_ending_walkway` | ending_renewed_trust, ending_cautious_trust |
| `bg_ending_quiet_room` | ending_functional_cooperation |
| `bg_ending_transit_platform` | ending_distance |

When the SceneDefinitions truncation is fixed, these three `image` definitions and their matching PNG files need to be present or the endings crash.

### BUG 3 — `day3_joint_line_choice` never declared with `default`
Set in `Day3Seminar.rpy`, read in `Day4Hearing.rpy`. No `default` declaration in `script.rpy` or `SceneDefinitions.rpy`. If Day 4 Hearing is reached via scene hooks without running Day 3, or if a save predates the variable, Ren'Py will throw a `NameError`.

**Fix:** Add to `script.rpy` with the other defaults:
```renpy
default day3_joint_line_choice = ""
```

### BUG 4 — `errors.txt` shows a past parse error (verify cleared)
`errors.txt` records a `wait 3.0` at `PrologueM1.rpy:393` from a build on 2026-04-30. The current file has `pause 3.0` at that line, so it appears fixed — but the `.rpyc` compiled cache may be stale. Do a clean rebuild (`shift+click` launch, or delete `game/cache/` before distributing) to confirm the error is cleared.

---

## Part 2 — WARNINGS (won't crash, will generate Ren'Py console warnings)

### WARNING 1 — `image iria cold` defined twice in `PrologueDefinitions.rpy`
Lines 62 and 65 both define `image iria cold = thesis_sprite("images/iria_annoyed.png")`. Both map to the same file so there's no visual difference, but Ren'Py will warn about the duplicate. Delete line 62 (the first one, which sits in the wrong block).

### WARNING 2 — `image iria angry` defined in two files
Defined in `PrologueDefinitions.rpy` (line 64) and again in `SceneDefinitions.rpy` (line 87), both pointing to `iria_annoyed.png`. Since `iria angry` is used in post-prologue scenes (`Day3Seminar`, `Day4Hearing`), the SceneDefinitions definition is the canonical one. Remove the one in PrologueDefinitions.

### WARNING 3 — `day4_care_labor_choice` never declared with `default`
Set with `$` inside `Day4CareLabor.rpy`, only read internally within that same scene, so it won't crash the main game path. But if the scene is ever jumped into from hooks on a fresh state, it will be undefined. Add:
```renpy
default day4_care_labor_choice = ""
```

### WARNING 4 — `bg_supply_room` used as route hangar stand-in
Flagged in the `Day2Callback.rpy` header comment. Not a code issue, just a reminder that the route hangar never got its own background. The existing supply room art is a visual mismatch for the setting described in the narration.

---

## Part 3 — IMAGE ASSETS

### Present and confirmed (no action needed)
All character sprites: jack, iria, asuka, yuki, raven, cooper, vale, eli, mira — all four expression variants per character ✓  
All prologue BGs: skimmer_evening, skimmer_window_storm, skimmer_tilt, crash_interior_dark, rear_opening_rain ✓  
All act BGs: infirmary_corridor, briefing_room, records_classroom, seminar_room, hearing_room, supply_room, shower_room, covered_walkway, covered_walkway_rain, crash_site_day ✓

### Missing — needed to complete the game

**Three ending backgrounds** — art to be created, then placed at `game/images/`:

| Filename to create | Scene | Visual description |
|---|---|---|
| `bg_ending_walkway.png` | Renewed Trust + Cautious Trust endings | The covered walkway, morning, puddles drying. First clear day since crash. |
| `bg_ending_quiet_room.png` | Functional Cooperation ending | A corridor near the records desk. Neutral, bureaucratic, morning. |
| `bg_ending_transit_platform.png` | Distance ending | The intra-campus transit platform. Empty. Hum of something electrical. |

Then add these to `SceneDefinitions.rpy` to finish the truncated block:
```renpy
image bg_ending_walkway         = thesis_bg("images/bg_ending_walkway.png")
image bg_ending_quiet_room      = thesis_bg("images/bg_ending_quiet_room.png")
image bg_ending_transit_platform = thesis_bg("images/bg_ending_transit_platform.png")
```

**Optional / nice-to-have:** A dedicated `bg_route_hangar.png` to replace the supply room stand-in in `Day2Callback.rpy`. Maintenance light, concrete, open skimmer on lift. Not blocking, but the mismatch is noticeable.

---

## Part 4 — CODE QUALITY: Transitions, Pauses, Flow

### What's working well
- **Prologue**: Excellent. `vpunch` for impacts, deliberate `pause` calls (3.0 for Mira's name, 2.0 for the standoff), proper `fadein`/`fadeout` on all audio. The `hit_left` transform and `with hpunch` for the "order" rupture branch is a smart choice. The `Dissolve(0.02)` / `Dissolve(0.08)` on the impact flash is tight.
- **Day 1 Morning**: Good. `with vpunch` on Asuka's chair-drop landing is exactly right — physical energy matches the character. `hide asuka with move` is clean. The graduated emotional reveals (Mira question → long pause → response) play well.
- **Day 4 Crisis variants**: Solid state-gated branching. Each variant has a distinct pacing feel that matches the relationship level. The functional/distant variants correctly feel more clipped and institutional.

### Issues to fix

**`Day1Briefing.rpy` — no breathing room in the charged dialogue**  
The briefing is wall-to-wall dialogue with zero `pause` calls until the very end (the hand-near-touch, which IS nicely handled). The line `"Why stand there?"` and Jack's honest answer are the emotional peak of the scene, but they play at the same speed as the procedural back-and-forth. Add two beats:
```renpy
vale "Then why stand there?"
n "His hands were flat on the table."
pause 1.5        # ← add this
# ...existing conditional...
pause 2.0        # ← already there for some branches, ensure it's in all of them
j "Because I didn't know what else to do."
```

**`Day3Seminar.rpy` — the conduct failure exchange needs one more beat**  
The `pause 1.5` before Jack's admission is good. But Iria's admission immediately follows with no gap:
```renpy
i "Yeah. You did."
j "Your turn."
n "She didn't look at the worksheet..."
i "I didn't give anyone a chance to come with me. I just went."
j "Yeah."
```
Add `pause 1.0` after `j "Yeah."` before the menu. This is the most important exchange in the game — it should breathe.

**`Endings.rpy` — hand-touch moments have no pause**  
In `ending_renewed_trust`, the thermos handoff reads:
```renpy
n "She held out the thermos. He took it."
pause 1.5
n "Their hands touched and neither of them pulled away."
```
The `pause 1.5` is before the touch, not after it. The after is where the weight lands. Add `pause 2.0` after that line.

Same in `ending_cautious_trust`:
```renpy
n "Their hands touched on the box lid. Neither pulled away fast. Neither lingered."
```
No pause. Add `pause 1.5`.

**`PrologueM1.rpy` — ringing-to-rain transition is abrupt**  
The ambience channel goes directly from `ringing.ogg` to `rain_near_hull.ogg` without a fadeout:
```renpy
play ambience "audio/ringing.ogg"       # starts ringing
pause 3.0
scene bg_crash_interior_dark
...
play ambience "audio/rain_near_hull.ogg" fadein 1.0   # replaces ringing instantly
```
The new track fades in, but the ringing cuts. Since the ringing is consciousness returning, an abrupt cut might be intentional — but if you want a softer transition:
```renpy
stop ambience fadeout 0.5
play ambience "audio/rain_near_hull.ogg" fadein 1.5
```

**`Day4Crisis.rpy` — ambience runs into endings**  
`play ambience "audio/rain_far.ogg"` in Day4Crisis is never explicitly stopped. It will continue playing through all four ending scenes. This may be intentional (rain as persistent setting), but the Renewed Trust ending describes "the first clear morning since the crash" — rain ambience undermines that. Add `stop ambience fadeout 3.0` near the top of `ending_renewed_trust` and `ending_cautious_trust`. The distance/functional endings can keep the rain.

---

## Part 5 — SOUND DESIGN: Complete Asset List

### Currently in `game/audio/` — keep as-is

| File | Used in | Role |
|---|---|---|
| `alarm_soft.ogg` | PrologueM1 | Pilot's first turbulence warning |
| `crash_sequence.ogg` | PrologueM1 | Impact + destruction sounds |
| `hatch_forced.ogg` | PrologueM1 | Iria forcing the breach open |
| `intercom_static.ogg` | Day1Briefing, Day4Hearing | Static before formal scene |
| `prologue_after.ogg` | PrologueM1 | Post-crash underscore music |
| `prologue_soft.ogg` | PrologueM1 | Skimmer music, pre-crash |
| `rain_far.ogg` | PrologueM1, Day1Morning, Day2Interstitial, Day4Crisis | Distant rain ambience |
| `rain_near_hull.ogg` | PrologueM1 | Rain on crashed hull |
| `ringing.ogg` | PrologueM1 | Post-crash tinnitus |
| `skimmer_interior.ogg` | PrologueM1 | Skimmer cabin ambience |
| `turbulence_hit.ogg` | PrologueM1 | Turbulence impact |
| `warning_alarm.ogg` | PrologueM1 | Pilot's brace call |

---

### Needed — hunt these down and add them

All files go in `game/audio/`. The names below are what the scripts should reference — you can source files with different names and rename them on import.

#### AMBIENT / ROOM TONE (looping, subdued)

**`infirmary_ambience.ogg`** — `Day1Morning`  
What it needs: institutional quiet. Distant HVAC hum, occasional soft footstep, the kind of silence that smells like antiseptic. No melody.  
Search terms: "hospital ambient loop", "infirmary room tone", "medical facility ambience"  
Add to script: `play ambience "audio/infirmary_ambience.ogg" fadein 3.0` at scene open; `stop ambience fadeout 3.0` at return.

**`institutional_room_tone.ogg`** — `Day1Briefing`, `Day4Hearing`  
What it needs: formal interior. Fluorescent hum, air system, dead acoustics. Oppressive quiet, not peaceful quiet. One file works for both scenes.  
Search terms: "office room tone loop", "fluorescent hum ambient", "institutional ambience"  
In `Day1Briefing`: after the `play sound "audio/intercom_static.ogg"` line, add `play ambience "audio/institutional_room_tone.ogg" fadein 2.0`. Stop with `stop ambience fadeout 2.0` before return.  
In `Day4Hearing`: same treatment.

**`hangar_exterior_ambience.ogg`** — `Day2Callback`  
What it needs: workshop-adjacent exterior. Light machinery in distance, open air quality, concrete echo. Not dramatic — workaday.  
Search terms: "workshop ambience loop", "hangar interior ambient", "maintenance bay room tone"  
Add to script: `play ambience "audio/hangar_exterior_ambience.ogg" fadein 2.0` after the scene open; `stop ambience fadeout 2.0` before return.

**`records_room_ambience.ogg`** — `Day2SupportPressure`, `Day2Interstitial_boundary`, `Day4CareLabor_prepare`  
What it needs: quiet interior, slightly different from the institutional tone — warmer, older. Paper and light. Low ventilation.  
Search terms: "library ambient loop", "quiet office ambience", "reading room room tone"  
Add where needed. `Day2SupportPressure` already has `stop ambience fadeout 2.0` at top so slot this after that line.

#### MUSIC UNDERSCORE (looping, light — not dramatic)

**`day1_morning_music.ogg`** — `Day1Morning`  
What it needs: tired, uncertain, early. Piano or sparse guitar. Not sad — numb. The kind of music that is present without insisting on being noticed. ~3–5 min loop.  
Search terms: "morning contemplative piano loop", "quiet underscore game music", "sparse ambient piano"  
Add to script: `play music "audio/day1_morning_music.ogg" fadein 2.0` after the ambience line. `stop music fadeout 3.0` before return.

**`midday_transition_music.ogg`** — `Day2Interstitial` (all four paths), `Day2Callback`  
What it needs: working-through-it energy. Not resolution. Quiet movement. Could be the same track across the whole Day 2 block.  
Search terms: "contemplative underscore loop", "character decision music", "neutral melancholic game loop"  
Add once in `Day2Callback` after the scene open, let it carry through the interstitial, stop in `Day2SupportPressure`.

**`seminar_underscore.ogg`** — `Day3Seminar`  
What it needs to do the most work of any music in the game. Should start nearly inaudible and be something the player might not notice until it stops. Nothing that signals "emotional moment" — the dialogue does that. Probably piano or strings, very minimal, under 60% volume.  
Search terms: "subtle dramatic underscore", "quiet tension game music", "minimal piano loop"  
Add: `play music "audio/seminar_underscore.ogg" fadein 4.0 volume 0.5` after scene open. Stop before return with `stop music fadeout 3.0`.

**`ending_renewed_trust_music.ogg`** — `ending_renewed_trust`  
What it needs: earned warmth without sentimentality. Resolution that acknowledges loss. Probably strings or piano, ~2–3 min, or a looping segment. Does not have to be happy — just not broken.  
Search terms: "bittersweet resolution music", "hopeful melancholic game ending", "earned warmth orchestral"

**`ending_cautious_trust_music.ogg`** — `ending_cautious_trust`  
What it needs: open, unresolved but not bleak. A question rather than an answer. Could be a quieter variant of the renewed trust track.  
Search terms: "tentative hope ambient music", "unresolved ending game music"

**`ending_functional_music.ogg`** — `ending_functional_cooperation`  
What it needs: the sound of competence without connection. Professional. A little cold. Not sad, not warm.  
Search terms: "neutral ambient loop", "professional distance music", "clean minimal ambient"

**`ending_distance_music.ogg`** — `ending_distance`  
What it needs: absence. Very little. Maybe nothing but room tone. If music, then something that sounds like it's ending before it should.  
Search terms: "sparse lonely ambient", "emotional distance game music", "quiet loss underscore"

#### SFX (one-shot, not looping)

**`chair_scrape.ogg`** — `Day4Hearing` end  
The narration says "Chairs scraped." Add: `play sound "audio/chair_scrape.ogg"` just before that line.  
Search terms: "chair scrape on floor sfx", "chair drag sound effect"

**`radio_crackle.ogg`** — `Day4Crisis` opening  
The `radio` character delivers the extraction call but there's no audio punctuation. Add `play sound "audio/radio_crackle.ogg"` before the radio line.  
Search terms: "walkie talkie click sfx", "radio static crackle", "comms channel open"

**`shuttle_arrive.ogg`** — `ending_distance`  
"A shuttle arrived." This line is silent. A distant mechanical arrival sound would earn the moment.  
Search terms: "train arrive sfx short", "transit vehicle arrival ambient", "tram stop sound"

---

### Folder structure when you're ready to package

```
game/
  audio/
    # CURRENTLY PRESENT — prologue and crash sequence
    alarm_soft.ogg
    crash_sequence.ogg
    hatch_forced.ogg
    intercom_static.ogg
    prologue_after.ogg
    prologue_soft.ogg
    rain_far.ogg
    rain_near_hull.ogg
    ringing.ogg
    skimmer_interior.ogg
    turbulence_hit.ogg
    warning_alarm.ogg

    # TO ADD — ambient/room tone
    infirmary_ambience.ogg
    institutional_room_tone.ogg
    hangar_exterior_ambience.ogg
    records_room_ambience.ogg

    # TO ADD — music underscore
    day1_morning_music.ogg
    midday_transition_music.ogg
    seminar_underscore.ogg
    ending_renewed_trust_music.ogg
    ending_cautious_trust_music.ogg
    ending_functional_music.ogg
    ending_distance_music.ogg

    # TO ADD — sfx
    chair_scrape.ogg
    radio_crackle.ogg
    shuttle_arrive.ogg
```

All audio files must be `.ogg` format for cross-platform Ren'Py compatibility. When sourcing files (freesound.org, pixabay, etc.) download or convert to `.ogg` before dropping into the folder.

---

## Priority Order for the Draft

1. **Fix SceneDefinitions.rpy truncation** + add ending image definitions (blocker — game doesn't compile)
2. **Add `default day3_joint_line_choice = ""`** to script.rpy (crash risk)
3. **Get / create ending backgrounds** (`bg_ending_walkway`, `bg_ending_quiet_room`, `bg_ending_transit_platform`)
4. **Remove duplicate image definitions** in PrologueDefinitions.rpy
5. **Add pauses** to Day3Seminar conduct exchange and Endings hand-touch moments
6. **Source music for endings** — the four endings are completely silent and they're the emotional payoff
7. **Source seminar underscore** — Day3Seminar is the dramatic hinge with no audio
8. **Source ambient room tones** for Days 1–4 institutional scenes
9. **Add `stop ambience`** at top of renewed_trust and cautious_trust endings to clear crisis rain
10. **Add sfx** (chair_scrape, radio_crackle, shuttle_arrive)
