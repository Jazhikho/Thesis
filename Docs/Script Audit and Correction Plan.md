# Script Audit and Correction Plan
## *What We Left There* — Full Script Review

**Purpose:** Address professor feedback that (1) Asuka and Yuki function as a Greek chorus delivering gnomic thematic commentary rather than as real people; (2) Jack and Iria start too mature for their age and show no visible growth; (3) the script editorializes and tells the reader how to feel rather than showing events and trusting the audience. The thesis goal is eudaimonic play — reflection, not optimization. The current script forecloses reflection by explaining too much.

**Thesis alignment note:** The prospectus argues that repair-centered design produces meaningful play because it forces players to *interpret* harm, motives, and boundaries rather than optimizing a score. If the narrator and secondary characters are already doing that interpretation work aloud, the player is not being invited to do it — they are being told the answer. That is exactly the optimization logic the thesis is arguing against, just expressed in prose rather than in a meter.

---

## Cross-Cutting Problems

These appear in every scene and should be corrected systematically, not just scene by scene.

### 1. Narrator editorializing

The narrator frequently steps outside the events to tell the reader what a moment means, how the characters feel, or what the significance of an exchange is. This is the most pervasive problem.

**Examples to cut or rewrite:**
- `"His cloak of duty hung around him, a second skin. A natural leader, however reluctantly."` — This is character analysis, not narration. Show shoulders. Show silence. Let the reader conclude.
- `"Later, both of them would remember this differently. Not the crash. The choice."` — This is a thesis statement about the story, delivered by the narrator.
- `"That landed harder than either of them wanted it to."` — The narrator is describing the emotional impact of a line the player just read. If it landed, they felt it. If they need to be told it landed, it didn't.
- `"The room went still."` — Used four or five times across scripts as a signal that something significant just happened. Once is fine. Repeated, it becomes direction.
- `"It was not forgiveness. It was not even peace. It was two people who had learned, through four days of damage and repair, that they could still build something that held weight when it mattered."` — This is the academic paper leaking into the script. "Four days of damage and repair" is the thesis vocabulary.
- `"The verification was not suspicion. It was care."` — The narrator is glossing what happened for the reader.
- `"That was not a compliment. It was an observation about what thinking looks like when it still has not reached agreement."` — The narrator explains how to read Cooper's line.

**The rule:** Narration describes what is happening — physical action, setting, observable behavior. It does not tell the reader what a moment means, how to feel about it, or what the significance of an exchange is. If the moment doesn't land without the gloss, rewrite the moment, not the gloss.

---

### 2. Choice menu framing that editorializes

Several choice menus use framing text that directs the player before they choose:
- `"The most consequential decision in the game."` — Meta-commentary. Cut it.
- `"The emotional core of the scene."` — Cut it.
- `"Would he?"` — Fine; this is neutral. But `"How does Jack read Iria's decision to leave."` sets up the stakes in a way that signals to the player what the question is *about*.

**The rule:** Menu framing should describe what the moment is, not what it means. `"Jack's response to Iria's admission"` is fine. `"The emotional core of the scene"` is direction.

---

### 3. The age problem — over-maturity throughout

Jack and Iria are 19 years old, three days after a transport crash, sleep-deprived, traumatized, under institutional review, and processing a missing friend. Real people in this situation are not more eloquent about their own feelings — they are *less* eloquent. The precision of their self-analysis is a tell.

**The specific problem:** Both characters know exactly what they failed to do, why it failed, and how to articulate it. Jack's "I made it sound like staying was the only answer. Like the hold was done." is a precise, well-formulated acknowledgment of failure — which is fine in Day 3 after three days of processing. But the Day 1 Morning choices offer "Maybe she was right to go out" as Jack's first response, which requires him to have already done emotional work he hasn't had time to do.

**What 19-year-olds in crisis actually do:**
- Are precise about irrelevant things and vague about the important ones
- Repeat themselves without noticing
- Say something and walk it back immediately
- Get angry when they meant to be measured
- Make bad-timing jokes as stress release
- Are more vulnerable to pushiness from people they trust
- Lose words at critical moments
- Think they've processed something and discover they haven't when they open their mouth
- Don't have vocabulary for what they're feeling and reach for inadequate words

The early Jack should be more opaque to himself, not less. The growth arc is: from opacity (can't say it right, can't even think it right) to earned clarity (the seminar worksheet). Right now both ends are clear, so there's nothing to travel.

---

### 4. Growth arc — structural problem

