# Relationship Repair System Specification
## Revised Draft

## 1. Purpose

This document specifies a relationship system for a narrative game that models **rupture, repair, interpretation, and persistent relational outcomes** without collapsing relationship change into a single approval meter.

The target design problem is not “how do we simulate all relationships,” but rather:

- how to represent repair as an **interpretive trajectory** rather than a one-step fix,
- how to support **stable non-reconciliation outcomes**,
- how to keep the system **authorable at thesis scale**, and
- how to integrate the system into a **mostly linear game** without losing meaningful relational variation.

This specification assumes a game with a **fixed macro-structure** and **stateful relational variation at the scene, dialogue, and affordance level**.

---

## 2. Design Goals

### Primary goals

1. **Interpretation over direct effect**  
   Actions do not have fixed relational meaning. Their impact depends on how they are interpreted by the receiving party.

2. **Trajectory over binary resolution**  
   Relationships should evolve through ongoing states and processes, not move from “bad” to “good” via one correct action.

3. **Persistent non-restorative outcomes**  
   Functional cooperation, distance, caution, and termination are valid endpoints, not just failed reconciliations.

4. **Authorable complexity**  
   The design must preserve interpretive richness while remaining buildable through constrained content structures.

5. **Mostly linear narrative compatibility**  
   The main plot may remain largely linear while relationship content varies by state, interpretation, and history.

### Anti-goals

- Single hidden approval meter as the true relationship model
- Universal “best repair strategy” across all characters and ruptures
- Full combinatorial branching as the main source of variation
- Reconciliation as the assumed or default success state
- Dialogue choices that function as obvious correct-answer tests

---

## 3. High-Level Structural Stance

### 3.1 Macro-structure

The game should use a **mostly linear macro-structure**:

- core acts and major story beats are shared,
- major scenes reconverge,
- chapter progression remains manageable,
- relationship content modifies how fixed beats are experienced.

### 3.2 Micro-variation

Meaningful relational variation should occur through:

- scene availability,
- scene variant selection,
- dialogue tone and content,
- repair affordance availability,
- NPC willingness to cooperate,
- access to disclosures or support,
- persistent outcome states,
- ending texture and intensity.

### 3.3 Authorial strategy

The system should use:

- **keyed variants**,
- **foldback structures**,
- **state-aware scene selection**,
- **interpretation-tag-driven response selection**,
- and **content fallback hierarchies**.

This preserves meaningful divergence without requiring unconstrained branching.

---

## 4. System Architecture Overview

```text
GAME LAYER
(dialogue, quests, world state, player actions, time progression, save/load)
        |
        v
EVENT MAPPER
(game event -> rupture effect / repair effect / time effect)
        |
        +-----------------------------+
        |                             |
        v                             v
RELATIONSHIP CORE                NARRATIVE GATE EVALUATOR
(per relationship instance)      (state query -> scene availability)
        |
        +------------------------------------------------+
        |                    |             |              |
        v                    v             v              v
STATE MACHINE        INTERPRETATION   HISTORY /      PROCESS MODE
(vector + outcome)   ENGINE           PATTERN TRACK   TRACKER
        |
        v
RESPONSE RESOLVER
(interpretation + relationship state -> dialogue / behavior / tone)
        |
        v
NARRATIVE INTERFACE
(scene variants, dialogue tone, help, access, endings)
```

---

## 5. Core Runtime Systems

## 5.1 Relationship State Machine

### Purpose
Own and update the runtime state of a single relationship over time.

### Owns

- state vector,
- rupture history,
- repair history,
- current outcome state,
- current interaction/process mode,
- trust ceiling / reconciliation limits,
- probation flags,
- repair fatigue,
- compressed history statistics.

### Does

- apply interpreted rupture effects,
- apply interpreted repair effects,
- derive stable outcome states,
- expose relationship queries to narrative systems,
- track persistent constraints such as damaged trust ceilings.

### Does not

- understand raw game events,
- decide how actions are interpreted,
- directly select dialogue content.

---

## 5.2 Event Mapper

### Purpose
Translate game-layer actions into relational effects the relationship core can understand.

### Examples of mappings

