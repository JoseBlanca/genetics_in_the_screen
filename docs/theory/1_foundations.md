# Coding genetics stories, 1: foundations (draft 4, 2026-11-26)

The coding is described in four documents:

| Document | Contents | Used by |
|---|---|---|
| **1. Foundations** (this one) | objectives, principles, the coding and the analyses, evidence rules, units, map of terms, glossary | everyone |
| **2. Facts** (`2_facts.md`) | participants, actions, relations, context, coding notes: what happens in the work | fact coding |
| **3. Value Judgements** (`3_judgements.md`) | how the work judges what happens, inferred from the coded facts | value judgement analysis |
| **4. Analysis** (`4_analysis.md`, later) | what is computed from the coding: roles, descriptors, clusters, typical plots, agent types | the analysis |
| **5. Prototypes** (`5_prototypes.md`) | the prototypical stories (Prometheus, golem, Brave New World...): references for the analysis, defined as patterns over the coding | the analysis; never read by the fact coders and judgement analysts |
| **6. Elemental tensions** (`6_tensions.md`) | the tensions stories are composed of (nature / nurture, maker / made, knowledge / safety...): references for the analysis, and what the coding must record to find them | the analysis, the codebook; never read by the fact coders and judgement analysts |

Nothing changes in the project data until a pilot has been run.

## Objectives

1. **The perspective each work gives on genetics** (its moral valence), continuing the site's
   `overall_portrayal` but grounded in what happens and explainable.
2. **Clustering the works.**
3. **Typical plots and agent types** (kinds of scientist, of created being, of institution).
4. **What the makers said they intended**, compared with what the work shows and how it judges it
   (postponed).

## Principles

1. **A story illustrates; it is not an essay** (curator). The instance stands for the general: a
   film shows one cloning, and the viewer is led to think about cloning through it. The work's
   judgement on that cloning is its perspective on cloning. The perspective on a technology is the
   aggregate of the judgements on its instances, within a work and across works.
2. **The model is *The Celluloid Closet*** (curator), which read Hollywood's view of gay people from
   the roles gay characters were given and the fates they met. Ours: the roles and fates of
   geneticists, clones, created beings, carriers, designed children, and of the knowledge and
   ideas about heredity.
3. **Facts and value judgements are coded apart.** The fact coding records what happens (document
   2). The value judgement analysis then infers how the work judges it (document 3). Works rarely state their judgement; it shows
   in intentions, consequences, and who is rewarded or punished. Keeping the two apart keeps the
   coder's judgement out of the facts, and lets works whose judgement contradicts their facts be
   found (*The Black Stork* endorses an unconsented killing of a disabled newborn).
4. **Use only the terms of the vocabularies.** Code what happens with the action and relation
   templates and the values listed for each slot. Do not describe characters or stories with words
   of your own, such as "victim", "villain", "monster", "mad scientist", "hubris" or "the creature
   turns on its maker". Those are conclusions, and the analysis draws them later from what you
   coded (document 4): a victim is any patient with a harmful outcome; "the creature turns on its
   maker" is a `damage` action whose agent is a created being and whose patient is its maker.
   **New terms.** If nothing in a vocabulary fits, code the closest listed value and propose a new
   term in the work's `proposals` field: the slot, the term, a one-line definition and the dossier
   sentence that needs it. A proposed term is never used as a value until the curator approves it
   and it is added to the vocabulary.
5. **Vocabularies** are hierarchies with one criterion per level, disjoint siblings and a decision
   key, like biological ontologies (curator). Several values may apply where the slot says so.
6. **Sentinels.** Every slot can take `none` (coded, nothing there), `not_stated` (the dossier does
   not say) or `not_applicable` (cannot apply; set by rule where the documents say so). No slot is
   left empty. This holds even where a slot's list of values does not show the sentinel (`mind`,
   `knows_origin`, `regime`, `expression`: stage 2).
