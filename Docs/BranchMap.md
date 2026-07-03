# Branch Map & Endstate Analysis — *What We Left There*

Generated from a full simulation of the shipped scripts (all axis math ported 1:1 from the
`.rpy` files and `RelationshipRuntimeCompat.rpy` / `RelationshipOutcomeLogic.py`).
200,000 uniform-random playthroughs plus exhaustive Day-4 enumeration over 4,000
pre-hearing states, plus authored anchor paths.

Axes: **t** trust · **w** warmth · **br** boundary_respect · **mi** motive_intelligibility · **sr** shared_reality.
Baseline at prologue init: t .50 / w .50 / br .70 / mi .50 / sr .75.
Ending = weighted nearest-centroid over all five axes, then the record cap (below).

---

## 1. Choice map by scene

### Prologue (PrologueM1)
| Menu | Options → flag | Effect scale |
|---|---|---|
| Small talk | dense / tease / deflect / direct → `prologue_tone` | ±.01–.03 (flavor-weight) |
| Triage | secure_pilot / check_outside → `prologue_action` | ±.03–.04; check_outside also seeds briefing/tier penalties later |
| *(automatic)* | — | **Base rupture cost on every path:** t −.05, w −.08, mi −.06, sr −.14 |
| Breach | calm / order / plead / move → `rupture_tone` | calm/plead small +; move +t/+br, −w/−sr; **order −.07t −.05w −.12br −.04sr** and poisons Day 2–4 modifiers |

`rupture_tone` is the single most consequential choice in the game (see §3).

### Day 1 Morning (Asuka)
Two menus → `day1_morning_jack_response_1/2` ∈ {doubt, defensiveness, doubling down, shutting down}.
No direct axis effects; feeds the briefing pre-block deltas, reception-tier scoring, and option gating:
generous framing gated off if both responses ∈ {doubling down, shutting down}; contained gated off if either = doubt;
procedural-move options and calm-leaf selection keyed to doubt/doubling.

### Day 1 Briefing (Vale)
Pre-block: automatic deltas keyed to `r2` × `rupture_tone` × `prologue_action` (full-shutdown variant is strictly negative, −.04…−.08 t).
Then `day1_briefing_describe_choice`:

| Choice | Sub-tree | Reception |
|---|---|---|
| defer | — | tiered on current trust (≥.45 / ≥.35 / else): +.04t+.05br / +.02t−.03w / −.03t−.05w−.04br |
| generous *(gated)* | leaf: no / same_call_yes / same_call_no / no_right_answer / unknown / standard | table-driven; same_call_no is the biggest single briefing gain (+.065t +.09mi +.115sr), no_right_answer the biggest loss (−.11t −.11mi) |
| shared_split | stop-reason inside if tier warm/moderate | tier table (warm +.04t+.08sr … hostile −.08t−.08br) |
| factual | — | strictly negative at all tiers (−.025…−.12 t) |
| contained *(gated)* | wrong-reason: split_hold / conditions / triage / left_alone / already_outside | framing table negative; reason mostly +mi/+sr except already_outside (all-negative) |
| procedural | leaf by tone; move-tone has its own menu | framing −t/−br but **+mi/+sr at most tiers**; move_not_responsible_bad is the worst line in the game (−.14t −.12w −.14br) |
| *(stop menu)* | judgment / cabin_hold / alone / no_answer — fires whenever not already answered | cabin_hold/alone positive; **order+alone = performed-care backfire** (−.06…−.12 across axes); no_answer −t−mi |

Reception tier (warm→hostile) is scored from prologue_action, rupture_tone, both morning responses, prelude tone, and current trust — the interpretation layer in action.

### Day 2 (Callback → Interstitial)
`day2_interstitial_choice`: truth / care / boundary / silence.

- **truth** (site w/ Raven): conclusion flag; private conclusions move little (t +.015–.03, mi +.02–.05, sr +.025–.06). `iria_was_right` arms the Day-4 grounded revision.
- **care** (supply hall): approach = check_in / search_update / briefing-keyed option / **forgive** / honest (+ optional second beats). Honest and the briefing-keyed walkbacks earn +.03–.06; **forgive: −.05…−.07 across five axes**, worst under order.
- **boundary** (Eli): +.03br for any message; understand/sorry/wish_stayed small +, **forgive-via-Eli negative**, not_angry flat; order-tone suppresses nearly everything.
- **silence**: zero deltas. The day simply costs nothing and earns nothing.

### Day 3 Evening (Yuki)
Four menus; **no axis effects** (deliberate — it is the strategy scene).
`day3_search_response` (flavor), `day3_jack_self_assessment` (arms the "wrong" grounds for an ungrounded Day-4 revision), `day4_hearing_approach` (flavor beat at hearing open).

### Day 4 Hearing (Vale presiding)
| Beat | Flag | Range |
|---|---|---|
| CP1 reasoning | clear_defense (0) / reasoned_defense (+.04–.05mi, +.02–.03sr) / uncertain (−.02…−.06t −.07mi vs clinical Day 1) / minimum (−.04mi) | |
| Judgment on Iria | `day4_iria_judgment`: violation (+.05mi +.02sr **−.07w −.03t**) / split (+.08sr +.06mi) / endorse — coherent iff CP1 was not a defense (+.07t +.06sr +.05mi; incoherent −.05t −.07mi) / decline (−.06mi) | biggest single positive/negative levers of the act |
| Amendment (uncertain only) | yes (+.03mi) / context (−.04mi −.02t) | |
| CP3 closing | nothing / reaffirm (+.02–.04mi) / full_revision — **grounded** (truth + iria_was_right): +.08t +.09sr +.08mi; day3="wrong": +.02t −.02mi; thin: −.02t −.04mi / apology (−.04mi −.02t, venue misread) | grounded revision = strongest single repair event in the game |
| Late-arc coherence | care→defense→condemn (−.04t −.04mi); care→split (+.02/+.02); private-conclusion mismatch (−.05t −.06mi); fully aligned (+.02/+.02); split residue (+.03sr +.02t) | words-vs-deeds pattern checks |