- sharing a secret -> betrayal,
- missing an important event -> neglect,
- ignoring a stated limit -> boundary violation,
- public mockery -> disrespect,
- explicit disclosure scene -> truth disclosure,
- costly favor or restitution quest -> restitution,
- sustained follow-through over time -> changed behavior.

### Responsibilities

- determine rupture or repair category,
- assign base severity or quality,
- infer voluntariness,
- infer visible cost,
- identify affected relationships,
- select target rupture(s) for repair when relevant.

### Key rule

Map authored events to a **closed categorical system** rather than inventing one-off rupture types.

---

## 5.3 Interpretation Engine

### Purpose
Act as the mediating layer between observable action and relational meaning.

### Core claim
The same action should land differently depending on:

- attribution style,
- current emotional activation,
- trust prior,
- perceived voluntariness,
- visible cost,
- corroboration,
- track record,
- pattern recognition,
- timing,
- current process mode.

### Inputs

- rupture or repair category,
- raw severity or raw quality,
- target rupture where relevant,
- interpretation context,
- recent relationship history.

### Outputs

- perceived sincerity,
- perceived accountability,
- perceived understanding,
- attribution to character vs situation,
- pattern detection,
- effectiveness multiplier,
- machine-readable interpretation tags.

### Key design rule

Interpretation is the **content compression layer** and the **anti-optimization layer**.

---

## 5.4 History and Pattern Tracker

### Purpose
Track meaningful recurrence, follow-through, and drift over time.

### Responsibilities

- count repeated rupture types,
- track severity trends,
- track repeated repair attempts,
- identify broken promises and demonstrated change,
- track whether apologies are becoming “words are cheap,”
- provide recent-window summaries for interpretation.

### Key principle

History should shape interpretation without requiring the system to preserve infinite raw logs for all purposes.

---

## 5.5 Process Mode Tracker

### Purpose
Model what the relationship is doing **between explicit scenes**.

### Process modes

- normal,
- co-reflection,
- co-brooding,
- co-avoidance,
- unilateral processing,
- guarded functionality.

### Effects
These modes produce slow drift in variables such as:

- warmth,
- motive clarity,
- suspicion,
- emotional activation,
- receptivity to later repair,
- interpretation bias.

### Key principle

Repair should not only be driven by explicit repair scenes. Ambient interaction patterns should matter.

---

## 5.6 Repair Affordance System

### Purpose
Determine which repair-oriented actions are currently available to the player.

### Examples

- accountable apology,
- truth disclosure,
- restitution,
- changed behavior opportunity,
- renegotiation scene,
- giving space,
- mediated discussion.

### Design stance
Use **soft affordance narrowing** rather than heavy-handed pre-solving.

This system may:

- suppress obviously impossible options,
- unlock options based on context,
- make certain options unavailable when their conditions are absent,
- but should not fully solve the relationship for the player.

---

## 5.7 Response Resolver

### Purpose
Translate interpretation outcomes and current relationship state into authored dialogue, behavior, and tone.

### Core idea
Authors should write primarily against:

- interpretation tags,
- relationship states,
- broad outcome bands,
- and character/archetype identity,

rather than against the full combinatorial event space.

### Inputs

- interpretation result,
- current outcome state,
- current process mode,
- state vector bands,
- rupture type where necessary,
- character or archetype identity.

### Outputs

- dialogue node,
- animation or behavior set,
- tone layer,
- fallback generic response if no specific node exists.

---

## 5.8 Narrative Gate Evaluator

### Purpose
Support scene and quest gating based on relationship state.

### Example checks

- outcome is at least cautious,
- trust above threshold,
- unresolved betrayal absent,
- process mode not avoidant,
- reconciliation still possible,
- boundary respect above threshold,
- trust ceiling not permanently too low.

### Key principle

Gates should inspect **configurations of state**, not a single relationship number.

---

## 5.9 Character Profile Store

### Purpose
Provide authored NPC interpretation tendencies and relational priorities.

### Fields to support

- attribution style,
- emotional reactivity,
- pattern sensitivity,
- memory length,
- axis weights,
- rupture sensitivities,
- repair receptivities,
- threshold overrides,
- default process tendency,
- narrative metadata for writers.

### Authorial model
Use:

- global defaults,
- archetype templates,
- character inheritance,
- sparse overrides.

This keeps authoring tractable.

---

## 5.10 Save / Load and Compression

