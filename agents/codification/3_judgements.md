# Coding genetics stories, 3: judgements (draft 4, 2026-11-26)

Value judgement coding. How the work judges what happens. Read `1_foundations.md` first. The input is the fact
coding of the work (`2_facts.md`) and its dossier.

## 1. What the value judgement coding does

Works rarely state their judgement: no one in a film lists the arguments for and against. The
judgement shows in **intentions** (selfish or not), **consequences** (who suffers what) and **what
befalls each participant** in the light of what it did or was. The coder reads the coded facts with the
dossier and infers the work's judgement on each element.

Rules:
1. **An inference, not a formula** (curator). Most judgements follow from intentions and
   consequences, but not all: *The Black Stork* shows a harmful, unconsented killing and endorses
   it. The coder weighs the cues; the exceptions are what the study must be able to find.
2. **The work's judgement, not the characters'.** A character condemning cloning is a fact (an
   `argue` action); the work's judgement is what the story as a whole leads the viewer to think.
3. **Only when it can be clearly inferred** (curator); otherwise `unmarked`.
4. **Evidence.** Every value cites what it rests on: action numbers and their slots, a relation,
   or a dossier sentence (never a critic's).

## 2. The cues

| Cue | Where it is in the fact coding |
|---|---|
| **intention** | motives of the agent (wealth, power, ambition, pleasure, cruelty are self-serving; compassion, love, duty, redress serve others or a cause), purposes, foresight (`foreseen` harms: the risk was known) |
| **consequences** | outcomes: harms and benefits, to whom, in which domains; consent of the patients |
| **what befalls each participant** | the outcomes of the actions that end its story (S9), set against its own earlier acts |
| **focus** | whom the story follows and whose point of view it takes (the participants central to the dossier's account) |
| **explicit statements** | when present: narration, title cards, the resolution the story chooses (rare, and decisive when present) |

## 3. Slots

### 3.1 judgement (actions, relations, participants)

One slot, one scale, for every kind of element:

| Value | Meaning |
|---|---|
| `endorsed` | the work presents it favourably |
| `condemned` | the work presents it unfavourably |
| `contested` | the work clearly presents both sides and does not settle it |
| `unmarked` | no clear judgement can be inferred |

Elements judged:
- **actions:** every `core` action;
- **participants:** every participant, including the abstract ones (knowledge, ideas, practices).
  The judgement on a scientist and the judgement on the science can differ ("good science, bad
  scientist");
- **relations:** every coded relation (a father cloning himself to perpetuate himself; a rearing
  bond the work values above the genetic one).

### 3.2 fate meaning (participants)

For each participant whose story ends with a significant outcome (a death, a transformation, a
captivity, an escape, a reward), does the story link what befalls it to its own acts or nature?

| Value | Meaning |
|---|---|
| `earned` | it follows from the participant's own acts or nature: a natural consequence, a punishment, a reward |
| `unearned` | it does not: injustice, misfortune, sacrifice, luck |
| `unmarked` | no clear link can be inferred |

Combined with the outcome's valence this gives the four classic fates: earned harm (punishment,
or "a natural consequence"), earned benefit (reward), unearned harm (injustice, tragedy), unearned
benefit (luck, grace). As in *The Celluloid Closet*, the meaning is rarely stated: it is inferred
from the pattern of acts and fates (curator).

### 3.3 scientist ethics (scientists and clinicians)

How the work presents their weighing of people against the work: `scrupulous` · `conflicted`
(crosses lines but struggles or regrets) · `indifferent` · `unmarked`. Inferred from their acts,
consents obtained, foresight and motives.

## 4. Portrayal (to be tested on the pilot)

The work's overall perspective on genetics, as `overall_portrayal` on the site's statistics page
(`positive` · `negative` · `mixed` · `neutral`), with the rubric's definition: the impression about
genetic science, its practitioners and hereditarian ideas.

It is **derived** from the judgements with a rule fixed before the pilot:
1. the judgements on genetic actions weigh most, then those on abstract participants (practices,
   ideas, knowledge about heredity), then those on makers, products and carriers;
2. all `endorsed` → positive; all `condemned` → negative; both present, or `contested` among
   the weightiest → mixed; only `unmarked` → neutral.

On the pilot the derived value is compared with the existing `overall_portrayal`. If they agree,
portrayal stays derived. If not, the disagreements show what the element judgements miss
(perhaps genre, or a thesis carried by the whole story), and the rule or the context is revised.

## 5. Examples

**Jurassic Park** (fact coding in `2_facts.md` §7):
- action 1, the cloning: `condemned` (it brings the deaths; its purpose is spectacle for profit;
  the warning of action 4 is ignored). Action 8, the halt: `endorsed`.
- HA Hammond: `contested` (well-meaning, wrong); MA Malcolm: `endorsed`; NE Nedry: `condemned`;
  DN dinosaurs: `unmarked`.
- fate meaning: NE, killed by the dinosaurs he freed for money: `earned`; the visitors and staff
  killed: `unearned`.
- portrayal derived: negative.

**The Bad Seed** (fact coding in `2_facts.md` §7):
- ID "evil is inherited": `endorsed` (the story bears it out: Rhoda kills like her grandmother;
  the argument against it, action 6, fails).
- RH Rhoda: `condemned`; CH Christine: `endorsed`; RB's concealment (action 2): `contested`.
- fate meaning: RH, killed by lightning after her murders: `earned` (the ending imposed by the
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