**Current state:** Jack is self-reflective from the first scene. In Day 1 Morning, the doubt choice has him say "Maybe she was right to go out" before he's had time to reach that thought. The narration around him is consistently lucid about his emotional state.

**What growth requires:** He has to start in a place where he genuinely cannot see the full picture — not because he's stupid but because he's in crisis, processing something he was certain about until about twelve hours ago. The early Jack should be *more* defended, not more open. The opening should feel more like someone holding a position they're not sure of yet, not someone already questioning it.

**Iria's growth:** Iria needs to be more opaque earlier too. Her anger in the prologue is justified and right. But after the crash, her certainty — the precision of her grievances — is too clean. Real anger this raw is messier, less well-formulated. She should be harder to read in the early scenes, which makes her admission in the seminar more earned.

---

## Scene-by-Scene Audit

### Prologue (PrologueM1.rpy)

**What works:**
- The crash argument itself. Especially the `"Go fuck yourself."` line and `"You're not the boss of me, Jack. You are not my *anything*."` — raw and age-appropriate.
- `"Nobody leaves the cabin."` / `"She is out there."` — the rhythm of the rupture is good.
- `"The storm erased her shape almost immediately."` — clean.

**Problems:**
1. `"He didn't raise his voice. He didn't have to. Jack shoulders were always set against an invisible burden, like he'd been born bracing against wind. His cloak of duty hung around him, a second skin. A natural leader, however reluctantly."` — Cut all of this. Show him being obeyed (Mira clips the harness) and let the reader draw the conclusion. The metaphor is analysis.
2. `"Not dead."` — Iria's first line is excellent. Keep it.
3. The narrator framing around the rupture choices is generally too explicit. The choice labels are fine; the surrounding narration that describes what each choice represents is editorial.
4. The master script's fuller prologue (the pre-crash scene with banter and ease) is significantly better than the current .rpy version. The warmth between them is established by behavior — Iria closing distance, the first-years staring, Mira's pool — rather than by narration describing their relationship. Consider restoring more of that pre-crash scene. The player needs to feel what's being lost.

**Correction priority:** Medium. The crash sequence is functional. The pre-crash scene should be richer and more behavioral.

---

### Day 1 Morning (Day1Morning.rpy) — ASUKA SCENE

**What works:**
- Asuka's physical entrance (too fast, jacket over shoulder, drops into the chair). This is behavioral and reads right.
- The Mira moment: `"she'd talk when she shoulda been listening, and her field notes were better than mine, which pissed me off"` — this is real. She stops herself and keeps going. Good.
- The punch at the end.
- `"Don't do the nice voice. I'll start crying and then I'll have to kill ya."` — Perfect.

**Problems:**

1. **The choice structure presupposes self-awareness Jack doesn't have yet.** The four options — doubt, defensiveness, doubling down, shutting down — are labeled correctly for Jack's arc. But the *doubt* option requires Jack to already have processed enough to say "Maybe she was right to go out." It's hour one. He hasn't slept. He hasn't been alone since the crash. He hasn't had time to reach that thought. The doubt option should feel more uncertain and less fully formulated.

2. **Asuka as a sounding board rather than a person.** Her sequence of questions — "They find Mira?", "And Iria?", "She find anything?", then "Talk to me. Whacha think she was thinking?" — is structured like a therapy session. She's gathering information so she can challenge Jack. Real Asuka would be messier. She'd be more emotionally activated. She'd probably say something that accidentally cuts him rather than something designed to get him talking.

3. **"Here me out, Aniki. Not sayin' ya did wrong. But... I prolly woulda gone out there too, so I get it."** This is the pivot where Asuka is supposed to complicate Jack's account, but it comes too smoothly. This moment should feel like a mistake on her part — she's trying to help and she's slightly getting it wrong, not deliberately introducing a counterpoint.

4. **Her closing speech:** `"Ya don't owe anyone anythin'. But ya also don't get to just— ya know?"` — This is almost an aphorism. It's the kind of thing you'd find in a self-help book. A 19-year-old even a very sharp one would not deliver this. She'd be rougher, probably angrier, and less articulate.

5. **"Somebody's gotta cover it."** — the Mira moment where she stops herself is the best thing in the scene. This should be given more room. She is not a secondary character with a personal stake; she is a person who is grieving and covering it with motion. Let her fail to cover it a little more.

**Correction priority:** High. This scene needs the most work. Asuka needs to be less of a structured interlocutor and more of a person who is angry and scared and not sure what to do with it.