### Purpose
Persist meaningful relational state without requiring unbounded history storage.

### Save should include

- current state vector,
- outcome state,
- current process mode,
- unresolved ruptures,
- recent rupture and repair window,
- trust ceiling,
- repair fatigue,
- probation state,
- summary counts and trends.

### Older history
Older history may be compressed into aggregate indicators such as:

- count by rupture type,
- follow-through score,
- apology credibility score,
- recurrence trend.

---

## 5.11 Debug and Authoring Tools

### Needed tools

- profile validator,
- event-mapping validator,
- scenario simulator,
- state timeline visualizer,
- interpretation trace viewer,
- response resolution debugger,
- gate evaluation debugger.

### Purpose
Make the system inspectable enough to tune and author responsibly.

---

## 6. Core Data Model

## 6.1 State Vector

The relationship state is represented by four independent axes:

- **trust / safety**
- **warmth / affection**
- **boundary respect**
- **motive intelligibility / clarity**

No single relationship score should be stored as the canonical truth. Any aggregate score should be derived and used cautiously.

---

## 6.2 Rupture Types

Closed categorical set:

- misunderstanding / miscommunication,
- boundary violation,
- betrayal / deception,
- neglect / abandonment,
- disrespect / humiliation,
- value conflict / incompatible goals.

Specific narrative events should map **to** these categories.

---

## 6.3 Repair Strategies

Closed categorical set:

- accountable apology,
- restitution / making amends,
- truth disclosure without excuse,
- changed behavior / proof-of-change,
- boundary respect and renegotiation,
- time / space,
- mediation when appropriate.

---

## 6.4 Outcome States

Stable relationship states:

- healthy,
- strained,
- reconciled,
- cautious / probationary,
- functional cooperation,
- distant / limited contact,
- terminated.

Functional and distant states are valid outcomes, not mere partial failures.

---

## 6.5 Process Modes

Ambient post-rupture interaction patterns:

- normal,
- co-reflection,
- co-brooding,
- co-avoidance,
- unilateral processing,
- guarded functionality.

---

## 6.6 Interpretation Tags

Interpretation tags are the content-facing abstraction layer.

### Example tag vocabulary

#### sincerity / effort
- genuine
- impression_management
- words_are_cheap
- actions_speak
- costly_signal
- minimal_effort
- trying_too_hard

#### attribution / risk
- situational
- who_they_are
- confirms_suspicion
- surprising

#### pattern
- first_time
- pattern_forming
- clear_pattern
- broke_pattern

#### timing
- timing_good
- too_fast
- waited_too_long

#### understanding
- gets_it
- missing_the_point
- half_understanding

#### context
- corroborated
- unverifiable
- forced_hand
- pressured
- constrained

The tag vocabulary should remain bounded and stable.

---

## 7. Cross-System Flows

## 7.1 Rupture Flow

1. Player action occurs in the game layer.
2. Event Mapper classifies it as a rupture with base severity and contextual signals.
3. Relationship core requests interpretation.
4. Interpretation Engine produces effective meaning and interpretation tags.
5. State Machine applies interpreted damage.
6. History and process mode update.
7. Outcome state is re-derived.
8. Response Resolver and Narrative Interface react as needed.

---

## 7.2 Repair Flow

1. Player initiates a repair-oriented action.
2. Event Mapper classifies it as a repair strategy with raw quality and context signals.
3. Appropriate target rupture(s) are identified.
4. Interpretation Engine evaluates how the repair is read.
5. State Machine applies interpreted effect or backfire.
6. Resolution check runs for the rupture.
7. Process mode may shift.
8. Response Resolver selects NPC reaction.

---

## 7.3 Narrative Gate Flow

1. Story beat or optional scene checks whether it can fire.
2. Narrative Gate Evaluator queries relationship state.
3. Gate passes, fails, or barely passes.
4. Appropriate scene variant is selected.
5. The story spine continues regardless, but relationship content changes texture and consequence.

---

## 8. Authorial Burden Management

This section is central, not optional.

## 8.1 Interpretation as Compression Layer

Authors should not write against the full cross-product of:

- rupture type,
- repair strategy,
- character profile,
- outcome state,
- process mode,
- and timing conditions.

Instead, the system should compress many runtime situations into a smaller set of interpretation tags and relational states.