7. **No framework is neutral, but bias can be limited** (curator, 2026-12-10). Every coding is a
   view of what matters; the action template is already a view of responsibility. The coding is
   built in three layers of rising inference, kept apart:
   - **facts**, low-inference: what happens;
   - **value judgements**, medium-inference: what the work endorses;
   - **elemental tensions and prototypes**, high-inference: results of the analysis (`4_analysis.md` §3).

   The tensions and prototypes may motivate a slot in the lower layers, but only under one rule:
   **every slot must be answerable by a coder who has never heard of the tension.** `beneficiary`
   ("whom is the act meant to benefit?") passes; "a sacrifice for the many" fails. The tensions bias
   what we look at, not what we see. The coding must also be able to record the opposite of each
   tension (no conflict, the other answer) and stories the tensions do not foresee. The fact and
   judgement analysts do not read `5_prototypes.md` or `6_tensions.md`.

## The creators' view

*Shared by the conflicts (`docs/theory/6_tensions_and_violations.md`) and the judgements
(`3_judgements.md`). Both documents point here. Draft of 2026-12-15, for the layered order of
`layers_design.md`; the rest of this document is not yet revised for it.*

What we are after is the **creators' view**: how the people who made the work present what happens
in it, as good or bad, for the audience of their time. It is rarely explicit, but in many cases it
is reflected in the work: in how the work frames the conflict, how the conflict ends, how the
sympathetic characters are affected by the conflict and its resolution, and so on. We code it from
the work, since that is the evidence we have. It is an inference from the work, not a report of
anyone's opinion: what the people who made the work said, outside it, about what they meant is a
separate question, postponed (`3_judgements.md`, "Stated intent (postponed)").

What is a good or a vice depends on who judges. What the townspeople, or even the writers, call
hubris may be, to the scientist, a pure and noble pursuit of knowledge. A 1930s eugenics film may
present as a virtue what we now see as a vice, and it is coded as it presents it.

### The cues

A work seldom states its judgement outright. It shows it in **what its characters say** about what
happens (Malcolm in *Jurassic Park*: the scientists were so preoccupied with whether they could
that they didn't stop to think if they should), in its **framing** (whose story it tells, its
genre, its narration, the ending it chooses), in **intentions** (selfish or not), in
**consequences** (who suffers what) and in **what befalls each participant** in the light of what
it did or was. The analyst reads the coded facts with the dossier and weighs these cues:

| Cue | Where it is in the fact coding |
|---|---|
| **what characters say** | `argue`, `reveal` and `conceal` actions and their topics (an idea, a piece of knowledge): warnings, debates, regrets, confessions. Weighed by whether the story backs the speaker (do later outcomes prove them right? is the speaker the protagonist? are they rewarded or punished?) |
| **framing** | how the story presents things: whose story it tells (the protagonist, whose point of view the dossier follows); who does the act and who suffers it, by `narrative_role` (a protagonist cloning a child to save her and an antagonist cloning an army frame cloning differently); the genre and register (the same cloning framed as horror, drama or comedy); narration or title cards (decisive when present, as in propaganda films); the resolution it chooses (the practice abolished, contained or continuing; who is rewarded at the end) |
| **intention** | motives of the agent (wealth, power, ambition, pleasure, reputation, liberty, jealousy, cruelty are self-serving; compassion, love, obligation, conscience, redress serve others or a cause; orders is neutral), purposes, foresight (`foreseen` harms: the risk was known) |
| **consequences** | outcomes: harms and benefits, in which domains, with the consent of the patients, and above all **who suffers them**: a villainous antagonist killed by a genetic creation reads in favour of the intervention, an innocent bystander child killed reads against it. Weigh each harm by the patient's `narrative_role`, its vulnerability (a child, an incapable patient) and whether what befalls it is `fate_earned` |
| **what befalls each participant** | the outcomes of the actions that end its story (`2_facts.md` S9), set against its own earlier acts |

### Five rules