**Specific rewrite targets:**
- Jack's first choice options should be rawer — not "Maybe she was right to go out" (too processed) but something vaguer, less framed. The doubt should feel like uncertainty, not gentle concession.
- Asuka's pivot moment ("I prolly woulda gone out there too") should land as slightly the wrong thing to say, not as careful wisdom.
- Her closing speech needs to sound like an interrupted sentence, not a formulated thought.
- Let her Mira grief interrupt the scene more substantially.

---

### Day 1 Briefing (Day1Briefing.rpy)

**What works:**
- Vale. His voice is exactly right throughout. `"Do not confuse conviction with clarity."` is the kind of thing an institutional figure actually says and it works because it's Vale's job to say it, not a secondary character doing thematic commentary.
- Iria's statement: `"She moved because Santos was one of ours and she thought delay meant losing her."` / `"That is closer than reckless."` — sharp exchange, character-true.
- `"He didn't answer for a second. His hands were flat on the table."` / `"Because I didn't know what else to do."` — this is the best Jack line in the script. Cut nothing around it.
- `"Neither yielded first. Then both pulled back."` — this is good behavioral narration.

**Problems:**

1. `"That landed harder than either of them wanted it to."` — Cut. Iria's `"He did."` already lands. You're double-scoring it.
2. `"The room went still."` before Vale's final question — editorial. Cut.
3. `"Iria took the packet and stepped away from the table. Jack waited until she had already reached the door before he moved."` — good. `"Neither of them looked back."` — this is pushing the moment just past where it should end. Cut the last sentence.
4. The `safety_officer` character is being called in a scene where the variable `day1_morning_jack_response_1` and `day1_morning_jack_response_2` are referenced but those are from Day 1 Morning. The continuity of this flag is fine, but there is a line that references `safety_officer` as presiding alongside Vale, and later one line uses `safety_officer` when it should be `vale`. This is a mechanical error that needs checking.

**Correction priority:** Low-medium. This scene is close to good. Trim the editorial narration and the last line. The dialogue itself is strong.

---

### Day 2 Callback (Day2Callback.rpy) — RAVEN SCENE

**What works:**
- Most of Raven's dialogue. He says things once, clearly, and stops. This is character-true.
- `"You were to her. Which is the only volume that matters right now, and you know it."` — excellent.
- `"Do not hide in paperwork and call it restraint."` — this one is close to aphorism but works because Raven is the character who says the ugly version and stops. It's one of his one-liners, not a lecture.
- The practical framing (skimmer panel, toolkit, route map) grounds the scene.

**Problems:**

1. `"You want the ugly version?"` / `"You always assume I do."` / `"Only when you are already halfway there."` — this exchange is doing too much work to characterize Raven as a truth-teller. The first two lines are good. The third is slightly aphoristic.
2. The four-option pitch Raven gives Jack is too cleanly structured: site inspection, care labor, clean move, silence. In reality Raven would present these options messier and less completely. He'd leave some of them implicit. The current framing is Raven doing the game designer's work.
3. `"Pick something, Jack. Anything. Just stop standing here pretending the workbench is a career."` — the first two sentences are good. The last clause is a little too clever.

**Correction priority:** Low. This is one of the stronger scenes. Minor polish.

---

### Day 2 Interstitials (Day2Interstitial.rpy)

**What works:**
- The care path is genuinely the best interstitial. Jack's interaction with the first-years is natural. `"Eat while it is still warm enough to pretend."` is good. Iria's allergy information is excellent.
- The boundary path with Eli: `"That was small." / "Small is not the same as useless."` — Eli's two lines are the most efficient characterization in the script. Perfect.
- The truth path with Raven at the site: `"And she was not wrong that time mattered." / "There it is."` — this is the scene where Jack earns the concession, and it works because it comes from ground truth rather than from someone pressuring him.

**Problems:**

1. The silence path: `"Yuki had a way of saying true things so quietly that arguing with them felt cruel."` — narrator editorial. Cut. Yuki speaks; we hear it.
2. The silence path: Yuki's two observations (`"You are not going to fix this by saying the exact correct sentence at speed."` / `"You also are not going to fix it by refusing to exist until the room is safer."`) are a little too perfectly calibrated. They describe the two failure modes the game is tracking. A student who just lost a mentee and is watching two friends damage each other would be more specific and less structural in her observations.
3. In the care path: `"Jack continued down the hall with the crate."` is a clean ending. Iria's nod is enough. Don't add narration after it.