This is the main mechanism that keeps content tractable.

---

## 8.2 Archetypes and Inheritance

Use layered definitions:

1. global defaults,  
2. archetype templates,  
3. character overrides.

Examples of archetypes:

- guarded survivor,
- open idealist,
- conflict-avoidant pragmatist,
- proud boundary-keeper,
- volatile loyalist.

Most NPCs should be authored as sparse overrides on top of archetypes.

---

## 8.3 Response Cascades

Response selection should fall through from most specific to most generic:

1. character-specific + tag-specific,
2. character-specific + tag-category,
3. archetype-specific + tag-specific,
4. archetype-specific + tag-category,
5. generic + tag-specific,
6. generic + tag-category,
7. universal fallback.

This ensures incomplete content still degrades gracefully.

---

## 8.4 Slot-Filled Templates

Many response nodes should use slots filled from event or rupture context.

Example slots:

- rupture short phrase,
- relevant prior promise,
- topic of betrayal,
- recent repeated behavior,
- visible cost reference.

This lets one response pattern cover many situations.

---

## 8.5 Tone Layers

Not every response needs unique wording by state.

For high-reuse lines, use:

- a base text,
- plus tone modifiers driven by outcome state or process mode.

Examples:

- healthy -> warm,
- reconciled -> warm but careful,
- cautious -> measured and testing,
- functional -> flat and professional,
- strained -> tense,
- distant -> brief and cold.

This reduces writing cost while preserving stateful variation.

---

## 8.6 Scene Families, Not Infinite Branches

Author relationship content as **scene families** keyed by:

- rupture type,
- outcome band,
- process mode,
- trust/warmth/clarity band,
- major narrative flags.

A single spine beat should often contain:

- one trigger,
- a small set of variants,
- a reconvergence point.

---

## 8.7 Event Mapping Templates

Common relational events should be templated:

- broken promise,
- missed obligation,
- public disrespect,
- privacy breach,
- confession,
- apology,
- costly favor,
- repeated follow-through.

Specific game events extend these templates rather than defining new logic from scratch.

---

## 8.8 Soft Affordance Narrowing

The system may reduce overload by exposing only plausible repair actions in a given context, but it should avoid becoming a hint engine for the “correct” choice.

Guideline:

- hide impossible strategies,
- keep some ambiguity among plausible ones,
- let interpretation and history still matter.

---

## 9. Narrative Integration Model

## 9.1 Fixed spine, variable relational intersections

The recommended narrative structure is:

- mostly fixed main plot,
- recurring relationship intersections at authored beats,
- state-aware variants at those intersections,
- reconvergence after the interaction.

### Example
A confrontation scene may always occur in Act 2, but:

- whether it fires early or late,
- what emotional tone it has,
- what repair affordances are available,
- what the NPC believes,
- and what outcome it stabilizes into,

all depend on current relationship state and history.

---

## 9.2 Narrative gates should inspect state profiles

Good gate examples:

- trust >= 0.5,
- motive clarity >= 0.4,
- no unresolved betrayal,
- current outcome in {cautious, reconciled, healthy},
- process mode not avoidant,
- trust ceiling still above threshold.

Bad gate examples:

- relationship >= 50,
- approval high,
- affection maxed.

---

## 10. Comparative Analysis Implications

The comparative game analysis should refine the spec rather than merely decorate it.

### The comparison should identify

- which rupture types games actually represent,
- which repair affordances they expose,
- what stable outcomes they support,
- what feedback channels they use,
- how they manage authorial burden,
- and where they collapse repair back into approval logic.

### Likely reusable patterns from existing games

- chapter-gated relationship scenes,
- loyalty or trust checks at fixed beats,
- optional disclosure scenes,
- state-based party banter,
- tone shifts rather than full branch divergence,
- help / no-help variations in crises.

### Likely anti-goals

- apology as universal currency,
- reconciliation as default success,
- rupture as temporary deficit,
- relationship solved by correct dialogue,
- hidden single-meter progression under a more elaborate surface.

### Use of comparative findings

Comparative findings should inform:

- category boundary revisions,
- edge case handling,
- interpretation-tag vocabulary refinement,
- authoring strategy constraints,
- prototype scope choices.

---

## 11. Prototype Scope Recommendation