1. **An inference, not a formula.** Most judgements follow from intentions and consequences, but
   not all: *The Black Stork* shows a harmful, unconsented killing and endorses it. The analyst
   weighs the cues; the exceptions are what the study must be able to find.
2. **The work's judgement, not the characters'.** A character condemning cloning is a fact (an
   `argue` action), and a violator's own claim ("for science", "for my family") is recorded as the
   good it claims, not as a good the work grants. The work's view is what the story as a whole
   leads the viewer to think. What characters say counts as far as the story backs them: events
   prove them right, the story follows them, they are the protagonist (Malcolm's warning is borne
   out by the disaster).
3. **Only when it can be clearly inferred**; otherwise the value says so (`unmarked` for a
   judgement, `open` or no entry for a conflict).
4. **Evidence.** Every value and every entry cites what it rests on: coded facts (action numbers
   and their slots, relations), the conflict entries where a layer reads them, or a dossier
   sentence. Never a critic's sentence or the work's reception (`1_foundations.md`, Evidence).
5. **Never the analyst's own view, or today's.** The coding records what the work's creators
   present as good or bad, for the audience of their time. It never corrects a work's view with
   today's, or with the analyst's own. A work that presents eugenics as wise endorses its eugenic
   acts and its eugenicists, and its `science_valence` is positive, however repellent eugenics is
   to us (*The Black Stork* endorses the doctor who lets the child die).

### How each layer reads it

- **In the conflicts**, the creators' view decides whether a conflict is a tension or a violation
  (`6_tensions_and_violations.md` §1.2, §9):
  - **a tension:** the work shows both views and lets us feel both. Someone the work does not
    condemn argues or acts for each good, or the work shows the loss of each as a loss;
  - **a violation:** the work shows one side only as a vice. The violator's own claim is recorded
    as `claimed_good`, but the work does not grant it;
  - **disputed framing:** different parties, inside the story or outside it, may call the same
    thing a tension or a violation. The work's framing decides (`6_tensions_and_violations.md`
    §11, "Disputed framing").
- **For goods**, the creators' view shows as a preference: a ranking of the goods, which the outcome
  alone does not give (the good that loses may be the one the work honours). **For accounts** of
  who we are, what decides is what the story world shows to be true, which the work's sympathy can
  contradict (`6_tensions_and_violations.md` §7).
- **In the judgements**, it is the work's judgement on each element (an action, a relation, a
  participant), on each fate, and the portrayal derived from them (`3_judgements.md`).
- Whether an authority is legitimate, which goods the work grants and which vices it condemns are
  all read from the creators' view.

## Evidence

- The evidence is the work's **dossier** (`works/dossiers/<id>.md`), a source-cited summary.
- Code only what the dossier states. The dossiers are synopses: no slot asks for staging, camera
  or the tone of a scene.
- Sentences from critics and reviews ("a heartfelt celebration") are never evidence. The fact
  coding quotes what happens in the story and what the characters say and do, **from any section
  of the dossier** (curator, 2026-12-11: quoting dialogue is not a problem): a line of dialogue or a
  plot fact reported under "How the work presents them" or "Framing" is evidence like the synopsis.
  It never quotes a reading or a label: a critic's or reviewer's interpretation, the work's reception,
  or a characterisation with no source in the story ("sinister", "obsessive", "a sympathetic rebel")
  that the dossier's writer or a critic gives. Such labels are evidence for the value judgement
  analysis, which also cites a plot sentence for each value. One exception: the five portrayal
  traits of a character (`manner` to `mental_state`, `2_facts.md` §1) may be coded from a label that
  characterises how the work presents the character, marked as such (curator, 2026-12-11).
- For works based on real events, only sentences that describe the work count; a dossier sentence
  about the real person (a biography, a blog) is not evidence about the film.
- **Fact coding:** each action and each relation quotes the dossier sentence it is coded from. A
  slot whose value that sentence does not show (a motive or a consent taken from elsewhere in the
  dossier) quotes its own sentence.