**Correction priority:** Low-medium. Trim the narrator editorial. The silence path needs Yuki to be slightly less precise.

---

### Day 2 Support Pressure (Day2SupportPressure.rpy) — YUKI SCENE

**This is the most problematic scene in the script.**

**What works:**
- The tea opening. This is naturalistic and specific.
- `"They reassigned Mira's practicum group. I was, um— ... I was supposed to be her peer mentor this term. She hadn't signed the form yet. I keep thinking about that. The form."` — this is the one moment where Yuki is clearly a 19-year-old. The form is the wrong thing to fixate on, and she knows it, and she's fixating on it anyway. This is real.
- `"Do not rehearse speeches in here all night."` — good closer.

**Problems:**

1. **Yuki understands the game's interpretation engine.** In the truth path: `"going to the site — that looks like preparation. Like you are gathering ammunition"` — she is describing the interpretation mechanic. In the care path: `"It earns you the right to have it without her thinking you are performing"` — she is describing why care labor works as a repair strategy. In the boundary path: `"One correction followed by a seminar where you happen to sound reasonable — that starts to look like a strategy, not a conscience"` — she is describing impression management risk. These are thesis concepts in dialogue. A 19-year-old student would not articulate repair theory this precisely.

2. **`"I want this to go well, Jack. Not for the Academy. For you. And for her. Because if it does not, the version of this story where you are both just fine gets harder to maintain every day."`** — `"The version of this story"` is a writer's phrase. This is also emotionally calibrated in a way that's beyond a person who just told you she keeps thinking about an unsigned form. Either she's still raw (form) or she's in analytical mode (story versions). She can't be both equally in the same scene.

3. **Her "wrong read" per branch is too clean.** In the truth path, she's wrong in a way that's immediately identifiable as a designated wrong read. In the care path, she's wrong but Jack's internal narration explains exactly why she's wrong and almost but not quite corrects her. In the boundary path, she's wrong and Jack's narration again explains the mismatch. The wrongness is authored to be noticed but not corrected, which is a fine design choice — but it makes the wrongness feel structural rather than natural.

4. **`"Answer the question that is in front of you tomorrow. Not the whole week. Not the whole night. Just the question."`** — This is a meditation app notification. It's true, it's clean, it's useful — and it's the kind of thing you say when you've thought carefully about what advice to give, not what a stressed 19-year-old says when she picks up her binder and leaves.

**What Yuki should be in this scene:**
She is scared. She just lost her would-be mentee. She is watching two people she cares about do damage to each other. She is trying to help Jack but she's not sure she knows how. She should be *less confident* in her reads — not wrong in a designed way, but uncertain in a human way. Her perceptiveness should feel like something she's still developing, not something she already has.

**Correction priority:** Highest. This scene needs substantial rewriting.

**Specific rewrite targets:**
- The interstitial-conditional commentary should be shorter and less structurally perfect. Yuki notices something, maybe misidentifies it, doesn't immediately have the corrective analysis.
- The "story version" line needs to go. Yuki can express worry without using a writer's framing.
- The closing should be rougher. She should leave without quite having said the thing she came to say.
- Her Mira grief should surface more substantially in all four branches, not just in the opening.

---

### Day 3 Seminar (Day3Seminar.rpy)

**This is the strongest scene overall. The structural problems are smaller.**

**What works:**
- The worksheet sequence. This is excellent — practical, grounded, tense.
- `"Information failure."` / `"We were not looking at the same emergency."` / `"You were looking at the cabin. I was looking at the door."` — this is the clearest the rupture has ever been stated and it comes from the *work* rather than from characters reflecting.
- `"That is ugly enough to be true."` — best line in the script.
- Iria's admission: `"I didn't give anyone a chance to come with me. I just went."` — raw and right.

**Problems:**

1. `"neither of them moved. The room kept going around them — papers, pens, the projector clicking — and they just sat there with those two sentences between them like something that had been buried and dug up."` — `"like something that had been buried and dug up"` is editorial metaphor. Cut the last clause. The previous narration is enough.

2. `"Walking back through the corridor, the story he had been telling himself about the crash felt different. He was not sure how. He was not sure when it changed."` — the first sentence is good and specific to Jack. The second and third explain the first unnecessarily. If it felt different, we understand he doesn't know how or when. Cut the two clarifying sentences. Or if you want to keep the uncertainty, let it be more concrete: not "he didn't know how it changed" but a specific moment he reaches for and can't quite hold.

