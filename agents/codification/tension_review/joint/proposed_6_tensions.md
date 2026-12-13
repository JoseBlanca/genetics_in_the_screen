# Coding genetics stories, 6: elemental tensions

Proposed draft 14 (2026-12-12), by reviewers R1 and R2. It would replace draft 13. The reasons for
each change are in `for_the_curator.md`, and every old number is mapped in `mapping.md`.

Points where the two reviewers still differ are marked **[OPEN: R1 … / R2 …]**. After R2's
review (`changes_R2.md`) and R1's final pass, none is open: the curator's proposed A1f (A2) is
to be tested in the trial.

## What an elemental tension is (curator, 2026-12-10)

The prototypical stories (`5_prototypes.md`) are not the essential units: they are **composed of
elemental tensions**, as compounds are of elements, and the tensions are what speak powerfully to
any human. A story is a compound of elemental tensions; a prototype is a compound that recurs
(Frankenstein: knowledge and power, with maker and made). Called "atoms" in earlier drafts and
reviews; "tensions" for short in the text.

**An elemental tension is a tension between two goods that reflects a fundamental, inescapable
human tension**: anyone would like to have it both ways, so there is no solution, only compromise. Do I
go to the cinema alone, as I fancy, or visit my mother, who will be happier? Duty to the community
or freedom for the individual; care for others or living one's own life on one's own terms;
obedience to an authority or rebellion against it. Because they are inescapable, they interest us
and they cause conflict.

In Haidt's terms, **a tension between two goods is a conflict between two moral foundations**
(care, fairness, loyalty, authority, sanctity, liberty), not between a foundation and its
violation: in vitro fertilisation can set care against sanctity, a quarantine care against
liberty, a kept secret loyalty against fairness. Each tension below names the goods its poles
rest on.

