# Coding genetics stories, 3: judgements (draft 6, 2026-12-11; pilot fixes)

Value judgement analysis. How the work judges what happens. Read `1_foundations.md` first. The input is the fact
coding of the work (`2_facts.md`) and its dossier.

## 1. What the value judgement analysis does

A work seldom states its judgement outright. It shows it in **what its characters say** about what
happens (Malcolm in *Jurassic Park*: the scientists were so preoccupied with whether they could
that they didn't stop to think if they should), in its **framing** (whose story it tells, its
genre, its narration, the ending it chooses), in **intentions** (selfish or not), in **consequences**
(who suffers what) and in **what befalls each participant** in the light of what it did or was. The
analyst reads the coded facts with the dossier and infers the work's judgement on a minimum set of
elements and on any other it chooses to judge (§3.1).

Rules:
1. **An inference, not a formula** (curator). Most judgements follow from intentions and
   consequences, but not all: *The Black Stork* shows a harmful, unconsented killing and endorses
   it. The analyst weighs the cues; the exceptions are what the study must be able to find.
2. **The work's judgement, not the characters'.** A character condemning cloning is a fact (an
   `argue` action); the work's judgement is what the story as a whole leads the viewer to think. What
   characters say counts as far as the story backs them: events prove them right, the story follows
   them, they are the protagonist (Malcolm's warning is borne out by the disaster).
3. **Only when it can be clearly inferred** (curator); otherwise `unmarked`.
4. **Evidence.** Every value cites what it rests on: action numbers and their slots, a relation,
   or a dossier sentence (never a critic's).

## 2. The cues

| Cue | Where it is in the fact coding |
|---|---|
| **what characters say** | `argue`, `reveal` and `conceal` actions and their topics (an idea, a piece of knowledge): warnings, debates, regrets, confessions. Weighed by whether the story backs the speaker (do later outcomes prove them right? is the speaker the protagonist? are they rewarded or punished?) |
| **framing** | how the story presents things: whose story it tells (the protagonist, whose point of view the dossier follows); who does the act and who suffers it, by `narrative_role` (a protagonist cloning a child to save her and an antagonist cloning an army frame cloning differently); the genre and register (the same cloning framed as horror, drama or comedy); narration or title cards (decisive when present, as in propaganda films); the resolution it chooses (the practice abolished, contained or continuing; who is rewarded at the end) |
| **intention** | motives of the agent (wealth, power, ambition, pleasure, cruelty are self-serving; compassion, love, obligation, redress serve others or a cause; orders is neutral), purposes, foresight (`foreseen` harms: the risk was known) |
| **consequences** | outcomes: harms and benefits, in which domains, with the consent of the patients, and above all **who suffers them** (curator): a villainous antagonist killed by a genetic creation reads in favour of the intervention, an innocent bystander child killed reads against it. Weigh each harm by the patient's `narrative_role`, its vulnerability (a child, an incapable patient) and whether what befalls it is `fate_earned` |
| **what befalls each participant** | the outcomes of the actions that end its story (S9), set against its own earlier acts |

## 3. Slots

### 3.1 judgement (actions, relations, participants)

One slot, one scale, for every kind of element:

| Value | Meaning |
|---|---|
| `endorsed` | the work presents it favourably |
| `condemned` | the work presents it unfavourably |
| `contested` | the work clearly presents both sides and does not settle it |
| `unmarked` | examined, and no clear judgement can be inferred |
| `not_judged` | not examined (the default) |

**The minimum set** (curator, 2026-12-10), defined by the structure of the coding, never by its
content, is always judged:
- the actions that end a participant's story (S9);
- every action whose agent is a protagonist or an antagonist and that has a harm outcome for
  another participant, genetic or not;
- every participant with `narrative_role` protagonist or antagonist.

Beyond it, which elements to judge is left to the analyst (curator): many actions are dull or
inconsequential and carry no judgement worth recording. The analyst judges the further actions,
participants and relations whose judgement matters to the work's perspective on genetics; every
other element keeps the default `not_judged`, so that "not looked at" is never confused with "no
clear judgement". Elements that usually deserve a look:
- **actions:** the genetic actions and their main consequences;
- **participants:** the scientists, the created or altered beings, the carriers, and the abstract
  participants (knowledge, ideas, practices). The judgement on a scientist and the judgement on the
  science can differ ("good science, bad scientist");
- **relations:** those the plot turns on (a father cloning himself to perpetuate himself; a rearing
  bond the work values above the genetic one).

### 3.2 fate_earned and fate_just (participants)

For each participant whose story ends with a significant outcome (a death, a transformation, a
captivity, an escape, a reward), two questions, kept apart because the pilot showed they can part
(curator, 2026-12-11): in *Code 46* the lovers are punished for what they did (`fate_earned: yes`),
and the film presents the punishment as an injustice (`fate_just: no`).

**`fate_earned`**: is what befalls it earned, in the sense that the story links it to the
participant's own acts or nature?

| `fate_earned` | Meaning |
|---|---|
| `yes` | it follows from the participant's own acts or nature: a natural consequence, a punishment, a reward |
| `no` | it does not: injustice, misfortune, sacrifice, luck. A sacrifice that atones for the participant's own earlier acts (the scientist who dies repairing what she made) is `yes`: it is linked to its own acts. A sacrifice freely chosen for others that atones for nothing (Neville dying so the cure reaches the survivors) is `no`, although choosing it is the participant's own act |
| `unmarked` | no clear link can be inferred |

Combined with the outcome's valence this gives the four classic fates: earned harm (punishment,
or "a natural consequence"), earned benefit (reward), unearned harm (injustice, tragedy), unearned
benefit (luck, grace). As in *The Celluloid Closet*, the meaning is rarely stated: it is inferred
from the pattern of acts and fates (curator).

**`fate_just`**: does the work present the outcome as deserved? `yes` (deserved: a just
punishment, a merited reward) · `no` (undeserved: an injustice, a cruelty of the world, a reward
that should not have come) · `unmarked`. It is the work's judgement on the fate, read like any
judgement (§2), and it can disagree with `fate_earned` either way: a punishment that follows from
the participant's acts and is shown as unjust; a misfortune not linked to its acts and shown as
deserved.

### 3.3 scientist ethics (scientists and clinicians)

How the work presents their weighing of people against the work: `scrupulous` (weighs people
first, without visible struggle) · `conflicted` (the weighing is shown as a struggle or a regret,
whether or not lines are crossed) · `indifferent` · `unmarked`. Inferred from their acts,
consents obtained, foresight and motives.

### 3.4 Changes during the story

The judgement on a participant and a scientist's ethics can change during the story (curator):
the scientist who repents, the creature who turns, the hero who falls. They are recorded like trait
changes (`2_facts.md` §1): a starting value and, for each change, the new `value`, `after` (the
`order` of the last action before it) and `because_of` (the actions that contribute, and/or
`development`, or `not_stated`).

### 3.5 central_conflict (the work; written first)

One sentence, in the coder's own words: the conflict at the heart of the story. The fact coder
writes it on first reading the dossier, **before the fact coding**, so that neither the codebook's
templates nor any list of tensions shapes it, and stores it in the work's judgements file; it is
not revised afterwards. It is the one free-text slot, an
exception to principle 4 of `1_foundations.md`: it is never a value of the coding, only material
for the analysis, where it is compared with the tensions found (`4_analysis.md` §3) and can reveal
tensions nobody listed. If the coder sees no conflict, the sentence says so ("no conflict: a
procedural investigation"). Examples of the form, from works outside the corpus: "A family
must decide whether to keep a farm that is ruining them or leave the land their ancestors
worked"; "Two friends compete for the same job, and their friendship does not survive it";
"A village must survive a winter flood".

## 4. Portrayal (to be tested on the pilot)

The work's overall perspective on genetics, as `overall_portrayal` on the site's statistics page
(`positive` · `negative` · `mixed` · `neutral`), with the rubric's definition: the impression about
genetic science, its practitioners and hereditarian ideas.

It is **derived** from the judgements with a rule fixed before the pilot and revised after it
(curator, 2026-12-11). A judgement says whether
the work favours an element, not whether that favours genetics, so each judged element first gets
a **direction toward genetics** (computed):
- `+1`: actions that **advance** genetic intervention, selection or a genetic regime (creating,
  modifying, testing, selecting, classifying by heredity), their makers, sponsors and practices, and
  knowledge gained by them;
- `−1`: actions that **stop, resist or evade** them: `halt`, `prevent` of a product, a `damage` to a
  product to end the threat, `argue` with stance against, a `rule` that bans a genetic technology
  (not a rule that imposes a genetic order), and genetic acts done to defeat a genetic
  classification or regime (passing as valid, declining a test, hiding a result, reversing an
  alteration, exposing a secret programme). *GATTACA*: Vincent's endorsed deceptions count against
  the genetic order, not for it;
- `0`: products and victims as such (sympathy for a clone is not a view of cloning; it is reported
  apart, in `identity_stance` below); and, explicitly (pilot, 2026-12-11):
  - genetic change with no human agent, natural or alien (a natural virus, a mutation, an alien
    force: *Contagion*'s virus, *Annihilation*'s Shimmer), and the acts of a pathogen or product;
  - therapy that does not alter or select genes, given for a genetic disease (a drug, an enzyme:
    *Extraordinary Measures*);
  - acts of kinship done because of a genetic tie (claiming or refusing one's genetic children:
    *Starbuck*).

Contribution = direction × judgement (`endorsed` +1, `condemned` −1, `contested` and `unmarked` 0).
Then by tiers: **every action with a non-zero direction** first (genetic or not: `halt`, a `damage`
to a product and an evasion count here, as the list above says), then abstract participants
(practices, knowledge, ideas), then makers and sponsors. The highest tier with a non-zero contribution decides: a positive sum → positive, a negative sum
→ negative; contributions of both signs in that tier (whatever their sum) → mixed; nothing → neutral.

**Two derived values** (curator, 2026-12-09), because the rubric's portrayal mixes two things:
1. **`science_valence`**: the work's view of genetics as science and technology, from the judgements
   on genetic actions, their makers and sponsors, practices and knowledge, with the directions and
   tiers above.
2. **`heredity_stance`**: the work's view of hereditarian ideas, from the judgements on idea
   participants (§1.2 of `2_facts.md`): `hereditarian` (it endorses ideas that assert heredity decides
   a person's mind or a group's worth, `claim` mind or group, `polarity` asserts) · `anti_determinist`
   (it endorses ideas that deny it, or condemns ideas that assert it) · `unmarked`. Ideas about
   health, body and identity do not enter it: endorsing that some breast cancer is hereditary
   (*Decoding Annie Parker*) is not hereditarianism, while endorsing that evil is inherited (*The Bad
   Seed*) is. Only claims about **natural human heredity** enter it (pilot, 2026-12-11): "animal
   or alien nature will out" in a made or hybrid being (*The Island of Dr. Moreau*, *Species*) and
   a horror premise in which a dead person's character returns through a copy (*Godsend*) are not
   hereditarian prejudice about people. When endorsed ideas pull both ways, the value is the one
   the idea the work is built to test supports; if neither is built to test, `unmarked`.

**Reported apart, not entering the portrayal** (curator, 2026-12-11): **`identity_stance`**, the
work's view of what makes a being who it is, from the judgements on ideas of `claim` identity and on
the made beings: `origin_defines` (the work endorses that one's making or genome decides who one is
or what one is worth: a copy is the person copied, a made being is lesser or a product) ·
`person_defines` (the work endorses that a being is a person in its own right, whatever its origin,
or condemns the opposite: *Pokémon: The First Movie*, *Blade Runner*) · `contested` · `unmarked`. It
records the sympathy for the product and the theses on copies and personhood, a major theme of the
corpus, without making them a view of genetic science.

Ideas are judged from the work's own point of view, never by whether they are good science (curator:
a film is not a research paper). `overall_portrayal` is then derived from both with a rule fixed
before the pilot: a `hereditarian` stance makes it negative, as the rubric counts hereditarian
prejudice; otherwise it follows `science_valence`. On the pilot the result is compared with the
existing values.

On the pilot the derived value matched the site's existing value in 17 of 18 works for one coder
and 16 of 18 for the other (`pilot/results.md`); the revisions above fix the gaps the coders
found, and the validation set tests them again. If they agree,
portrayal stays derived. If not, the disagreements show what the element judgements miss
(perhaps genre, or a thesis carried by the whole story), and the rule or the context is revised.

## 5. Examples

**Jurassic Park** (fact coding in `2_facts.md` §7):
- action 1, the cloning: `condemned` (it brings the deaths; its purpose is spectacle for profit;
  the warning of action 3 is ignored). Action 7, the halt: `endorsed`.
- HA Hammond: `contested` (well-meaning, wrong); MA Malcolm: `endorsed`; NE Nedry: `condemned`;
  DN dinosaurs: `unmarked`; ID "life cannot be contained": `endorsed`.
- direction: the cloning (+1, condemned) and the halt (−1, endorsed) both give −1 in the top tier:
  negative.
- fate_earned: NE, killed by the dinosaurs he freed for money: `yes`; the visitors and staff killed:
  `no`.
- portrayal derived: negative.

**The Bad Seed** (fact coding in `2_facts.md` §7):
- ID "evil is inherited": `endorsed` (the story bears it out: Rhoda kills like her grandmother;
  the argument against it, action 6, fails).
- RH Rhoda: `condemned`; CH Christine: `endorsed`; RB's concealment (action 2): `contested`.
- fate_earned: RH, killed by lightning after her murders: `yes` (the ending imposed by the
  Production Code).
- portrayal derived: negative (the hereditarian idea is endorsed; the rubric counts hereditarian
  prejudice as negative).

## 6. Makers' intent (postponed)

What the makers (writers, directors, producers, source authors; not distinguished, curator) said
they meant: `stated_intent` (`warn` · `endorse` · `explore` · `entertain` · `not_documented`) with
the quoted evidence and its source, never from critics. To be compared with portrayal (`warn` ↔ negative, `endorse` ↔
positive, `explore` ↔ mixed or contested, `entertain` ↔ neutral). To be reviewed with the curator
before it is used.

The makers' intent is read not from the dossier, which covers the plot, but from the source texts
downloaded for each work (`data/sources/<id>/`), in the sections where makers' statements usually
appear: Production, Development, Writing, Themes.