3. `"The most consequential decision in the game."` — this label on the joint-line menu should be cut. Let the player feel it, not be told it.

4. `"He had not planned to say that."` — after Jack says Iria wasn't wrong that time mattered. This is editorial. The surprise is in the moment. Cut.

**Correction priority:** Low. This scene is close to excellent. Surgical cuts only.

---

### Day 4 Hearing (Day4Hearing.rpy)

**Cooper must be removed from the faculty role.** See CLAUDE.md. The hearing needs either an unnamed faculty officer or a distinct faculty character. This is a structural correction before anything else.

**What works:**
- The state-gated Iria responses are strong. The difference between `"He took charge. I didn't agree with what he did with it, but... yeah."` and `"He decided he was in charge and then he stood in my way."` is felt, not explained.
- The closing corridor exchange: `"That was not nothing. What you said in there."` — excellent. She leaves before he can answer. Don't add narration after.

**Problems:**
1. `"That was not a compliment. It was an observation about what thinking looks like when it still has not reached agreement."` — Cut. The reader can parse Cooper's line.
2. `"That was aimed at Jack and they both knew it."` — Cut. We know.
3. `"She did not turn around. He did not call after her. The corridor emptied between them."` (the low-trust version of the closing) — `"The corridor emptied between them"` is editorial. Cut the last sentence. `"She did not turn around. He did not call after her."` is the ending.

**Correction priority:** Medium. Plus the structural fix for Cooper.

---

### Day 4 Care Labor (Day4CareLabor.rpy)

**What works:**
- The alongside path is excellent. The flinching stopping, the pen handoff, `"Normal speed, not fast. That was something."` — this is the best behavioral narration in the script.
- `"Somewhere around the third crate, the flinching stopped."` — clean.
- The distance path: `"Or maybe the difference between those two things had collapsed and he did not want to find out which side he was standing on."` — this is good interior voice. Slightly over-written but earns itself.

**Problems:**
1. `"Because their hands knew how to work even when the rest of them didn't know how to talk."` — The first part of this sentence is the good version. The explanation (`"even when the rest of them didn't know how to talk"`) is editorial. Consider: just `"Because their hands knew how to work."` Let the reader complete it.
2. The prepare path is weak — it's entirely internal monologue that tells us Jack is stuck but doesn't show us what stuck looks like from the outside. This path is the most AI-written-feeling. Consider giving it one concrete external beat.

**Correction priority:** Low. Small trims.

---

### Day 4 Crisis (Day4Crisis.rpy)

**What works:**
- The four-variant structure. The differences between coordinated, cautious, functional, and distant are well-written and behaviorally distinct.
- `"She said it like a fact, not a wound. He heard it the same way."` (in the coordinated path) — this is good behavioral narration.
- The functional path: silence that is "efficient, not hostile" — this is the most precise description of what functional cooperation without warmth feels like.

**Problems:**
1. `"Four days ago, this moment would have been an argument about who moved first."` — This is the narrator doing character retrospection for us. Cut it or move it into Jack's head more naturally. If you keep it, make it messier: something like `"Four days ago he would have led with 'what do you need.'"` Something specific.
2. `"It was not forgiveness. It was not even peace. It was two people who had learned, through four days of damage and repair, that they could still build something that held weight when it mattered."` — This is the thesis statement. It's telling the reader what the game demonstrated rather than trusting the demonstration. Cut it or drastically trim it. The coordinated path ending should be the skimmer launching and them watching it. That's the ending.
3. `"Later. The staging room had emptied. The rain had not stopped. The comm reported the recovery team was safe. Jack stood on the covered walkway and let the sound of the water fill the space where the adrenaline had been."` — this is good. But then: `"The last time weather and an emergency had collided, she had disappeared into the dark and he had stayed behind. Tonight had been different."` — the final sentence is editorial. `"Tonight had been different."` is the narrator underlining the arc. Cut it. End on the rain.

**Correction priority:** Medium. The thesis-statement paragraph must go. Other trims are small.

---

### Endings (Endings.rpy)

**What works:**
- `"None of them were Mira."` — devastating and clean. Keep exactly as-is.
- `"We're here. Standing next to a box of relay parts. Not fighting. Not done."` — excellent.
- The functional cooperation corridor exchange. The smallest and most honest of the endings.
- The distance transit platform. `"Neither of them moved."` repeated is the right choice.
- `"The search continued."` as the repeated line through all four endings. Right.