- **Value judgement analysis:** each judgement and each `fate_earned` and `fate_just` value cites the coded facts it rests
  on (action numbers and their slots, relations) and, when used, a dossier sentence.
- The quotes let a reviewer check any value without rereading the dossier, and show which values
  rest on nothing.
- **Blindness to the site's values.** No coder or analyst opens `works/entries/` (the curator's own
  ratings and notes) or another coder's output for the same work.

## Units

- The unit is a **work**: an entry in the database (a film, a series or an episode). Each work is
  coded on its own, from its own dossier.
- A series entry whose genetics is one continuing story is coded as one arc. A series entry with
  no continuing genetic story (a procedural or anthology series such as CSI) gets the coding note
  `anthology` and only its context.
- A series entry with **more than one genetic story** (curator, 2026-12-11, after the stopped stage
  2 run; extended after stage 2) is coded in **units**: each continuing genetic arc, named by a
  short label (`"Asgard"`, `"Egghead"`), and each stand-alone genetic episode the dossier
  describes. This covers an arc with stand-alone episodes, several arcs, and both. Backstory shared
  by several units is coded once, in the first unit it serves, and referred to by `caused_by` from
  the others. Every action records its `unit`. Each unit is judged independently: its own minimum
  set, its own judgements (a participant in two units is judged in each, since the work may judge
  it differently in each), its own derived values, `central_conflict` and `analyst_reading`. A
  participant's `narrative_role` is the one it has in the unit where it matters most; a different
  role elsewhere goes in `doubts`.
- **Pooling units** (after stage 2): the series entry's values come from the units' derived values,
  not from adding their contributions, so that many short episodes do not outweigh an arc. Each arc
  counts as one vote, and all the stand-alone episodes together count as one vote (their own pooled
  value, by the same rule). Neutral and mixed votes are set aside; among the positive and negative
  votes, the result is `mixed` when the smaller side has at least a third of them, else the larger
  side. With no positive or negative vote, the result is `mixed` if any vote is mixed, else
  neutral. A series of very many episodes with a one-paragraph dossier is coded as one arc and
  marked thin in `doubts`.
- **An episode that is one part of a serial** (Part I of a two-part story) may take into account
  what happens in the following part (curator, 2026-12-11): if the dossier of that part exists in
  `works/dossiers/`, the coder may read it for the resolution, quoting it with its id in `evidence`.
- **Work sets.** Works that are not independent of each other are grouped in work sets (curator), so
  that the analyses can avoid counting one story world many times, and can compare attitudes within
  a set (a franchise that changes its view of genetics over its sequels). Kinds:
  - `series`: the episodes of one series that are entries of their own (built from the episodes'
    `series_imdb_id`);
  - `franchise`: sequels, prequels and works sharing one **continuity** (Jurassic Park, Planet of
    the Apes). A reboot starts a new set (curator): reboots are made by other people at other times
    and reflect other attitudes (Spider-Man's spider was radioactive, in the reboots it is
    genetically engineered). A franchise set links separate works, not episodes of one series;
  - `source`: remakes and adaptations of the same original work (the versions of *The Island of
    Dr. Moreau*, the two *Bad Seed* films).

  A work can belong to several sets (a *Star Trek: The Next Generation* episode is in its series set
  and in the Star Trek franchise set): a many-to-many relation, stored as two tables,
  `data/work_sets.csv` (`set_id, kind, name`) and `data/work_set_members.csv` (`set_id, imdb_id`),
  with their own script and validation. How the sets are used is decided in the analysis
  (document 4).

## The coding, the analyses and the pilot

| Pass | What it does | Who |
|---|---|---|
| **Fact coding** | participants and relations; segmentation into actions; slot coding of each action; context | Claude for the shared lists; Claude and the local model independently for slots and context |
| **Value judgement analysis** | the judgement on each element and the meaning of each participant's fate, inferred from the fact coding and the dossier | Claude and the local model independently |
| **Tension analysis** (after both, separate analysts) | the tensions each work stages, read directly from the dossier with the tension list, free text allowed; compared with the tensions computed from the facts and judgements (`4_analysis.md` §3) | analysts who did not code that work |