> **Proposed changes to the definition (for the curator's decision; not yet part of the
> definition above).**
>
> 1. **Symmetric tensions (both reviewers).** After "a tension between two goods", add: "*or
>    between the same good held by different people (oneself and others, one's own and
>    strangers, one person and many)*".
>    - Without this clause, B1, B2 and B3 do not meet the definition: there the good on both sides
>      is welfare or a bond.
>    - Yet the old 2.1, 2.3.1 and 6 that they replace are among the most frequent tensions in the
>      runs (64 of 357 adjudicated entries).
>    - The dilemma literature counts them as the purest dilemmas: Marcus 1980 (Sophie's choice);
>      Sinnott-Armstrong 1988.
> 2. **The goods (both reviewers).** Replace "two moral foundations" with "*two goods from the
>    vocabulary below; the moral foundations are one of its sources*". The foundations lack
>    possession, truth and mastery, which are the goods of the old 2.4, 2.5 and 1.1.
> 3. **Staging (both reviewers).** Add: "*A work may stage a tension as a **collision**, with both
>    goods given their due, or as a **contest**, with one pole carried only by its corruption
>    (greed for one's own life, cruelty for order, hubris for knowledge). Both are the tension.
>    The difference is recorded in `register`.*"
>    - In stages 2 and 3, 119 of 131 adjudicated entries for the old 2.1, 2.1.1, 2.4 and 1.1 were
>      answered for the same pole. This is the line Hegel, Bradley and Heilman draw between tragedy
>      and melodrama.
>    - It never removes an entry. Greed stays "the extreme" of a good, as the curator ruled.

Rules:
1. **Tensions and prototypes are both results of the analysis, never coded labels.** The lists here
   and in `5_prototypes.md` are **references**: hypotheses to compare with what the analysis
   finds, which may be these tensions or others.
2. **The coding must record the information from which tensions can be found.** For each
   tension, "In the coding" says which coded facts show each pole, and "Gaps" says what the coding
   cannot yet record.
3. **Presence and answer are coded apart.** The fact coding shows that a tension is staged; the
   value judgement analysis shows the work's answer.
4. **A tension may motivate a slot, never be one** (`1_foundations.md` principle 7).
   - Every slot must be answerable by a coder who has never heard of the tension.
   - The coding must be able to record the tension's absence, its other answer, and tensions not
     listed here.
   - The fact and judgement coders do not read this document.

---

## The principle of distinctness

**A tension is a pair of goods, each named with whose good it is.** Two entries are the same
tension when their bearers act or argue for the same pair of goods.

- **Subkind.** The same pair over a different object (what is made, which death, whose bond) is a
  different subkind of the same tension.
- **Facet.** Everything else is a facet, recorded in the entry and never a separate number:
  - who carries the poles, and their relation (maker and made, parent and child, owner, state,
    scientist and subject, strangers);
  - the beneficiary;
  - the event that stages the conflict (a rescue, a harvest, a cover-up);
  - the scale;
  - the mode.

A disagreement over a subkind or a facet is not a disagreement over the tension.

This is the one principle of division that classification theory asks for at each level: Propp
on the folktale, Dundes on the motif index, and Holsti and Krippendorff on content categories.
The old list mixed five principles of division (goods, relations, objects, plot events, opponents),
and every crossing needed a precedence rule.

### The goods

Each pole names its good from this list, in a field `good`. **For welfare and bond, the field
also says whose** good it is: the agent's own, its kin, its partner, its group, strangers, one
person, many people, or future people.

| Good | What it covers | Sources |
|---|---|---|
| **welfare** (whose) | life, health, relief from suffering, interests (wealth, power, credit, survival) | care (Haidt); benevolence, universalism, power, achievement (Schwartz); beneficence |
| **freedom** | living one's own life on one's own terms; bodily autonomy; conscience | liberty (Haidt); self-direction (Schwartz); autonomy |
| **inviolability** | not to be used, owned, harmed or disposed of: dignity, not price | Kant; rights (Nagel); non-maleficence |
| **possession** | the claim of whoever made, bred, bought or keeps a being to use and dispose of it | respect for prior possession (Curry et al. 2019); Locke's workmanship |
| **bond** (whose) | what kin, a partner or a group may ask; belonging | loyalty (Haidt); special obligations (Nagel); helping kin (Curry) |
| **order** | authority, law, norms and taboos, security, conformity, a protective authority | authority (Haidt); security, conformity, tradition as rule (Schwartz) |
| **the given** | what is not of human making: nature's or God's order, finitude, the boundaries of kinds, the unchosen child | sanctity (Haidt); tradition, humility (Schwartz); giftedness (Sandel) |
| **mastery** | the knowledge and power to make, heal, improve, design and secure | achievement, stimulation (Schwartz); Sandel's "drive to mastery" |
| **truth** | the right to know; honesty | Kidder; Bok |
| **desert** | what is earned or deserved: merit, fair shares, punishment due | fairness as proportionality (Haidt; Atari et al. 2023) |

Two further goods, **rigour** and **caution**, belong to kind F (inquiry), where they are set
against the leap and against urgency. Mercy and protection count as welfare.

### The layers

| Layer | What it records | Answered by | Kinds |
|---|---|---|---|
| **goods** | what should be done: two goods that cannot both be had | the side the work endorses | A–F |
| **accounts** | what we are: an account of what decides a person's nature, identity or standing, argued or put to a test by events | the account the story world bears out | G |
| **struggle** | the fight against a force without a will | the outcome | H |

These are Aristotle's ethos (character shown in choice), dianoia (thought argued or proved) and
pathos (the suffering and struggle of the action).

**One conflict gets at most one entry per layer.** An entry in one layer is never a second number
for an entry in another. Examples:
- the treatment of a made being (C1) and whether it is a person (G3) can both be recorded;
- a made epidemic (H1) and the warning against making it (A1) can both be recorded.

### The analyst's tests

1. **The two-loss test** (it names the goods). Complete in the story's terms:
   - "If ___ wins, ___ loses ___";
   - "if ___ wins, ___ loses ___."

   The two goods lost, each with whose they are, fill the two `good` fields. This is "anyone would
   like to have it both ways" made operational.
2. **The key** (it gives the tension). Ask the questions below in order; the first "yes"
   decides.
3. **The re-entry step.** After the key, ask whether any bearer acts or argues, in a scene, for a
   good outside this pair. If so, run the key again for that good: it may be a second entry.
   - A new bearer of a good already in the pair stays in the first entry.
   - So does another victim, or another beat of the same struggle.
4. **The swap test** (it guards against second numbers). Change the bearers or their relation:
   the maker into a buyer, the father into a stranger, the state into a company. If the two lost
   goods stay the same, it is the same tension, and only the subkind or a facet changes.
5. **Name the tension before the case.** Named cases ("forbidden kinship", "Have I the right?")
   are subkinds, chosen after the tension, never used to find it.

### The key

**Layer first:**
- Is an account of what someone or something *is* argued, or tested by events? Record it in **G**
  (and go on).
- Is a force without a will fought? Record it in **H** (and go on).
- Then, for a conflict between goods, ask the questions in order:

1. Is it whether something should be made or changed **at all** ("never", not "not yet")? The
   thing may be a being, a body or a birth, a society, a boundary of kinds, or a death. → **A1**
   - *(Curator's proposal.)* Is it whether the body's inside, or the dead, should be opened,
     handled, shown or faced at all? → **A1f** (recording whether the facing side acts for
     `mastery` or `truth`; see A1f)
2. Is it how knowledge is sought?
   - Evidence against the leap → **F1**.
   - Wait against act now → **F2**.
3. Is it whether a truth is told or known, for the good of those kept from it, of a group, or of
   a privacy that was promised? → **E1** (a secret that serves only the keeper's own interests is
   B1)
4. Is it what someone deserves?
   - Earned against given by birth → **E2**.
   - Punish against forgive → **E3**.
5. Is a being's body, life, labour or person the **instrument** of a purpose? This is the
   opportunistic harm of Quinn 1989: the being is made, bred, sold, harvested, tested on,
   possessed or disposed of. → **C1**
6. Does the claim on a person rest on an **order**: a command, a law, an office, a membership, a
   norm or taboo, a role, or a protective authority? → **D1**
   - If the claim rests on the agent's own power or ambition, it is **B1**, even when the agent
     holds an office.
7. Whose goods are weighed?
   - The agent's own against others' or a bond's → **B1**.
   - A bond's against a wider or competing claim → **B2**.
   - One person's or a few against the many's → **B3**.
8. No pair fits: a **new** tension, recorded as a pair of goods (with `good` on each pole).

The order matters only for a single conflict that seems to fit two questions. Each question asks
about the goods, so a new case is decided by the principle and not by adding a new rule.

---

## How a tension is staged

| Mode | What the story shows | Example |
|---|---|---|
| **dilemma** | one character holds both poles, torn or undecided between them, and the hesitation is shown | Lamar, between his duty to the rules and his sympathy for Vincent |
| **opposition** | each pole carried by a different character | Hammond's dream against Malcolm's warning |
| **implicit** | one pole carried by a character; the other only harmed, with no character acting or speaking for it: it is the viewer's. The story has already chosen | the corporate villain who sacrifices the public for profit |

**Presence**
- A tension counts as present when one pole is carried on the genetic thread **and the other
  pole's good is visibly at stake**: harmed, argued for, or defied.
- The greedy villain counts, because his victims are harmed. Ambition that harms no one, or
  science that is plainly good, stages nothing: the coding must be able to say that a tension is
  absent.

**Visibly at stake** means in the story: the other pole's good is carried, argued or harmed in a
character or a group the story names and shows.
- The viewer can stand for the unstaged pole of an implicit tension, but not for the harm: a
  villain stages B1 only if someone the story shows is harmed.
- A critic's reading, or a fact about the production, never carries a pole.
- Unborn and future people can carry a pole when a character argues or acts for them.

**Argued for, and carrying a pole**
- A character carries a pole by acting or speaking for its good, even without arguing it.
  "Argued for" means argued or acted for in a scene.
- These carry no pole:
  - a single warning with no follow-up;
  - a line about a fate;
  - a side effect;
  - a threat never carried out;
  - an objection only implied by another character's reply;
  - a victim who only suffers or complies;
  - a character who acts only after the harm, to undo it.
- A catastrophe that proves a warning right is its follow-up.
- The dossier's own framing lines ("Framing", "Message", how the work presents them), a critic
  quoted there, and a maker's statement never carry a pole, show a harm or show the answer.
- **An implicit tension needs a weighed harm:** the story shows the harm falling on someone it
  names, and dwells on it as a harm, a cost or a wrong.

**Central** (test, stage 2). A tension is central when it launches the genetic thread's main plot
and is staged again, or the climax is set in it, or the resolution settles it. Several tensions can
be central. These are secondary:
- a premise that only sets the story going;
- a backdrop;
- a frame whose outcome is not given;
- a conflict argued in one scene that the resolution does not settle;
- a cost the resolution names;
- a closing vow;
- a conflict that arises only in the last scene.

Centrality is judged within the genetic thread.

**Repeats.** The same tension may be recorded twice in one work for two distinct conflicts, each
with its own bearers and its own outcome (*Warning Sign*: B3a containing and B3b rescue). Add a
`conflict` label to each.

**Mode rules**
- A character who changes sides is not a dilemma: the change shows the answer, and the mode is set
  by who carries the poles.
- A dilemma needs the hesitation shown.
- The struggle layer (H) is an opposition unless someone hesitates over whether to struggle.
- The computed mode:
  - **dilemma:** one agent with acts or motives on both poles, a change of motive, a `doubting` or
    `regretful` attitude, a `conflicted` ethics, or a `defies: refusal` of its own;
  - **opposition:** the poles carried by two agents, each with acts or `argue` for its pole. A
    harmed character who resists, flees, fights back or argues carries its pole;
  - **implicit:** one pole carried, the other only harmed.

The mode is computed, not coded. The three modes say different things: a dilemma makes the viewer
feel the pull, an opposition argues it, and an implicit tension takes the answer for granted.

**Register** (new; proposed change 3). Recorded for every goods entry:
- **`collision`:** someone the work does not condemn argues or acts for each pole, and the winning
  side is not shown to bear the loss of the other good;
- **`collision_remainder`:** the work makes the winning side bear the loss of the other good,
  shown as a loss (whether or not each pole also has an uncondemned bearer). This is Williams's moral remainder, and it is what tells "pole with a cost"
  apart from `compromise`;
- **`contest`:** no character, and not the work itself, grants the losing pole's good any weight;
  it is carried only as greed, cruelty or hubris.

The register never removes an entry.

## Facets (recorded on the entry, never a separate number)

| Facet | Values | On |
|---|---|---|
| `subkind` | the letters below, or `not_stated` | every entry |
| `good` (per pole) | the vocabulary, with whose good for welfare and bond | every goods entry |
| `relation` | maker_made · parent_child · kin · partners · owner_owned · scientist_subject · state_citizen · employer_employee · group_outsider · strangers · self · not_stated | goods entries |
| `beneficiary` | the agent · its own people · the user's purpose · the many · knowledge · not_stated | **obligatory on C1** (so that "using one for the many", Thomson's transplant case, can be recovered beside B3), and on B3 |
| `user_claim` | possession · advantage · knowledge · the_many | C1 |
| `harm` | done · allowed (Foot's doing and allowing) | B1a |
| `manner` | brother · included · tolerated · attacked | B2c |
| `against` | will · upbringing · circumstances · bonds · choice · training · several | G1 |
| `source` | natural · made · unknown | H1 |
| `scale` | person · family · community · mankind | H1 |
| `register` | collision · collision_remainder · contest | every goods entry |

## The work's answer

Each judged element that carries a pole is tagged with its pole by the analysis, never by the
judgement analyst, who does not know the tensions (as `science_valence` tags elements,
`3_judgements.md` §4). The answer is derived from these tags.

**Pole order: the first pole is always the good that limits or is owed** (the given, what is owed
to others, the wider claim, the one, someone, order, truth, desert, rigour, caution). So
`answer_pole: first` always means that the work sides with the limit. In the accounts layer, the
first pole is always **origin decides**.

| Answer | Meaning |
|---|---|
| **pole** | the work sides with one pole (say which). In layer G, the account the story world bears out |
| **compromise** | the work endorses both, or settles on a resolution that keeps both goods. A cost paid by the winning side is not a compromise (record `collision_remainder`). Keeping the old labels while changing the substance is the new side. In layer G, events bear out both, in part (a character's statement is not an event) |
| **open** | the work presents both and does not settle it |
| **no_ending** | the dossier does not tell how the conflict ends and the work has not shown which side it takes. If it has shown it, give that side and note the missing ending in `doubts` |
| **tragic** | only when the work affirms both goods and the bearers of both poles are ruined; not when it endorses one side, nor when one side or its institution survives or profits |

**Layer H** (struggle) is answered by the outcome:
- `overcome`: only when the dossier says the threat is ended;
- `survived_at_cost`: alive, with heavy loss;
- `lost`: the person dies, or the struggle is abandoned;
- `no_ending`.

**Rulings that still apply**
- **Layers A–F:** the answer is the side the work endorses, not who wins or what happens.
  - Villains who escape do not make the answer open.
  - A partial rescue is not by itself a compromise.
  - When a twist dissolves the conflict, the answer is the side the work argued before the
    twist; `open` only if it never chose.
- **Layer G:** what happens, not where the work's sympathy lies. In *Code 46* destiny is borne
  out and freedom mourned: the answer is the first pole.
- **B2c (us and them):** the pole answer, refined by `manner`.
  - *brother* and *included* are the second pole (the other);
  - *attacked* is the first (one's own);
  - *tolerated* is a compromise.

  `open` and `no_ending` apply as everywhere. A work that condemns an exclusion or an attack
  without showing another treatment answers the second pole, with manner *brother*.

---

## The structure

| Layer | Kind | Tensions |
|---|---|---|
| goods | **A. The given and the made** | A1 The given against the made (with *A1f, the curator's proposal, to be tested; a candidate A2*) |
| goods | **B. Whose good** | B1 What is owed against one's own life · B2 The wider claim against the bond · B3 The one against the many |
| goods | **C. Persons and things** | C1 Someone or something |
| goods | **D. The order and the individual** | D1 Order against freedom |
| goods | **E. Truth and desert** | E1 Truth against protection · E2 Earned against given · E3 Justice against mercy |
| goods | **F. Inquiry** | F1 Rigour against the leap · F2 Caution against urgency |
| accounts | **G. What origin decides** | G1 What makes us what we are · G2 Original and copy · G3 Product or person |
| struggle | **H. Against a force** | H1 Against nature |

There are 11 tensions in six goods kinds (12 if A1f is promoted to A2 after the trial), three
accounts and one struggle. Schwartz's circumplex
runs through the goods kinds:
- conservation against openness: A, D;
- self-transcendence against self-enhancement: B1, C;
- universalism against benevolence: B2.

---

## Layer 1: goods

### Kind A. The given and the made

What is not of human making against human will and power. Nature and tradition are akin: both are
given, both are sacred, and both are opposed to human design. This kind defines how a society sees
science and technology.

Grounding:
- Haidt: sanctity against care and liberty;
- Schwartz: tradition and humility against stimulation and achievement;
- Sandel's giftedness against mastery; Habermas's "grown" against "made"; Kass; Jonas.

#### A1 The given against the made
- **Poles:**
  - **first:** the given, respected (`good: the given`): humility before an order not of human
    making, acceptance of what is given, the boundaries of kinds, the natural term of life, the
    unchosen child;
  - **second:** human mastery (`good: mastery`): making, healing, improving, designing, securing,
    deciding over life and death.
- **The act of creation (curator):** the clear defiance is the act of making itself, not the being
  made. Whether the making defines the creature is a different question, G3: a work can condemn
  the maker and affirm the creature.
- **Staged only when** someone in the story names the making or changing as wrong in itself, or a
  catastrophe follows from the making itself (stage 2).
  - A made threat whose maker exists only in the backstory gives H1 alone.
  - Harm from the maker's other crimes, or from its use of the creature, is B1 or C1.
- **Subkinds** (by the object made or changed; one fact question: what is being made or changed?):
  - **a. a being or organism** (old 1.1): *Jurassic Park*, *The Fly*, *Deep Blue Sea*, *Splice*.
    A weapon belongs here only when someone holds that it should never be made. Its threat to the
    many is B3; an order's security is D1.
  - **b. the boundary of kinds**, crossed by human design (old 1.5): only when someone argues the
    boundary (*The Island of Dr. Moreau*, *Splice*). Mixing by an alien or natural force has no
    human will: it is G2 (identity under change) or H1.
  - **c. human bodies and births** (old 1.4): removing disease, disability and imperfection;
    selection; eugenic prevention of births and sterilisation; letting a disabled newborn die for
    eugenic reasons; forgoing children so as not to pass on a disease; choosing a partner for their
    genes; enhancement above the norm; the cure taken to be accepted. Examples: *The Black Stork*,
    *Where Are My Children?*, *Married in Name Only*, *GATTACA*, *One Piece*, *X-Men: The Last
    Stand*.
    - In the forgoing case the first pole is the given (the parents' wish for children, the
      unchosen life) and the second is the planned prevention.
  - **d. a society** (old 1.3): an order designed by science, which promises happiness, health and
    peace, against a given order (custom, the family, natural birth, faith). *Brave New World*,
    "The Masterpiece Society", *Orphan Black* (Neolution). If what is set against the design is
    liberty rather than the given, it is D1e. If both are argued, record both.
  - **e. death** (old 1.2 and 1.2.1):
    - refusing death: prolonging life, resurrecting, replacing the dead (*Godsend*, *Replicas*,
      *Blade Runner*, *Womb*);
    - choosing it: ending one's own suffering, or a mercy killing decided by someone else (*Still
      Alice*, *My Sister's Keeper*).

    Choosing one's own death stages the tension of its motive: to end suffering, A1e; as a
    sacrifice for others, B1a; out of guilt, E3.
  - **f. the body opened and the dead handled** (the curator's proposal, to be tested): see A1f
    below.
- **Told from its neighbours:**
  - **F2:** the objection is only "not yet, not like this", and the making itself is accepted;
  - **C1:** the other side defends the victim's own inviolability, not the given (*Stargate SG-1*'s
    Nirrti);
  - **D1e:** liberty, not the given, is set against a designed society.
- **Answers:** pole · compromise · open · tragic · no_ending. `science_valence` measures much of
  it; the tension adds the mode and the register.
- **In the coding:**
  - the given: `defies` (warning, ban) on the act; `argue` against before it; an endorsed
    `natural_order` idea; the maker's `fate_earned`; a cure or copy declined (success `stopped`);
    a death without resistance; the lives of carriers (`genetic_status: disease_variant`) and the
    judgement on them;
  - mastery: genetic acts with purpose `know`, `mastery`, `heal`, `enhance`, `shape_heredity`,
    `replicate` or `relieve`, and their benefits; `create`, `modify` and `prevent` (with
    `create{selection}`); `hybrid` and `kind` with several values; organisations acting on
    populations with purpose `control` or `shape_heredity` (subkind d); context `regime`; `origin`
    natural against engineered; relation `continues`; motive `love` or `self_preservation`
    (subkind e).
- **Gaps:** acceptance that is not a declined act (Roy's last speech); whether a population accepts
  its order (subkind d).

#### A1f The body opened and the dead handled *(the curator's proposal, 2026-12-12; tested as a subkind of A1, and promoted to A2 only if the trial supports it)*

> **The curator's words:** "facing our own biological workings, our innards, the gore, is a
> problem for us, but it is us. And the biological sciences deal with that. I think that's
> present in Frankenstein."

**How the reviewers placed it.** R1 first drafted it as a new tension, A2. R2 then argued, and R1
agreed, that the principle of distinctness decides by the good on the side that faces the body:
- When that side acts for **knowledge** (the anatomist, Victor's charnel-houses, a dissection, an
  autopsy), the pair is the given against mastery. That is A1's pair, so the case is a subkind of
  A1 with a new object: the body opened and the dead handled.
- Only when the facing side acts for **truth about ourselves** (this is what we are, with no
  knowledge or use sought; Nussbaum) is the pair new. Only then would it be its own tension:
  **A2, the veiled body against the faced body**.

Analysts may find it hard to tell knowledge from self-acceptance in a scene. So the case is tested
as A1f, with the second pole's `good` recorded as `mastery` or `truth`. It is promoted to A2 only
if the two analysts agree on the entries whose second good is truth.

- **Poles:**
  - **first:** the body veiled (`good: the given`, as sanctity): the integrity and decency of the
    body's inside and of the dead; the revulsion that keeps blood, organs, decay and corpses out of
    sight and untouched. This is Kass's "wisdom of repugnance", and Miller's disgust as the guard
    of moral boundaries. Respect for the dead is among the most widespread goods (burial rites;
    Antigone's duty, D1f).
  - **second:** the body faced: biology has to open it, look at it and handle it (`good: mastery`,
    knowledge sought). Or, for a candidate A2, `good: truth`: this is what we are, which is
    Nussbaum's argument that disgust hides us from our own animality and mortality.
- **Mode.** Kristeva's abject, the corpse and bodily fluids as what we expel in order to be a self
  and yet are, holds both poles in one subject. So a **dilemma** is likely where the dossier shows
  the hesitation. Shelley stages it as one: Victor trained so that "a churchyard was to me merely
  the receptacle of bodies deprived of life", and yet "often did my human nature turn with loathing
  from my occupation" (*Frankenstein*, ch. 4).
- **Staged only when** both conditions hold:
  1. Someone recoils from, objects to, or protects against the body's inside or the dead being
     opened, handled or shown, in a scene: a refusal to look, a demand to bury, a condemnation of
     dissection or grave-robbing, a disgust argued in words.
  2. Someone argues or acts for facing it: the anatomist who insists, a character who overcomes
     the revulsion, a line that says "this is us".

  Gore as spectacle is not A1f. Disgust is half of horror's normal effect (Carroll's "art-horror":
  fear and disgust at impure, interstitial beings), and counting it would put A1f in every genre
  work, as the old "defied" clause did for 1.1. Neither is a critic's "nauseating" nor a "How the
  work presents them" label ("grotesque").
- **Told from its neighbours:**
  - **A1a:** corpses used only as material for making, with no one recoiling, is A1a alone. When
    the handling of the dead is itself recoiled from and defended, both subkinds can apply. Record
    one A1 entry with the subkind the scenes stress, and the other in `doubts`. *Frankenstein*'s
    charnel-houses are both.
  - **C1:** revulsion at what is done **to someone** (vivisection of a living person or creature:
    *District 9*, *The Island of Dr. Moreau*'s House of Pain) is C1. A1f needs revulsion at the
    body itself.
  - **C1a:** a maker's disgust that becomes abandonment of its creature ("breathless horror and
    disgust filled my heart", ch. 5).
  - **G3 and B2c:** disgust projected onto a being or a group ("monster", "abomination":
    Nussbaum's projective disgust) (*The Post-Modern Prometheus*'s Mutato and the mob).
  - **G2:** whether we *are only* our bodies is an account. Record it in G2 when the story tests it
    (Brundle becoming his body in *The Fly*).
- **Examples to test:**
  - *Frankenstein* (the novel; the anatomy and charnel-house scenes);
  - *Flesh for Frankenstein* (the Baron's obsession with the innards of his assembled corpses, as
    satire);
  - *Silent Rage* (doctors over the altered genome: "as beautiful a genetic structure as anything
    created by nature" / "And as grotesque as anything created by man");
  - *The Fly* (1986; Brundle's decaying body, and Ronnie's horror at what she may carry).

  *Alien: Covenant* (no one recoils; the corpse is material: A1a, or C1 on Shaw while alive) and
  *Antiviral* (bodily matter as a commodity: C1) are not examples. A search of the 1,714 dossiers
  for anatomy and revulsion words finds 187 matches. Most are critics' labels, harm done to a being
  (C1), or corpses as material (A1a), and few record a character's recoil as a scene. So A1f will
  be rare, partly because of a gap in the dossiers.
- **Answers:** as A1.
- **In the coding:**
  - acts whose patient is a dead body, remains or body parts (`use`, `create` from remains;
    "bodies assembled from corpses", stage 1b);
  - `discover` acts that open a body to learn (an autopsy, a dissection);
  - `defies` (warning, ban) on dissection or grave-robbing;
  - `argue` with an idea of claim `body` or `natural_order` about the dead or the body's inside;
  - the judgement on the anatomist.
- **Gaps:** revulsion is a reaction, not an act. It has no slot (a `mental_state` or motive
  `revulsion` would be needed), and the dossiers seldom report it except through critics.

### Kind B. Whose good

The symmetric conflicts: the same good, welfare or a bond's claim, held by different parties
(proposed change 1).

Grounding:
- Sidgwick's dualism of self-interest and benevolence;
- the partiality debate: Godwin's fire, Williams's "one thought too many", Scheffler;
- aggregation: Taurek, the trolley problem;
- Schwartz's benevolence against universalism.

The question in each tension is *whose* good counts.

#### B1 What is owed against one's own life
- **The** fundamental moral tension (curator): everybody wants to live their own life on their own
  terms, and there is a continuous conflict with what is owed to others. Both poles are goods.
  Greed, vanity and ambition at others' cost are the extreme of the second; self-sacrifice is the
  extreme of the first.
- **Poles:**
  - **first:** what is owed to others (`good: welfare` of others, or `bond` of kin or a partner);
  - **second:** one's own life, desires and interests (`good: welfare` or `freedom` of the agent),
    including money, power, pleasure, survival, love, and **credit and recognition**.
- **Subkinds:**
  - **a. others at large** (strangers, the public): gain at others' cost (*Jurassic Park*, *Life
    Story*, *Junior*'s stolen credit); a villain who kills to remove an obstacle (*Limitless*,
    "Badge! Gun!"; facet `harm: done`); a cover-up that sacrifices others to hide one's own wrong
    (*Warning Sign*); leaving others to their fate (*28 Weeks Later*'s Don; facet `harm:
    allowed`); **self-sacrifice** (*I Am Legend*, *Contagion*'s Hextall, Spock).
  - **b. a bond** (kin, a partner): career against family (*Multiplicity*, *Still Alice*, *Like
    Father, Like Son*, *Code of a Killer*); a woman's choice over her pregnancy against the
    father's claim (*The Fly*; the father's claim is the first pole); growing into an obligation
    never chosen (*Starbuck*); the parents' duty against the child's own life.

    The curator's founding example (the cinema or my mother) is B1b.
- **Told from its neighbours:**
  - **C1:** the other is not used as an instrument. Removing them as an obstacle, exposing them to
    a risk, or leaving them is B1; harvesting, testing on or owning them is C1 (Quinn's eliminative
    against opportunistic harm);
  - **B2:** one of the goods is the agent's **own**;
  - **D1:** the claim on the self rests on someone's welfare or a bond's duty, not on a command, a
    norm or a taboo;
  - **E1:** a secret kept to hide the keeper's own wrong is B1a, not E1.
- **Answers:** pole · compromise · open · tragic · no_ending.
- **In the coding:**
  - own life: self motives (`wealth`, `power`, `ambition`, `pleasure`, `self_preservation`);
  - what is owed: `compassion` and `obligation` with others as beneficiary; acts within a relation
    (`genetic_parent_of`, `rearing_parent_of`, `genetic_sibling_of`): `care` and `accept` against
    `reject` or a purpose `evade`;
  - the link: `foreseen` or `intended` harm to others, `by_omission`, the help declined (`care` or
    `free`, success `stopped`);
  - self-sacrifice: the agent is also a patient, with a `life` or `body` harm `intended` or
    `foreseen` and a beneficiary other than itself;
  - within one character: a change of motive or `attitude_to_own_work`.
- **Gaps:** ordinary family relations are not coded (`rearing_parent_of` only when it is at issue);
  a credit, payment or recognition never given is not an outcome.

#### B2 The wider claim against the bond (partiality)
- **Poles:**
  - **first:** the wider or competing claim (`good: welfare` of strangers or of the other group, or
    `bond` of another family);
  - **second:** the bond (`good: bond` of my child, my family, my clan, my group, my kind),
    protected first or against the other.
- **Subkinds:**
  - **a. my own against others**: *Home* (the Peacocks' line against the townspeople's lives),
    *The Bad Seed* (Christine: her daughter against the future victims), *Contagion* (Sun Feng's
    village; Cheever warning his fiancée before the quarantine), *Lorenzo's Oil* and *Godsend* (my
    child before others, when the others' good is staged).
  - **b. bond against bond**: two families, or a partner and one's children, each with a claim:
    *Like Father, Like Son*, *Switched at Birth*, *Extraordinary Measures* (loyalty to a partner,
    Stonehill, against saving his own children sooner), *Starbuck* (his donor children against his
    family). (The account "am I the child of the blood or of
    the bond?" is G1b.)
  - **c. us and them** (old class 6): how we treat the other. We apply our values differently
    within the group and to the other. The boundary must be one the story marks: by kind, origin or
    heredity. Examples: *X-Men*, *District 9*, *Species*, *In the Flesh*, *Lilo & Stitch*
    ("ohana"), *The Good Fight* (unequal care by race).
    - Two groups that fear or attack each other stage one entry, not two.
    - The `manner` facet records the treatment the work endorses.
- **Told from its neighbours:**
  - **B1:** the agent acts for its own people, not for itself;
  - **B3:** a special tie to one side is what is weighed;
  - **C1:** a carer acting for made beings against their maker or owner is C1, not B2c. B2c needs
    the treatment of a group as a group (*Children of Auron*).
- **Answers:** pole · compromise · open · tragic · no_ending. For B2c, refined by `manner`.
- **In the coding:**
  - the boundary: `social_axis` not `none`, or acts `by_heredity` against the group;
  - as a brother: `care` or `accept` across the boundary without a change of membership;
  - included: a `member_of` that begins;
  - attacked: `damage`, `confine`, `reject`, or a `rule` with `by_heredity: yes`;
  - my own first: `love` with a relative as beneficiary, and harm `foreseen` or `intended` to
    outsiders.
- **Gaps:** tolerance is mostly the absence of an attack, and absences are not coded.

#### B3 The one against the many
- **Poles:**
  - **first:** the one or the few (`good: welfare`, `freedom` or `inviolability` of one person);
  - **second:** the many (`good: welfare` of many people or of future people).

  In philosophy, each person's inviolability (Kant) against the greatest good (utilitarianism):
  the trolley problem.
- **Subkinds:**
  - **a. containing**: quarantine, sealing, compulsory treatment; sterilisation when public health
    or the public purse is argued in a scene of its own (*Outbreak*, *Warning Sign*,
    *Contagion*).
  - **b. rescue**: helping one at a risk to the group, or leaving them; protecting one at the cost
    of exposing others, whoever the one is (*28 Days Later*'s activists and the chimpanzees);
    non-interference against rescue, a rule that protects a group's integrity against saving its
    members ("The Masterpiece Society"). Examples: *Deep Blue Sea*, *Resident Evil*.
  - **c. preventing**: destroying now to prevent an evil that is foreseen but not yet done (old
    2.9). This includes the not-yet-guilty themselves ("Genesis of the Daleks", "Have I the
    right?"; *The Boys from Brazil*) and innocents killed to stop another's evil (*Hawaii Five-O*,
    *War of the Worlds*).
- **Told from its neighbours:**
  - **B1:** the one is not the agent (self-sacrifice is B1a);
  - **C1:** the one is not used as an instrument. Organs bred for the many (*Never Let Me Go*) and
    a child's body for a cure (*The Girl with All the Gifts*) are C1 with `beneficiary: the many`;
  - **B2:** no special tie to the one is weighed (a parent who kills her child to protect others is
    B2a).
- **Answers:** pole · compromise · open · tragic · no_ending.
- **In the coding:**
  - one patient harmed `intended` or `foreseen`, with the `beneficiary` a population, an
    organisation or a group;
  - public health: `confine`, `prevent` or `care` by an organisation with consent `overridden`;
  - the rescue: `care` or `free` on a member, with harm to the rescuers `foreseen`, against the help
    declined (success `stopped`);
  - preventing: a `damage` or `prevent` with purpose `protect` and a harm `foreseen`, not yet done;
    the agent's `argue` against its own act.
- **Gaps:** rescues off the genetic thread; a rescue never considered; preventive killing is not
  computed by the frozen rules.

### Kind C. Persons and things

Dignity against price (Kant, *Groundwork* 4:434): everything has either a price or a dignity.
Whether a being may be used is the central question of this corpus: the clone as spare parts, the
creature as property, the subject as a case.

Grounding:
- Turney's Frankenstein script; Habermas on instrumentalisation; Radin's contested commodities;
- Locke's workmanship;
- Shelley's creature, "I ought to be thy Adam".

#### C1 Someone or something
- **Poles:**
  - **first:** the being is someone (`good: inviolability`): owed care, recognition, its own life
    and freedom. The pole can be carried by anyone: the being itself, its maker, a carer, a
    rescuer, an outsider (Mija, Zelda, the driver).
  - **second:** the being is something (`good: possession`, or `welfare` of the user, or `mastery`
    as knowledge): owned, used, bred, sold, harvested, tested on, controlled, abandoned or
    disposed of, and made to obey. The facet `user_claim` records which.
- **The means test:** the being's body, life, labour or person is the instrument of the purpose.
  This is Quinn's opportunistic harm; the eliminative kind is B1.
- **Subkinds** (by the user's relation to the being; `not_stated` when the dossier does not say):
  - **a. maker or owner** (old 2.4): whoever made or transformed the being, by choice or by
    accident, or bred, bought, commissioned or keeps it, and their agents (the hireling, the blade
    runner, the security chief).
    - Maker and made are like parent and child, with one difference (curator): the maker chose and
      worked to create, so the obligation is self-incurred.
    - The creature's obedience to its maker, or its revolt, is here.
    - So is the maker's abandonment of what it made.
    - Examples: *Frankenstein*, *Blade Runner*, *Splice*, *Lilo & Stitch*, *Rise of the Planet of
      the Apes*, *The Island*, *Okja*, *The Escape*, *My Sister's Keeper* (parents who conceive a
      child to be a donor), *Never Let Me Go* (a society that breeds clones).
  - **b. scientist and subject** (old 7.3): the scientist's detachment, the subject as a case and
    the protocol first, against care for the subject as a being (*Junior*, the experimenter who
    tests on unwitting subjects). This is Haynes's "inhuman researcher" as a pole.
  - **c. anyone else** (old 2.1.1): using another for one's own ends: *Coma*, *The Third Twin*. An
    animal loved as a companion against the same animal raised as food is here (*Okja*, *Boston
    Legal*), whoever bred it.
- **Facets:** `user_claim` and `beneficiary` (obligatory); `relation`.
- **Told from its neighbours:**
  - **B1 and B3:** by the means test;
  - **G3:** G3 asks whether the being *is* a person, C1 whether it is *treated as* one. Both can be
    recorded;
  - **D1:** obedience claimed by right of making or owning is C1; obedience claimed by office, law
    or group is D1.
- **Answers:** pole · compromise · open · tragic · no_ending. A maker who simply cares, with no use
  or rejection, is the tension absent.
- **In the coding:**
  - the `create` with agency `intentional`;
  - acts on a patient whose consent is not `agreed` (`overridden`, `deceived`, `unaware`,
    `coerced`, `no_one`), with harm `intended` or `foreseen`;
  - the maker's or user's later acts: `care`, `raise`, `accept` (someone) against `use`,
    `confine`, `reject`, `damage`, `halt` (something);
  - the product's `mind`; its obedience (motive `orders`, `works_under` its maker) against its
    `free` or `damage` against its maker;
  - a scientist's `use` with purpose `know`, and a change of `attitude_to_own_work` or `warmth`;
  - `beneficiary`;
  - a being made to be harvested shows it in the later `use` (a product has no consent at its
    making).
- **Gaps:** an act for selling a being, and the relation `maker_of`, are proposed terms (stage 3
  run problems).

### Kind D. The order and the individual

The claim of an order on a person, against the person's freedom and conscience.

Grounding:
- Hegel's ethical order against subjective conscience; the classroom "against society";
- Haidt: authority and loyalty against liberty;
- Schwartz: security and conformity against self-direction;
- Hirschman's exit, voice and loyalty; Thoreau and Rawls on disobedience; Dworkin on
  paternalism.

#### D1 Order against freedom
- **Poles:**
  - **first:** the order's claim (`good: order`): obedience, law, a norm or taboo, conformity,
    belonging at the group's price, security, a protective authority;
  - **second:** the individual's freedom, conscience or integrity (`good: freedom`), or a bond's
    claim set against the order (`good: bond`).
- **The tension (curator):** deciding whether an authority is legitimate or oppressive is itself
  disputed, and the characters seldom all agree. A legitimate authority can also be wrong in a case
  (the whistleblower: obedience against conscience).
- **Subkinds:**
  - **a. authority**: obey or defy, the whistleblower, orders not to rescue, which authority rules
    (temporal or spiritual: *Rightful Heir*). The paterfamilias is a case. *Divergent*,
    *GATTACA*'s Lamar.
  - **b. protection**: "for your own good"; paternalism, a protective parent or state against a
    person's own will (*TMNT*: Splinter keeps his sons hidden).
  - **c. belonging**: conform or stay true. Two sides: the outcast (be oneself, or change to be
    accepted) and the insider (stay and become complicit, or keep one's integrity and leave or be
    cast out). Leaving a community belongs here too ("The Masterpiece Society"'s colonists). Old
    2.8.
  - **d. the taboo** (forbidden kinship): a kin relation's prohibition (first pole) against love
    (second): *Code 46*, *Womb*. **[Curator's decision: both reviewers place it here, as a norm.
    The current ruling puts it under the relation's obligations (old 2.3); A1b is the
    alternative if the taboo is read as nature's order (Kass, Douglas).]**
  - **e. which society**: a structured society (security and law) against an unstructured one
    (liberty and self-reliance: the western's frontier). This is at the level of the collective,
    and usually staged by showing both (old class 3; *Code 46*'s city against the *afuera*,
    *Divergent*'s factionless).
  - **f. the bond against the law**: a person acts for a bond (burying a brother, hiding a made or
    infected child) against an order. This is Hegel's *Antigone*, whose bond is with the dead:
    the duty to bury. *GATTACA*'s Anton, who protects his brother and does not report him. (R1
    proposed it; R2 agrees. R2's earlier reading of *Antigone* as "4.1 against 4.2" was wrong:
    Antigone acts for a bond, not for her own freedom.)
- **Told from its neighbours:**
  - **B1:** a claim resting on the agent's own power or ambition is B1a, even when the agent holds
    an office (Davros, "Genesis of the Daleks"). D1 is for someone who obeys, or defies, an order
    that is not his own;
  - **C1:** obedience owed by right of making or owning;
  - **A1d:** a designed society against the given;
  - **B2a (for D1f):** a family protecting its own is D1f when what it defies is the law or an
    order as such, and B2a when what it sacrifices is the welfare of people outside (*Home*: the
    Peacocks killing townspeople is B2a). If both are staged in their own scenes, record both.
- **Answers:** pole · compromise · open · tragic · no_ending.
- **In the coding:**
  - `works_under`, `member_of`, `rearing_parent_of`;
  - orders (`instigator`, motive `orders`);
  - the subordinate's `free`, `damage`, `reject`, `defies` against the authority;
  - `member_of` that begins or ends, with its `because_of`; a `reject` of the participant by its
    group; a `modify`, `conceal` or `substitute` on oneself to be accepted; a `reveal` or `defies`
    against one's own organisation;
  - context `regime` (one value per contrasted society), `practice_at_end`;
  - the judgements on the authority and on the rebel.
- **Gaps:** a social norm defied (`defies: norm`, proposed); rejection by peers that is not an act;
  whether a population accepts its order or has it imposed.

### Kind E. Truth and desert

Grounding:
- Kidder's "right against right" paradigms (truth against loyalty, justice against mercy);
- Bok on lying;
- the right not to know in genetic counselling (Chadwick et al.; Andorno);
- Murphy and Hampton on forgiveness;
- Rawls's natural lottery and Young's meritocracy.

#### E1 Truth against protection
- **Poles:**
  - **first:** the truth told, the right to know who one is, where one comes from, what one
    carries (`good: truth`);
  - **second:** protection (`good: welfare` of those kept from the truth, or of a group), and a
    promised privacy.
- **Subkinds:**
  - **a. protection**: the kind lie, the kept secret;
  - **b. not knowing**: declining to know something about oneself (a test for one's own risk),
    with or without a stated reason. The act shows the answer: the work sides with not knowing
    unless it shows the refusal as wrong (*Still Alice*);
  - **c. the noble lie**: a deception for a people's good, its faith or unity (*Rightful Heir*);
  - **d. a promised privacy**: the keeper's legitimate privacy, such as a promised anonymity
    (*Starbuck*), kept as the curator's current text has it. *(Settled between R1 and R2: R2's
    concern was that every secret would become E1. The lines below send any secret that serves
    the keeper's own interests to B1, so E1d covers only a privacy promised by an institution or
    an agreement.)*
- **Not a cover-up:**
  - a secret kept to hide the keeper's own wrong is B1a, or C1 when its victims are used;
  - a secret that protects the keeper's own interests (money, the family's safety) is B1. In
    *Starbuck*, the family's safety is a B1b entry of its own (J-b5).
- **Examples:** *Still Alice*, *Starbuck*, *Switched at Birth*, *Like Father, Like Son*, *The Bad
  Seed* (Christine's origin), *Orphan Black*.
- **Answers:** pole · compromise · open · tragic · no_ending. A lie that is revealed while its
  protective aim is reached by other means answers the first pole.
- **In the coding:**
  - `conceal` with purpose `protect` against `reveal` with purpose `inform`;
  - `discover` and declined tests;
  - `known_at_start`, `revealed_late`, `knows_origin`;
  - the `mind` and `bonds` outcomes of a `reveal`.

  When the reason for declining to know is identity or danger, read G1 or A1 from the purpose and
  the `argue` around the declined `discover`.

#### E2 Earned against given
- **Poles:**
  - **first:** what one earns by effort, or is fairly owed (`good: desert`): merit, fair shares;
  - **second:** what birth gives (`good: the given` as privilege): genes, class, lineage, sex, a
    designed superiority.
- **Grounding:** Hegel's collision of birth: "differences of birth ... given by custom or law the
  power of an unsurmountable barrier".
- **Staged only when** someone argues desert. Unequal upbringing with no effort weighed is G1a (J-b3:
  *The Marching Band*). Winning by experience is not merit (*Star Trek II*: G1a).
- **Examples:** *GATTACA*, *Life Story*, *Code 46*.
- **Answers:** pole · compromise · open · tragic · no_ending.
- **In the coding:** `rule` and `reject` `by_heredity` on jobs and rights; `access: unequal`;
  `substitute` (passing); the `success` of the unendowed.
- **Gaps:** a credit, payment or recognition never given.

#### E3 Justice against mercy
- **Poles:**
  - **first:** guilt, perceived worthlessness, punishment deserved, of oneself or of another
    (`good: desert`);
  - **second:** acceptance and forgiveness of past deeds (`good: welfare`).
- **Notes:**
  - Self-harm out of guilt is its sharpest staging; so are the maker who cannot forgive itself and
    the creature deciding whether to forgive its maker.
  - Revenge alone, with no forgiveness or guilt at stake, does not stage it.
- **Examples:** *Deep Blue Sea*, *Frankenstein*.
- **Answers:** pole · compromise · open · tragic · no_ending.
- **In the coding:**
  - `attitude_to_own_work: regretful`;
  - an act whose agent is also its patient, with a harm and purpose `punish`; `damage` with
    purpose `punish`;
  - forgiveness: an `accept` that restores a bond after a harm;
  - `fate_earned`; changes of judgement on a participant.
- **Gaps:** forgiving oneself; guilt in participants other than scientists.

### Kind F. Inquiry

The goods of inquiry itself, whoever carries them, lay or expert (curator, 2026-12-11).

Grounding:
- Kuhn's essential tension between tradition and innovation;
- Reichenbach on discovery against justification;
- Epstein's *Impure Science*;
- the precautionary principle against the "right to try".

#### F1 Rigour against the leap
- **Poles:**
  - **first:** patient, methodical work, proof and evidence, the consensus (`good: rigour`);
  - **second:** the intuitive leap, belief before or beyond the evidence: a hunch, a model,
    faith, dissent from orthodoxy.
- **Subkinds:**
  - **a. the leap** (*Life Story*);
  - **b. faith against proof** ("Rightful Heir");
  - **c. orthodoxy against the dissenter**: both sides claim evidence (*Life in Bloom*).
- **Answers:** pole · compromise · open · tragic · no_ending.
- **In the coding:** scientists' `method` (`rigorous` · `intuitive`); two on one `discover` race
  (`rival_of`); `argue` about how to proceed; the `success` of each.
- **Gaps:** `method` is probably often `not_stated`.

#### F2 Caution against urgency
- **Poles:**
  - **first:** trusting the slow, safe method and those who know it (`good: caution`);
  - **second:** persistence and urgency, the refusal to wait (a child is dying now), by an outsider
    or by an expert who breaks the rules.
- **Told from:**
  - **A1:** the objector would accept the work done later and more safely;
  - **F1:** the objection is to wait for trials or approval, not about evidence.
- **Staged only when** someone argues or acts for caution or for urgency. A method that goes wrong
  is not F2.
- **Examples:** *Lorenzo's Oil*, *Extraordinary Measures*, *Junior*, *Contagion*.
- **Answers:** pole · compromise · open · tragic · no_ending.
- **In the coding:** a review board's, an institution's or experts' `argue` against, `reject` or
  `rule` against an act; acts with `defies` (warning, ban) and purpose `heal` or `know`; their
  `success`; the `borne_out` of the ideas at stake.

---

## Layer 2: accounts

### Kind G. What origin decides

What we are, not what we should do. These are not tensions between two goods but disputed answers
to "what am I?".
- **Recorded only when** the story tests an account: someone asserts it, or events bear it out or
  not.
- **Answered** by the account the story world bears out (the tested idea and its `borne_out`,
  `2_facts.md` §1.2), not where the work's sympathy lies.
- **The first pole is always "origin decides"**, so the layer measures how far the corpus bears out
  genetic essentialism.
- **Grounding:** Nelkin and Lindee's *DNA Mystique*; Dar-Nimrod and Heine; Lévi-Strauss's nature
  against culture; Kirby on *GATTACA*.

#### G1 What makes us what we are
- **Accounts:**
  - **first:** origin decides (genes, birth, design): what is inherited will out;
  - **second:** something else decides. The facet `against` says what: the will (old 5.1),
    upbringing or circumstances (old 5.2; Pygmalion), the bond, the choice, training, or several.
- **Subkinds** (by what is decided):
  - **a. character and fate** (old 5.1, 5.2). Examples: *The Bad Seed*, *Alraune*, *Trading
    Places*, *Twins*, *GATTACA*, *The Boys from Brazil*, *Star Trek II*. Cases:
    - blaming one's genes (genes as an excuse);
    - designed lives: Habermas's lost authorship;
    - fixed against directed heredity: *Life in Bloom* (Michurin), a stage 2 case;
    - a made being's nature resurfacing against its training (animal nature will out).
  - **b. kin and group** (old 5.4): am I the child of the blood or of the bond; do I belong to the
    group I was born or made into, or where I choose and am accepted. *Switched at Birth*, *Like
    Father, Like Son*, *X-Men*, *Lilo & Stitch*.
  - **c. role** (old 5.5): I am the role assigned to me (by sex, by birth, by what I was made for),
    or what I choose to be. Gender roles are its main case (*Junior*). A product's refusal of the
    use it was made for is C1; it is also G1c only when the role itself is argued.
- **Staged only when** someone tries to be otherwise than their endowment predicts, a prediction or
  classification is set against a will or an upbringing, or heredity wins against an upbringing or
  training that someone tried. If no one argues or tries the alternative, G1 is absent.
- **In the coding:**
  - the tested idea in asserting form ("heredity decides X") and its `borne_out`;
  - a genetic prediction or classification (`discover`, `rule`, `reject` with `by_heredity`) and
    the participant's acts against it (`conceal`, `substitute`, `defies: ban`);
  - `decided_by` (will · upbringing · circumstances), which fills `against`;
  - `expression: contrary`;
  - `raise`, `substitute` and swaps with `by_heredity: yes`; `shares_genome_with` raised apart;
  - `genetic_parent_of` against `rearing_parent_of`; `member_of` and its changes; `knows_origin`;
  - `social_axis: sex_gender`; acts on a role (purpose `labour`, `reproduce`).
- **Gaps:** a social expectation that is not a law (`defies: norm`, proposed).

#### G2 Original and copy
- **Accounts:**
  - **first:** identity follows the body's making. A copy from the same genome is, or can be, the
    person; a self remade by mixing or change is no longer that person;
  - **second:** identity lies in the continuing mind, memories and history. Each is unique: a copy
    is a different person, and a changed self is still oneself.
- **Orientation** (R1 and R2): the first pole is "origin decides", as in the rest of layer G.
  This is the gene as the self in Nelkin and Lindee's terms: the same genome, the same person. It
  flips the old 5.3, whose first pole was "each is unique" (12 entries, a mechanical flip).
- **Cases:** identity under change, such as mixing by an alien or natural force (*Annihilation*;
  old 1.5's alien case). Identical twins alone do not count.
- **Examples:** *Moon*, *The 6th Day*, *Multiplicity*, *Dual*, *Bigfoot vs Krampus*,
  "Rightful Heir".
- **In the coding:** `shares_genome_with` with at least one `clone`; `continues`;
  `genetic_source_of`; `knows_origin`; `substitute`; ideas of claim `identity`.

#### G3 Product or person
- **Accounts:**
  - **first:** a made or changed being is defined by its making or change: a product, lesser, no
    longer human, whatever it feels;
  - **second:** it is a person in its own right, by its mind, memories and acts.
- **Widened** to beings changed by disease or experiment (*Happiness*: are the infected still
  persons?).
- **Examples:** *Blade Runner*, *Pokémon: The First Movie* ("beings are not judged by their
  origin"), *Never Let Me Go* (the Gallery), *Species*, *Orphan Black* (the Proletheans'
  "abominations", when they oppose the beings rather than the making).
- **Within the layer:** G2 asks whether a being is *this* person, G3 whether it is a person *at
  all*.
- **In the coding:** products with `mind: person`; `accept` of a product as a person, `reject`,
  `use` or a `rule` on products by origin; `kind` or `origin` `contested`; ideas of claim
  `identity`; `identity_stance` (`3_judgements.md` §4).

**Answers (G):** pole (the account borne out) · compromise (events bear out both) · open ·
no_ending.

---

## Layer 3: struggle

### Kind H. Against a force

#### H1 Against nature (curator)
- **The conflict:** people must survive and overcome a force without a will, or one the story
  treats as such: a catastrophe, an epidemic, a predator, a hostile environment, a hereditary or
  chronic disease fought by a person or a family.
  - An opponent with ends of its own (invaders, a villain) is not a force.
  - Nature here is a threat, not the sacred order of kind A; the same story can show both faces.
- **Hegel:** illness is "only the occasion" for the true collision, so H1 usually comes with a goods
  entry (F2 in *Lorenzo's Oil*).
- **Facets:** `source`; `scale`. Where the threat comes from decides its meaning in this corpus:
  - a natural threat that science overcomes (science as the rescuer);
  - a threat made by humans and released. That is H1 *and*, when someone in the story carries or
    opposes the making, A1a: two entries on two layers.
- **Answers:** overcome · survived_at_cost · lost · no_ending, from `practice_at_end` of the
  pathogen or released product and the fates of the populations.
- **Examples:** *Contagion*, *Outbreak*, *The Andromeda Strain*, *Island Claws*, *Lorenzo's Oil*,
  *Still Alice*.
- **In the coding:**
  - agents with agency `nonvolitional`, `instinctive` or `none` whose harm falls on a population;
  - the `origin` of the threat and the acts that released it;
  - the counter-acts (`care`, `prevent`, `confine`, `damage` of the threat) and their `success`;
  - `practice_at_end` and the fates.
- **Gaps:** natural threats off the genetic thread are not coded, which is probably right.

The struggle against oneself (old 4.1, growth) is not recorded. A divided self is the dilemma mode
of any tension. The hero's growth is a plot shape (Booker's Rebirth, Tobias's maturation), reported
by the prototypes. Its relational cases are B1b (*Starbuck*) and D1b (*TMNT*).

---

## What remains of precedence

There is no precedence list. What remains is the key's order of questions, and the "told from"
line of each tension. Each line asks about the goods or about a fact:

| Line | Test |
|---|---|
| A1 against F2 | "never" against "not yet" |
| A1 against C1 | does the other side defend the given or the victim's inviolability? |
| C1 against B1 and B3 | the means test: used (opportunistic) against removed, exposed or left (eliminative or allowed) |
| B1 against B2 against B3 | whose goods: the agent's own; a bond's against a wider claim; one's against many |
| D1 against B1 | does the claim rest on an order, or on someone's welfare or the agent's own power? |
| D1 against C1 | obedience by office, law or group, or by making or owning? |
| E1 against B1 | whom the secret serves: those kept from the truth, a group, or a promised privacy (E1); or the keeper's own interests (B1) |
| D1f against B2a | is what the bond defies the law or an order as such (D1f), or the welfare of people outside (B2a)? |
| E2 against G1a | is desert argued? |
| A1f against A1a, C1, G3, B2c (proposed) | revulsion at the body itself, and only if someone argues for facing it; not the making alone (A1a), not what is done to someone (C1), not disgust projected onto a being or a group (G3, B2c) |
| any layer against another | no precedence: one entry per layer |

The old precedence items and tie-breakers are mapped in `mapping.md` §3.

---

## How tensions can be found

The method is in `4_analysis.md` §3.

**The measurement is the direct analysis** (curator, after the pilot). Two tension analysts read
each work independently, and an adjudicator settles their disagreements.
- Agreement is reported at three levels: kind, tension and subkind. A disagreement over a subkind
  is not a disagreement over presence or number.
- A validator checks that each entry's pair of `good` values matches its tension, and flags two
  entries in one work with the same pair and overlapping bearers.

**The tensions computed from the coding are a check.** They tie each tension the analysts find to
coded facts (the "In the coding" lines), and they flag tensions the analysts may have missed.

For tensions to **come out** of the analysis rather than be imposed, there are two tracks:
1. **Confirmation:** the pole-indicator rules checked against the analysts, with precision and
   recall per tension and per subkind.
2. **Discovery:** a works × features matrix, decomposed, with the components named by the
   curator. "New" tensions are recorded as pairs of goods, so recurring new pairs can be counted.

## Prior work

| Author | What it gives us |
|---|---|
| Haidt, moral foundations; Atari et al. (2023) | the goods; proportionality as desert |
| Schwartz, basic human values | opposite values that conflict; the axes conservation against openness (A, D), self-transcendence against self-enhancement (B1, C), benevolence against universalism (B2) |
| Curry, Mullins and Whitehouse (2019), morality as cooperation; Locke | possession as a good (C1's second pole); kin against group |
| Nagel, "The fragmentation of value"; Kidder | sources of value; "right against right" paradigms, a check of coverage |
| Berlin, value pluralism; Williams, "Ethical consistency" | incommensurable goods; the moral remainder (`collision_remainder`) |
| Marcus; Sinnott-Armstrong | symmetric dilemmas (kind B; proposed change 1) |
| Hegel, *Aesthetics* I.iii, "The collision"; Bradley | three kinds of collision: natural (H1), of birth (E2, G1) and of ethical powers (the goods layer); tragedy as right against right (`tragic`) |
| Heilman; Brooks; L. Williams | tragedy against melodrama; the register field |
| Aristotle, *Poetics* | ethos, dianoia, pathos: the three layers |
| Propp (ch. 1); Dundes; Holsti; Krippendorff; Bowker and Star | one principle of division per level: the diagnosis of draft 13 |
| Polti; Souriau; Greimas | Polti multiplies conflicts by relation; Souriau and Greimas separate the value from the roles. So relations and beneficiaries are facets. The semiotic square gives the logic of the answers |
| Ranganathan; the Gene Ontology | faceted classification; genus and differentia; annotation to the most specific term with the parents implied |
| MacQueen et al.; Rosch | codebook entries with "told from" lines; categorisation by exemplar, which is why case names come after the tension |
| Tomashevsky, "Thematics"; Thompson's motif index | themes divide down to motifs: a hierarchy of kind, tension and subkind |
| Lévi-Strauss | myth mediating a contradiction; nature against culture (layer G) |
| Propp; Booker; Tobias; Campbell | plot-level types, with `5_prototypes.md`; growth as a plot shape, not a tension |
| Sandel; Kass; Habermas; Jonas; Evans | giftedness against mastery as one argument across cloning, enhancement and eugenics (A1) |
| Douglas, *Purity and Danger* | purity as the defence of a classification (A1b; the taboo, D1d) |
| Kristeva, *Powers of Horror*; Miller, *The Anatomy of Disgust*; Nussbaum, *Hiding from Humanity*; Kass; Carroll, *The Philosophy of Horror*; Creed; Richardson, *Death, Dissection and the Destitute*; Sawday, *The Body Emblazoned* | A1f, a candidate A2 (the curator's proposal): the abject; disgust as a guard of boundaries (Miller, Kass) or as hiding from our animality (Nussbaum); disgust as horror's normal affect, hence the strict presence rule (Carroll); the history of dissection and its revulsion, contemporary with *Frankenstein* (Richardson) |
| Kant; Foot; Thomson; Quinn | dignity against price (C1); doing against allowing (B1a's `harm`); opportunistic against eliminative harm (the line between C1 and B1) |
| Sidgwick; Godwin; Williams; Scheffler; Taurek | self against others (B1); partiality (B2); the numbers (B3) |
| Dworkin, "Paternalism"; Hirschman | D1b; D1c |
| Bok; Chadwick et al.; Andorno; Murphy and Hampton; Rawls; Young | E1, E2, E3 |
| Kuhn, *The Essential Tension*; Reichenbach; Epstein | kind F |
| Nelkin and Lindee; Dar-Nimrod and Heine; Kirby | genetic essentialism; "origin decides" as layer G's first pole |
| Turney, *Frankenstein's Footsteps* | the Frankenstein script as a compound (A1a, C1a, E3, H1). The maker–made relation facet recovers it across tensions |
| Haynes | stereotypes of the scientist as character types (C1b), not tensions |
| Stacey; van Dijck; Nerlich, Clarke and Dingwall | the clone and sameness (G2); the boundaries of humans, animals and machines (A1b, G3) |
| Wald, *Contagious*; Tudor | the outbreak narrative (B3a with H1); threats sorted by source (H1 `source`) |
| Lehnert; Elson; Finlayson; Bamman et al. | computational precedents |

## Gaps, summarised

| Gap | Tensions |
|---|---|
| whether a population accepts its order | A1d, D1e |
| acceptance of death that is not a declined act | A1e |
| tolerance, as the absence of an attack | B2c |
| judgements on pole-carrying elements outside the minimum set | all |
| a social norm defied (`defies: norm`, proposed) | D1, G1c |
| how a scientist does science (`method`, probably often `not_stated`) | F1 |
| rejection by peers that is not an act | D1c |
| forgiving oneself; guilt outside scientists | E3 |
| a credit, payment or recognition never given | B1a, E2 |
| ordinary family relations not coded | B1b, B2 |
| rescues off the genetic thread; a rescue never considered | B3b |
| the user's relation to a made being often not stated (`maker_of`, an act for selling: proposed) | C1 (the subkind only) |
| revulsion as a reaction (not an act; seldom in dossiers except through critics) | A1f |
| the new fields `good`, `subkind`, the facets and `register` need `pilot/tension_format.md` | all |