**Problems:**
1. `"It was not the same as before the crash. It was not going to be. But it held."` — the double `"But it held."` with the repetition feels forced. It's trying to make the moment land with emphasis rather than trusting the moment. Cut the repetition.
2. `"It was not what either of them had wanted. It was what they had allowed. And in time, they would learn to call it something that sounded less like failure and more like the truth."` (distance ending) — `"In time, they would learn to call it something"` is editorial projection into the future. Cut it. End on `"It was what they had allowed."` That's the ending.
3. The renewed trust ending: `"It was not the same as before the crash. It was not going to be."` is good. But the ending should end on the thermos handoff, the hands touching. The narration after is unnecessary.

**Correction priority:** Low. Surgical.

---

## Growth Arc — Structural Corrections

The professor's concern that Jack and Iria show no growth across the script requires corrections at the *structural* level, not just line-level edits.

### Jack's arc as it should read:

- **Prologue:** Certain. Acts on conviction. The "No" that means "not yet" — but *he does not know yet that it means "not yet."* He believes it's no.
- **Day 1 Morning:** Defended. Shutting down or doubling down should feel more natural here than doubt. The doubt option should cost more — be more resistant, require Asuka to work harder to get there.
- **Day 1 Briefing:** First crack. `"Because I didn't know what else to do."` — this is the moment. Keep it unadorned.
- **Day 2:** Processing. He goes out to the site, or he does the care work, or he makes the correction — but he doesn't know why exactly. He acts before he understands.
- **Day 3 Seminar:** Surprise. He writes down a sentence that was not what he planned to write. The growth here should feel like something that happens to him, not something he performs. The narration should reflect that he didn't expect to say what he said.
- **Day 4:** Consolidation. The crisis reveals what has actually changed. Not explained — demonstrated.

### Iria's arc (as visible through Jack's POV):

- **Prologue:** Clear-eyed about what Mira needs. Clear-eyed about Jack's hypocrisy. Not yet able to see what she failed to do.
- **Day 1 Briefing:** Controlled. Still certain she was right. But something shifts when Jack says `"Because I didn't know what else to do."` — her response of `"He did."` (confirming his triage work) is the first thing she gives him. It should land as a surprise to her too.
- **Day 3 Seminar:** Her admission (`"I didn't give anyone a chance to come with me. I just went."`) should not come easily. It should be the hardest thing in that room for her to say.
- **Day 4 Hearing / Crisis / Ending:** What she's become should emerge from what she does, not from what she says she's become.

### The fix:

The current script's early scenes are written with the ending already known. Narration in Day 1 reflects on Jack's emotional state with a clarity he could only have at Day 3. Strip the early narration down to what he can actually observe and experience in the moment. He notices things, but the *meaning* of what he notices should be unclear to him — and therefore unglossed by the narrator.

---

## Thesis Alignment

The prospectus argues that repair-centered design produces eudaimonic play because it invites interpretation. The paradox of the current script is that it *explains its interpretation* — which converts it back into the approval-seeking structure the thesis is criticizing.

**The practical test for any narration line:** Does this line do interpretation work the player should be doing? If yes, cut it.

**The practical test for any secondary-character line:** Is this character delivering wisdom that serves the narrative design, or saying something that serves *their* situation? If wisdom, rewrite as situation.

**The practical test for any Jack/Iria line:** Would a 19-year-old, sleep-deprived, three days post-crash, say this? Not "could a thoughtful person say this" — *would this specific person say this, right now?*

---

## Player Choice Range and Downstream Consequences

This section addresses a related problem: even where choices exist, the available options don't fully represent the realistic range of who Jack is. Some options are too emotionally processed for where he is in the story. And the downstream effects of those choices — how they ripple into later scenes — are currently too muted to be felt.

### What a Realistic Range Looks Like

Jack is 19, sleep-deprived, operating from a Tảu framework that values deeds over words and conviction over uncertainty, raised by a man who once defected from institutional service and was vindicated — which means Jack has a template for "sometimes the system is wrong" but also has absorbed the cost of that choice. He is not sentimental. He is not a talker. His stress response is to manage, not to process.

A realistic range for Jack across the story's choice points includes:

**The Jack who is still certain he was right.** Not as a villain, not as someone who needs to be corrected — as someone who genuinely has a case. This Jack is harder to write because the story has to take his position seriously rather than setting it up to be dismantled. His certainty should feel earned, not defensive, even when it costs him something.