For a thesis-scale prototype, restrict scope deliberately.

## 11.1 Relationship scope

Prototype with:

- 2 to 4 major NPC relationships,
- a single mostly linear narrative arc,
- a controlled set of high-impact rupture and repair moments,
- state-aware dialogue and scene variants,
- at least one non-reconciled but stable valid outcome.

## 11.2 System scope

Required for prototype:

- relationship state machine,
- interpretation engine,
- event mapper,
- response resolver,
- character profile system,
- narrative gate evaluator,
- debug view.

Can be lighter in prototype:

- cross-NPC memory propagation,
- full multi-party gossip or reputation spread,
- large-scale systemic world reactions,
- extensive content editor tooling.

## 11.3 Validation goals

The prototype should test:

- whether repair trajectories are legible,
- whether players distinguish attempts from outcomes,
- whether stable non-restorative states feel meaningful,
- whether the system resists obvious optimization,
- whether content remains authorable.

---

## 12. Open Design Questions

1. **Transparency vs opacity**  
   How much of the relationship state and interpretation should the player explicitly see?

2. **Player-facing interpretation feedback**  
   Should the game reveal how an action was read directly, indirectly, or only through NPC response?

3. **NPC-initiated rupture and repair**  
   How symmetrical should the system be between player and NPC?

4. **Secondhand interpretation**  
   How much should witnessing another relationship rupture affect third-party trust priors?

5. **Guilt vs shame modeling**  
   Should offender stance be explicitly represented in the runtime system or only implied through authored actions?

6. **Cultural or social-script variation**  
   Should apology norms, disclosure norms, and boundary expectations vary by character background or by relationship type?

---

## 13. Recommended Next Deliverables

1. **System glossary and enum sheet**  
   Formalize the shared vocabulary.

2. **Interpretation tag vocabulary draft**  
   Produce the bounded tag list and tag meanings.

3. **Character archetype sheet**  
   Define baseline archetypes and inheritance rules.

4. **Event mapping template sheet**  
   Standardize how game events become relational effects.

5. **Response catalog schema**  
   Define how responses are authored, tagged, and resolved.

6. **Scene family template**  
   Define how a single spine beat supports multiple keyed variants with reconvergence.

7. **Prototype test scenarios**  
   Define a set of rupture-repair trajectories to validate the system.

---

## 14. Summary Position

This specification proposes a relationship system that supports:

- multi-axis relational state,
- rupture and repair as distinct mechanics,
- interpretation as a mediating system,
- persistent outcomes beyond reconciliation,
- process-sensitive trajectories over time,
- and constrained authorability through compression, inheritance, fallback, and foldback.

The intended implementation is not a radically branching narrative tree. It is a **mostly linear narrative with stateful relational variation**, where authored content is organized around **interpretive patterns and stable relational states** rather than around exhaustive branch explosion.


---

## 15. Comparative Analysis Sprint Plan

This section operationalizes a five-game comparative sprint intended to refine the framework before prototype implementation.

The purpose of the sprint is not to gather inspiration loosely. It is to apply a consistent codebook across five games in order to:

- test category coverage,
- identify missing or weakly supported rupture and repair patterns,
- identify recurring optimization traps,
- identify reusable authoring patterns,
- refine prototype scope,
- and produce explicit design decisions for the prototype.

### 15.1 Sprint Objectives

At the end of the sprint, the researcher should be able to answer:

1. Which rupture types are actually represented in the sampled games?
2. Which repair affordances are playable rather than merely implied in narrative?
3. Which stable outcomes are supported beyond reconciliation?
4. How do games communicate relationship change to the player?
5. Which systems drift back into approval optimization?
6. Which authoring patterns seem scalable and reusable?
7. What should be retained, cut, or revised in the prototype specification?

### 15.2 Recommended Game Mix

To avoid redundant comparisons, sample across different relationship design traditions.

Suggested spread:

- one clearly meter-driven relationship game,
- one companion or loyalty-focused RPG,
- one visual novel or narrative-heavy game,
- one game that allows breakage, distance, or lasting fallout,
- one game with a more unusual or systemic handling of social consequences.

The exact titles may vary, but the set should be diverse enough to expose differences in structure, feedback, and authorial burden.

### 15.3 Step-by-Step Sprint Process

#### Step 1: Prepare the codebook before play