**The open question.** Before any coding, on first reading the dossier, each coder writes in one
sentence the conflict at the heart of the story (`central_conflict`, `3_judgements.md` §3.5),
without any list of tensions. It is how tensions nobody foresaw can appear.

Agreement between coders, and between analysts: Krippendorff's α per slot; slots under 0.67 get a sharper key or are
merged up a level before the full run.

**Pilot (20 works, 2026-12-10):** the works and the design are in `runs/archive/codification/pilot/`: two coders code facts
and judgements for every work, two tension analysts find the tensions from the dossiers, and the
tensions are also computed from the codings by rules written before the run
(`runs/archive/codification/pilot/tension_rules.md`). There is no gold set (curator): the analysts must be free to find
what the curator has not thought of, and the curator judges the results. **Validation set (24 works):** The Island, The Boys from Brazil, GATTACA, Lorenzo's Oil,
28 Days Later, Splice, Conviction, Twins, TMNT: Mutant Mayhem, Okja, My Sister's Keeper, The Fly,
Where Are My Children?, Orphan Black, Never Let Me Go, Lilo & Stitch (2002), Rise of the Planet of
the Apes, Like Father, Like Son, Still Alice, The Black Stork, the episodes "Rightful Heir", "Home"
and "Fragile Balance", and CSI (to test the anthology rule): first chosen for the pilot, now kept
to test the tension rules after they are revised on the pilot. Jurassic Park and The Bad Seed are
left out: they are the examples given to the coders.

## Map of the terms

A hierarchy of parts ("is part of", not "is a kind of"). Agent and patient are **roles** a
participant plays in one action, not kinds of participant: Frankenstein's creature is the patient
of one action and the agent of another.

```
work
├── FACTS (fact coding, document 2)
│   ├── participants             characters, groups, populations, things, knowledge, ideas, practices
│   │   └── traits               kind, collectivity, sex, expertise, affiliation...
│   ├── actions (ordered)        template: agent → act → patient ...
│   │   ├── who                  agent (+ agency) · patient (+ role, consent) · instigator · beneficiary
│   │   ├── what                 act + technique, trait, by_heredity, by_omission
│   │   ├── why                  purpose · motive
│   │   ├── result               success · outcomes (each: domain, valence, foresight)
│   │   ├── sequence             order · caused_by
│   │   └── telling              revealed_late
│   ├── relations                template: A is the <relation> of B, known or secret at the start
│   ├── context                  time, setting, genre... (to be defined)
│   └── coding notes             complete · thin · anthology
├── VALUE JUDGEMENTS (value judgement analysis, document 3)
│   ├── judgement                on the actions, relations and participants that matter
│   ├── fate_earned              whether what befalls a participant is earned (yes, no), per participant
│   ├── fate_just                whether the work presents that fate as deserved (yes, no), per participant
│   └── portrayal                derived from the judgements (to be tested)
└── COMPUTED (document 4)        genetic roles, victims, shape, clusters, typical plots, agent types
```

## Glossary