**The Jack who retreats into task mode.** When pushed on something he can't process yet, he pivots to logistics, to the next thing, to what needs doing. This is not avoidance as a character flaw — it's his survival mechanism and it's often genuinely useful. A version of Jack who manages to be present and productive without opening up at all is a legitimate player expression and should produce its own consequences.

**The Jack who gets it wrong by trying.** He says something meant to be honest that comes out as an accusation. He offers something meant as connection that lands as dismissal. He tries to name what happened and uses the wrong words. This is the most realistic Jack — the 19-year-old who is not yet good at this — and it is currently underrepresented in the choice set.

**The Jack who gets angry.** His temper has a long fuse but when it goes, it goes. There are moments in the script — particularly in the briefing room and the seminar — where a Jack who is genuinely angry rather than controlled-and-precise is a realistic option. Anger is not a wrong choice; it's a choice with consequences.

**What should not be on the menu in early scenes:** A Jack who has already formulated his emotional understanding of what happened and can articulate it cleanly. That Jack exists by Day 3. He does not exist in Day 1 Morning, twelve hours after the crash.

### Downstream Consequence Visibility

The current system tracks `day1_morning_jack_response_1` and `day1_morning_jack_response_2` and uses them to modify a few lines in Day 1 Briefing. This is correct in principle but the effects are too subtle — a line variation the player might not even notice. The consequences of who Jack is in early scenes should compound visibly into later ones.

**How this should work, scene by scene:**

**Day 1 Morning → Day 1 Briefing**
Jack's state entering the briefing should visibly reflect where he left Asuka's conversation. If he doubled down, he is tighter, more formal, answers faster and with less room. If he showed doubt, he hesitates more, is more careful with language. If he shut down, the briefing room is the first place he has to actually speak, and it shows. Vale notices. The current script has flag-based variants for a couple of these, but they're narrow. Expand them.

**Day 1 Morning → The moment `"Because I didn't know what else to do."` is available**
This is the most honest thing Jack says in Act 1. It should be harder to reach if he doubled down in Day 1 Morning. Not gated entirely — but if he spent the morning insisting he was right, Vale asking "why stand there?" should not produce that answer naturally. It should cost something to get there. If he doubled down, he might say "I was buying time" — which is also true, also honest, but less raw. The rawest version should be reserved for a Jack who has already cracked once with Asuka.

**Day 2 (Raven / Yuki) → Day 3 Seminar**
If Jack spent Day 1 defending himself and Day 2 maintaining distance, the seminar admission ("I made it sound like staying was the only answer") should be more of a surprise — to him and to the player. If he showed doubt early and spent Day 2 working alongside Iria, it should still matter but feel more like a continuation than a rupture in his self-narrative. The scene is currently written with one emotional register regardless of path. Flag-based variants could differentiate this.

**Day 3 Seminar → Day 4 Hearing**
Iria's state-gated responses to Cooper's question are already the best use of this pattern in the script. Jack's should work similarly. A Jack who admitted he didn't know what else to do in Day 1 and then wrote the shared-picture joint line in Day 3 can plausibly say "I would have gone with her" in the hearing. A Jack who doubled down most of the way and barely got the joint line signed should not be able to produce that without it costing him something visible — a pause, a reframe, not a clean delivery.

**Day 4 Crisis → Endings**
The four crisis variants already do this well. The endings are also good. The weak link is the middle: Day 2 and early Day 3 don't differentiate Jack's trajectory clearly enough that the crisis variants feel earned rather than arbitrary.

### Specific Choice Set Revisions