Before playing, duplicate the master evaluation sheet for each game.

For consistency:

- use the same definitions for rupture types, repair strategies, and outcome states across all five games,
- note any uncertain cases but do not invent new categories during play,
- reserve revisions to the synthesis stage unless a category repeatedly fails.

#### Step 2: Set a constrained observation window

Do not attempt exhaustive completion unless the game is short.

For each game, define a practical observation target such as:

- first 2 to 4 hours,
- one full companion arc,
- one rupture-heavy path,
- one contrasting path if feasible,
- or enough play to observe the game’s relationship logic clearly.

The goal is comparable evidence, not full completionist suffering.

#### Step 3: Log raw observations while playing

As events occur, record:

- what the player did,
- what the game classified or implied relationally,
- what changed in state, tone, access, or behavior,
- whether rupture occurred,
- whether repair was possible,
- whether interpretation seemed to matter,
- and what feedback the player received.

Keep raw logs brief and scene-centered.

#### Step 4: Complete the structured code sheet after each session

At the end of each play session, convert raw observations into coded entries using the checklist in Section 15.4.

This reduces memory drift and keeps coding decisions close to actual play.

#### Step 5: Write a per-game mini synthesis

After finishing each game’s observation window, write a short synthesis covering:

- what this game does well,
- what it flattens,
- what it communicates clearly,
- what it leaves implicit,
- what is reusable for the prototype,
- and what should be treated as an anti-goal.

#### Step 6: Build the cross-game comparison table

After all five games are coded, summarize them side by side using a single comparison table.

This table should highlight:

- rupture support,
- repair support,
- interpretation support,
- outcome diversity,
- feedback style,
- optimization pressure,
- and authoring pattern.

#### Step 7: Produce explicit design decisions

The sprint is only complete once it produces decisions for the prototype.

At minimum, the comparative phase should end with written decisions on:

- prototype rupture types,
- prototype repair affordances,
- prototype stable outcomes,
- player feedback policy,
- authoring compression strategy,
- and which patterns from existing games will be adopted, revised, or rejected.

### 15.4 Master Evaluation Sheet Template

Use one copy of this sheet per game.

---

### Game Information

- Game title:
- Developer / year:
- Genre:
- Observation window used:
- Route / character / path observed:
- Prior familiarity with game:

---

### A. Relationship Model

**What kind of system is this?**

- Relationship representation:
  - single visible meter
  - hidden meter
  - multiple variables
  - flags / state gates
  - route lock
  - mostly narrative only
  - other
- Is relationship state legible to the player?
- What is made visible versus hidden?
- Does the game appear to collapse relationship change into approval or accumulation?

**Notes:**

---

### B. Rupture Support

**Can relationships be damaged meaningfully?**

For each rupture type, mark:

- absent,
- present but scripted only,
- present and partially systemic,
- present and clearly systemic.

Rupture types:

- misunderstanding / miscommunication
- boundary violation
- betrayal / deception
- neglect / abandonment
- disrespect / humiliation
- value conflict / incompatible goals

Also record:

- Is rupture reversible by design?
- Can rupture persist over time?
- Can multiple ruptures coexist?
- Does the game distinguish between small friction and major rupture?

**Key scenes or examples:**

---

### C. Repair Affordances

**What can the player actually do after rupture?**

For each repair strategy, mark:

- absent,
- implied only,
- available in one-off scenes,
- available as recurring mechanic.

Repair strategies:

- accountable apology
- restitution / making amends
- truth disclosure without excuse
- changed behavior / proof-of-change
- boundary renegotiation / respect
- time / space
- mediation / third-party involvement

Also record:

- Are repair options explicit or indirect?
- Are they scene-based, quest-based, systemic, or ambient?
- Can the player attempt repair more than once?
- Does the game distinguish repair attempt from repair success?

**Key scenes or examples:**

---

### D. Interpretation Layer

**Does the same action land differently based on context, history, or character?**

Check for evidence of:

- attribution differences across characters,
- voluntariness affecting reception,
- timing affecting reception,
- visible cost affecting reception,
- track record affecting reception,
- repeated offenses making the same repair less effective,
- ambiguous repair reading as sincere vs manipulative,
- NPC-specific sensitivities.

Rate overall interpretation support:

- none,
- weak,
- moderate,
- strong.

**Evidence:**

---

### E. Time and Follow-Through

**Does repair require time, sustained conduct, or repeated proof?**

Record:

- one-scene resolution only,
- delayed follow-up scenes,
- recurring proof-of-change,
- probationary period,
- ambient drift over time,
- no meaningful time component.

Also ask:

- Does the game let things fester?
- Can avoidance become a stable pattern?
- Is changed behavior modeled differently from apology?

**Evidence:**

---

### F. Outcome States

For each outcome, mark whether the game supports it as a meaningful, stable state:

- healthy / restored good standing
- reconciled trust with history retained
- cautious / probationary trust
- functional cooperation without intimacy
- distance / limited contact
- termination / break / route failure / exit

Also record:

- Are non-reconciled outcomes treated as valid or as mere failure?
- Do outcomes change access, tone, or affordances?
- Is reconciliation the assumed default if the player “plays well”?

**Evidence:**

---

### G. Feedback Channels

**How does the game communicate relationship change?**

Mark all that apply:

- visible stats or meters,
- hidden state inferred through tone,
- dialogue variation,
- body language / animation,
- access to scenes or quests,
- willingness to help,
- party banter,
- codex / journal / recap,
- direct labels or notifications,
- ending summaries.

Then note:

- Does the feedback support reflection or optimization?
- Is change legible without exposing a solver interface?

**Evidence:**

---

### H. Optimization Pressure

**How easy is it to infer a “correct” relationship path?**

Rate:

- very low,
- low,
- moderate,
- high,
- very high.

Look for:

- obvious right dialogue,
- gift or grind loops,
- relationship-as-resource logic,
- apology as universal fix,
- strong meter feedback,
- easy save-scum correctness,
- route design that rewards simple accumulation.

**Evidence:**

---

### I. Authoring Pattern

**How does the game appear to manage relational content burden?**

Mark patterns you observe:

- recurring scene templates,
- chapter-gated relationship beats,
- route structures,
- keyed variants within fixed scenes,
- foldback / reconvergence,
- state-based dialogue tone changes,
- companion loyalty missions,
- generic fallback responses,
- mostly cosmetic variation,
- large branch divergence.

Then answer:

- What seems expensive?
- What seems scalable?
- What could be reused in the prototype?

**Notes:**

---

### J. Overall Assessment for This Game

#### What this game does well

- 
- 
- 

#### What this game flattens or misses

- 
- 
- 

#### What is worth stealing

- 
- 
- 

#### What should become an anti-goal

- 
- 
- 

#### Relevance to prototype

- high / medium / low
- why:

---

## 15.5 Cross-Game Synthesis Sheet

After all five games are coded, fill out one synthesis section.

### A. Category Review

- Which rupture types appeared consistently?
- Which repair strategies appeared consistently?
- Which categories felt unclear or overlapping?
- Which edge cases recurred across multiple games?

### B. Design Pattern Review

- Which patterns kept showing up because they are probably authorable?
- Which games used stateful variation effectively without huge branching?
- Which feedback strategies seemed strongest?

### C. Anti-Goal Review

- Which recurring design habits flattened repair into optimization?
- Which games assumed reconciliation as the reward?
- Which games failed to support valid non-reconciled states?

### D. Prototype Decisions

Complete the following:

- Prototype rupture types to include:
- Prototype repair strategies to include:
- Prototype stable outcomes to demonstrate:
- Feedback style to adopt:
- Interpretation feedback policy:
- Authoring compression strategy:
- Reusable patterns from other games:
- Explicit anti-goals for prototype:

### E. Evaluation Criteria for Prototype

Based on the comparative sprint, define the criteria the prototype should be tested against.

Examples:

- players can distinguish rupture from repair from resolution,
- players can perceive stable cautious or functional outcomes,
- players do not experience one obvious universal winning strategy,
- players can read relationship drift through available feedback channels,
- content remains manageable to author.

### 15.6 Recommended Output from the Sprint

The comparative sprint should produce:

1. five completed per-game evaluation sheets,
2. one cross-game comparison table,
3. one synthesis memo,
4. one set of explicit prototype design decisions,
5. and any codebook revisions to the framework.

The sprint should be considered successful only if it changes or confirms the prototype specification in concrete ways.