| Term | Meaning |
|---|---|
| **act** | what the agent does in an action; it says what changes in the patient (create, modify, damage, reveal, confine...) |
| **action** | one event of the story, coded with the action template: an agent does an act to a patient, with or without consent, for a purpose (and out of a motive), with more or less success; and the action has outcomes for each patient |
| **agency** | whether and how the agent wills the act: intentional, instinctive, nonvolitional, or none |
| **agent** | the participant the story holds responsible for an act; `none` when nothing causes it (a spontaneous mutation) |
| **beneficiary** | the participant the act is meant to benefit, whether or not it is a patient |
| **by omission** | an action whose agent is responsible for the outcome by failing to do something it should have done (negligence), not by doing something |
| **coder** | whoever records the facts of a work (document 2): Claude or the local model |
| **analyst** | whoever interprets a work in the analysis pipeline: the value judgement analysis (document 3) or the tension analysis (`4_analysis.md` §3). In the pilot, each fact coder is also the judgement analyst of its own works |
| **coding notes** | notes on the quality of the evidence for a work (complete, thin, anthology); not about the work itself |
| **consent** | whether a patient agreed to the act, could not decide, or was deceived, forced or kept unaware |
| **context** | properties of the whole work: time, setting, genre... (to be defined) |
| **dossier** | the source-cited summary of a work; the coders' evidence |
| **fate earned** | whether what befalls a participant is earned: `yes` when the story links it to the participant's own acts or nature (a natural consequence, punishment or reward), `no` when it does not (injustice, misfortune); inferred in the value judgement analysis |
| **fact coding** | the first coding of a work: what happens (participants, actions, relations, context), with no judgement (document 2) |
| **foresight** | for one outcome, whether the agent intended it, knew of the risk, or did not foresee it; it links what happened to the agent's purpose |
| **genetic action** | an action whose act is create, transmit, prevent or modify, a genetic test, or any act done because of what the patient inherits, or to test, reproduce or counter it (`by_heredity`) |
| **genetic thread** | the genetic actions and the events that cause or resolve them; only these are coded |
| **instigator** | the participant who orders or funds an act without doing it (the company behind the scientist) |
| **judgement** | how the work presents one action, relation or participant: endorsed, condemned, contested or unmarked; inferred in the value judgement analysis |
| **makers' intent** | what the writers, directors or source authors said they meant (postponed) |
| **motive** | what the agent personally seeks (money, love, curiosity...); distinct from purpose |
| **narrative role** | a participant's place in the story's structure (protagonist, antagonist, supporting, minor); a fact about the story, not a judgement of the character |
| **outcome** | one change an action brings to one patient; an action can have several, each with its own domain (life, body, mind...), valence and foresight |
| **participant** | anything that participates in an action or in a relation with another participant: a character, a group acting as one, a population, a thing, a piece of knowledge, an idea or a practice |
| **patient** | a participant the act is done to; its role says how: affected, product, source, addressee or topic |
| **portrayal** | the work's overall perspective on genetics, as on the site's statistics page; to be derived from the judgements |
| **product** | a patient that begins to exist through the act (a clone, a child, a vaccine) |
| **purpose** | what the act is meant to do in the world (heal, weapon, spare parts...); distinct from motive |
| **relation** | a lasting link between two participants, coded with the relation template: A is the <relation> of B, known or secret at the start; it can begin or end during the story |
| **sentinel** | a value saying why a slot has no ordinary value: `none`, `not_stated`, `not_applicable` |
| **slot** | one field of an action, a relation or a participant, with its own list of values |
| **story world** | the events of the fiction in the order they happen in it (chronological order), as opposed to the telling |
| **success** | whether, and how far, the purpose was achieved; measured against the purpose, not the outcomes |
| **telling** | the order in which the work shows the events (flashbacks, late reveals, twists), as opposed to the story world |
| **trait** | a property of a participant (kind, sex, expertise, affiliation...); it has a starting value and can change during the story, each change recording when it happens and what contributed to it |
| **valence** | for one outcome, whether it is a harm or a benefit, judged from the patient's side |
| **value judgement analysis** | the second coding of a work: how the work judges the actions, relations and participants that matter, inferred from the fact coding (document 3) |
| **work** | an entry in the database: a film, a series or an episode |
| **work set** | a group of works that are not independent: the episodes of one series, the works of one franchise, the remakes and adaptations of one source |

## Sources of this design

- The curator's earlier facet rulings: `runs/archive/facets/facets.md` (superseded, kept as record).
- Three independent proposals: `proposal_1` (event semantics), `proposal_2` (bioethics),
  `proposal_3` (narrative studies), each tested on 15-16 works.
- An adversarial review: `review/review.md`, tested on four more works.
- The previous single document: `codification.md` (draft 3, superseded by these four).