**Day 1 Morning — Asuka scene (Choice 1: how Jack reads Iria's decision)**

Current options: maybe she was right / defensiveness / doubling down / shut down.

Problems: "Maybe she was right" requires Jack to have processed too much. "Defensiveness" and "doubling down" are close to each other. "Shut down" is correct but the dialogue version is too clean ("Nothing to say" is a full sentence — shutting down looks more like not finishing sentences).

Proposed range:
- **"She was trying to get to Mira."** (factual, not evaluative — he says what she was doing, not whether she was right. This is Jack's default: action, not judgment. Asuka has to push harder to get him to go further.)
- **"She thought I was wrong."** (also factual, slightly defensive — he characterizes it as her disagreeing with him rather than her being driven by Mira. Asuka can push on this.)
- **"I'm not going to talk about what she was thinking."** (a genuine refusal, not philosophical shutting down — he's protecting himself from having to say something he's not ready to say)
- **"She was right to go."** (this is the already-processed option — moved from first position to last, and should cost Asuka more work to get there, or should come out and immediately be complicated: "She was right to go. I still would have stopped her." That second sentence is real Jack.)

**Day 1 Morning — Asuka scene (Choice 2: how Jack thinks Iria reads him)**

Current options: chose cabin over Mira / hid behind procedure / keeping everyone alive and she hated him for it / just in the way.

Problems: "keeping everyone alive and she hated him for it" is the generous version Jack gives himself — which Asuka then challenges as either generous or stupid. "Just in the way" requires too much self-diminishment. These options should feel more like competing instincts than ranked frames.

Proposed range:
- **"That I stood there and let her leave."** (specific, physical — not evaluative. He says the thing she saw, not what it meant.)
- **"That the hold was more important to me than Mira."** (this one stings to say — it's what he's afraid she thinks, and saying it aloud is revealing. Asuka's response should be uncomfortable, not smooth.)
- **Leave it alone.** (don't answer — this should be a genuine no-answer, not "I don't know" as an articulate response. Just: he doesn't pick up the thread.)
- **"That I was right."** (the hardest, most defended version — he thinks she read him correctly and he's not sure how to feel about that)

**Day 1 Briefing — Choice 1: How Jack describes Iria's decision to Vale**

Current options are actually reasonable. The problem is the dialogue, not the options. Keep the four options but rewrite the dialogue so Jack sounds less like he's giving a deposition and more like someone trying to get the words right in real time.

**Day 3 Seminar — Choice: Response to Iria's admission**

Current: validates urgency / reasserts safety / "I know" / accuses her of making it impossible to help.

The accusation option ("You made it impossible to help you") is the most realistic Jack option in the set and produces the sharpest exchange. It should stay. But the "I know / enough to write it down" option is too evasive — it sounds measured. Consider: **"Yeah."** Just that. One word. No explanation. It's the Jack who has run out of the right words and is saying the truest thing he can manage.

**Day 4 Hearing — Choice: What Jack would do differently**

"I would have gone with her" is the most honest and should be available, but should feel costly — a longer pause in the delivery, something in the narration that shows it surprised him to say it. Currently it reads as a polished answer. If this is reached after a path where Jack was defending himself most of the game, it should land differently than if reached after a path where he's been showing doubt since Day 1.

### The General Rule

Every choice set should contain:
1. At least one option that is genuinely not the "right" answer and is not presented as wrong — just as who Jack is right now.
2. At least one option that costs him something to say — where the dialogue itself feels like effort, not fluency.
3. No option that requires him to have already done the emotional work the story is supposed to help him do.

The consequences of these choices should be visible enough that a player replaying the game can see how a different Jack produces a different room by Day 4.

---

## Correction Priority Summary

| Scene | Priority | Key Issue |
|-------|----------|-----------|
| Day 1 Morning (Asuka) | **Highest** | Greek chorus function, Jack's premature self-awareness, Asuka too structured |
| Day 2 Support Pressure (Yuki) | **Highest** | Articulates the thesis in dialogue, functions as briefing officer |
| Day 4 Crisis | **High** | Thesis-statement paragraph, editorial narration of the arc |
| Prologue (pre-crash) | **High** | Thinner than master script; character analysis in narrator |
| Day 3 Seminar | **Medium** | Mostly excellent; surgical editorial cuts |
| Day 4 Hearing | **Medium** | Cooper structural error + editorial lines |
| Day 1 Briefing | **Medium-Low** | Close to good; specific editorial lines |
| Day 2 Callback (Raven) | **Low** | Minor polish; Raven mostly works |
| Day 2 Interstitials | **Low** | Trim narrator editorial in silence path |
| Day 4 Care Labor | **Low** | One editorial sentence; prepare path needs a beat |
| Endings | **Low** | Surgical cuts; distance ending's final sentence |

---

## What Not to Change

Some things that might look like problems are working correctly:

- The rupture argument in the prologue — raw and right. Don't smooth it.
- `"Because I didn't know what else to do."` — perfect. Don't touch it.
- `"That is ugly enough to be true."` — perfect.
- `"That was not nothing. What you said in there."` — perfect.
- `"None of them were Mira."` — perfect.
- Eli's two lines — perfect.
- The four crisis variants — the behavioral distinctions are right.
- The functional cooperation ending — the most honest of the four. Don't make it warmer.
- `"Normal speed, not fast. That was something."` — keep it.
- Vale's voice throughout the briefing — exactly right.