### Endings derivation
- **jack_institutional_standing**: amended_with_grounds / amended_unclear / inconsistency_flagged / cleared / noted (from CP1+CP3).
- **iria_institutional_standing** ← judgment: violation→**severe** (field term suspended) / split→**mitigated** / coherent endorse→**endorsed** / else→**on_file**.
- **Cap**: axes may say RENEWED_TRUST, but if Iria's standing is on_file or severe (Jack never put her reasoning on record, or condemned her), the ending demotes to CAUTIOUS_TRUST.
- Scene variants: renewed has endorse- and split-keyed dialogue (exactly the two standings that survive the cap — consistent); distance has three registers — hostile (jack inconsistency_flagged), cold-respect (iria severe), flat-mutual (else). All three reachable.

---

## 2. Endstate landscape (200k uniform-random runs)

| Ending | Share |
|---|---|
| FUNCTIONAL_COOPERATION | **58.8%** |
| CAUTIOUS_TRUST | 30.3% |
| RENEWED_TRUST | 5.5% |
| DISTANCE | 5.4% |

Cap demotions (axes said renewed, record said no): **4.1%** of all runs — the cap is doing real work.

By rupture tone (renewed / cautious / functional / distance):

| tone | RENE | CAUT | FUNC | DIST |
|---|---|---|---|---|
| calm | 7.6 | 38.0 | 54.2 | 0.2 |
| plead | 8.3 | 48.7 | 42.8 | 0.2 |
| move | 6.1 | 24.9 | 68.8 | 0.1 |
| **order** | **0.0** | 9.5 | 69.2 | **21.3** |

By hearing judgment: split is the only judgment with a large renewed share (14.5%); violation and decline zero out renewed (the cap).

**Day-4 swing:** holding everything before the hearing fixed and enumerating all 80 hearing
combinations — the hearing changes the ending in **57.2%** of playthroughs (3+ endings
reachable in 4.8%). The climax carries real weight.

Most common endstate triples: functional/cleared/on_file (11.2%), cautious/cleared/on_file (6.5%), functional/cleared/severe (6.4%).

---

## 3. Anchor paths

| Path | Ending | Standings (J / I) | Final axes (t/w/br/mi/sr) |
|---|---|---|---|
| Firm hold, condemn (order, silence, clear_defense, violation, nothing) | FUNCTIONAL | cleared / severe | .24/.30/.40/.55/.73 |
| Firm hold, split judgment (same + split, reaffirm) | CAUTIOUS | cleared / mitigated | .29/.37/.40/.57/.82 |
| Firm + generous (calm, defer, care-honest, reasoned_defense, split) | **RENEWED** | cleared / mitigated | .73/.54/.75/.77/.88 |
| Conversion (truth→iria_was_right, uncertain+amend, endorse, grounded revision) | **RENEWED** | amended_with_grounds / endorsed | .84/.61/.71/.73/.93 |
| Waffler (order, shutdown, factual, forgive, uncertain+context, apology) | **DISTANCE** | inconsistency_flagged / endorsed | .03/.01/.30/.03/.38 |
| Cold competent (move, silence, minimum, decline) | FUNCTIONAL | noted / on_file | .29/.31/.61/.31/.65 |

Both renewed routes exist by design: you can reach it **without ever renouncing the hold**
(split judgment) or **through evidence-grounded conversion** — and not through flattery.

---

## 4. Findings & flags

1. **DISTANCE means "illegible Jack," not "firm Jack" — accepted as design.** The distance
   centroid demands low mi/sr, but standing firm *raises* legibility, so every firm-but-cold
   path lands FUNCTIONAL (they understand each other; no warmth). Per design decision
   (2026-07-03): the canonical firm-hold ending **is** FUNCTIONAL_COOPERATION — distance
   without animosity. DISTANCE proper is reserved for the illegibility/animosity paths
   (waffling, "I forgive you," no_answer), which is where its hostile dialogue registers live.
2. **Endorse-coherence waffler exploit — FIXED.** Coherence is now revoked if Jack endorses
   Iria and then refuses to amend his own uncertain account ("adding context, not amending");
   Vale names the conflict on record and Iria's standing falls to on_file (standard reprimand).
   Verified: the waffler path now ends inconsistency_flagged / violation_on_file, while the
   grounded conversion path (uncertain → amend → endorse → revision) still reaches
   RENEWED_TRUST with the endorsed standing.
3. Renewed is appropriately rare (5.5% random; requires deliberate play) and **gated exactly
   as designed**: no order rupture, plus split or coherent endorse on record. The cap fires
   on 4.1% of runs — players who repaired privately but never publicly get cautious, which
   is the thesis point.
4. Order-tone is the game's true fork: it zeroes renewed and produces 4× the distance rate.
   That is one prologue click; everything after it is fighting uphill, which reads as intended
   rupture-severity but is worth surfacing in playtesting.
5. Day 3 sets three flags but only `day3_jack_self_assessment` ever changes numbers (via the
   ungrounded revision). Fine as a strategy scene; noted for completeness.
