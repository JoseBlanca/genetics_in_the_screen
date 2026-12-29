# Conflicts sheet (B)

From one work's dossier and fact coding, write `<imdb_id>.conflicts.json` (`conflicts_format.md`).
Run the key (§2) on every candidate, settle hesitations with the tests (§6), fill the fields (§7).
Appendices, opened when the key sends you (typical situations, facts that show each code):
`_violations` (MV, NV, authority), `_mt` (MT), `_wk_ac` (WK, AC), all `conflicts_appendix_*.md`.
Traces: `[6 §n]` tensions document; `[F …]` foundations; `[S §n]` pipeline spec; `[J §9.1]` judgements.

## 0. Ground rules

The rules and examples below are guidance, not a closed list: judge each case in its context and give
your reason (in `doubts` when it is not obvious). These works are entertainment, not scientific papers:
a claim the work states and nothing in it contests is taken at face value. Mockery is contesting: a claim the work ridicules, or voices only through a figure it ridicules, is not taken at face value (a satire's eugenicist: the question is left `open`).

| Rule | Trace |
|---|---|
| The work's view decides, never yours or today's: which goods it grants, which vices it condemns, whether an authority is legitimate | [6 §8.5] [F creators r5] |
| Evidence is the dossier and the facts. A scene or a line of dialogue counts from any dossier section, even when a critic's sentence reports it (quote only the plot part); a reading or label (an interpretation, a maker's statement, the reception, "sinister") carries nothing | [6 §11] [F evidence] |
| The examples in this sheet show where a boundary lies; for the work you code, its own dossier decides | [F creators r1] |
| Presence first, then the answer. Presence not clearly inferable → no entry; present but left unsettled by the work → `open`; a field the dossier and facts do not show → its sentinel (§7, ◦), never a guess | [6 §8.3] [F creators r3] [S §3] |
| `coding_basis: anthology` → `entries: []` and one doubt | [F units] |
| A series coded in units: run the key per unit; cite only that unit's actions (shared backstory via `caused_by`); `unit` = its label; centrality judged within the unit. Otherwise `unit: not_applicable` | [F units] |
| Every unit meets the same thresholds: if a unit's dossier text cannot show the harm, who does it and the work's judgement, it gets no entry and one doubt `thin unit: <label>`; the bar is not lowered, and an antagonist's role is not the judgement | [6 §11] |
| Never coded as an entry of its own: tragedy or melodrama, ideology, the hero's growth (the growth may still decide the answer of an entry coded on other grounds) | [6 §1.3] [6 §6 AC-H1] [6 §7] |

## 1. The creators' view

How the makers present what happens, as good or bad, for the audience of their time: an inference
from the work, never a report of anyone's opinion. Weigh the cues [F creators]:

| Cue | Where in the facts [F creators] |
|---|---|
| what characters say | `argue`, `reveal`, `conceal` and their topics; counts only as far as the story backs the speaker (events prove them right, the protagonist, rewarded or punished) |
| framing | whose story (protagonist, `narrative_role` of agent and patient), genre and register, narration (`agent: the_work`), the resolution chosen (`story_end`, who is rewarded) |
| intention | `motive` (self-serving: wealth, power, ambition, pleasure, reputation, liberty, jealousy, cruelty; other-serving: compassion, love, obligation, conscience, redress; orders neutral), `purpose`, `foreseen` harms |
| consequences | outcomes, consent, and who suffers them: weigh each harm by the patient's `narrative_role`, vulnerability and whether it follows from the patient's own acts |
| what befalls each | the outcome of the action that ends its story, set against its own earlier acts |

Five rules [F creators]: (1) an inference, not a formula: exceptions exist (*The Black Stork*
endorses an unconsented killing); (2) the work's judgement, not the characters': a violator's claim
is `claimed_good`, not a granted good; (3) only when clearly inferable (§0); (4) every entry cites
what it rests on (§8); (5) never correct the work by today's view: a 1930s eugenic film's eugenics
is a good it grants.

| What the view decides | Read | Trace |
|---|---|---|
| **tension** | each good granted: someone the work does not condemn argues or acts for it in a scene of its own, or the work shows its loss as a loss; a premise, a system or an opponent's formal line grants nothing | [6 §1.4] |
| **violation** | one side not granted (above), or shown only as a vice; its good goes in `claimed_good` | [6 §1.4] |
| **mockery** | a cue like any other: the mocked side is not granted (no tension); a mocked act is MV only when the work weighs a harm it does, else no entry; for accounts it is sympathy, and `borne_out` still follows the story world | [6 §1.4] |
| **answer** of a tension | the work's ranking (sympathy, framing, regret), not the outcome | [6 §7] |
| **accounts** | what the story world shows to be true, even against the work's sympathy (H); for G, the world read with the sympathy | [6 §7] |
| **ways of knowing** | `borne_out` from the story world; the answer from the work's preference | [6 §7] |

## 2. Decision key

Candidates: acts with harm outcomes, `defies`, `argue`/`reveal`/`conceal`, ideas with `borne_out`,
relations at issue, the end of each central participant [6 §12]. For each candidate on the
thread of a field that drives the story (the fact coding's `fields`), in order:

| # | Question | Yes | No |
|---|---|---|---|
| K1 | Is a good (or an account) **visibly** harmed, argued for or defied in someone the story names and shows, on the thread (a field that drives the story at stake: §3, first rows)? [6 §11] | K2 | no entry |
| K2 | Is a claim argued, tested, or stated and not contested, about what a being **is** (person or thing; same or another) or **what made it** so (nature, nurture, luck, will)? Tested = the plot sets up a situation that puts the claim to the proof and shows the result, stated or not (twins raised apart, a "bad" line's child raised well, a clone raised elsewhere); a mere resemblance is not; a claim stated and contested by nothing in the work is taken at face value [6 §9.1] | AC entry (§6.4; appendix WK/AC); then K3 for any other conflict | K3 |
| K3 | Is a good harmed by a force **without a will** (disease, heredity, epidemic, predator, death, disaster) that nobody the story knows made or released? A person who harms without will (a seizure, a compulsion beyond their control) is such a force unless the work condemns them (§6.2) [6 §3.2] | K3a | K4 |
| K3a | Does the work present the harm as part of the received order, to be accepted (a natural death)? [6 §3.2] [6 §11] | MT-A1: go to M3 | NV, if the struggle or suffering is shown in scenes of its own [6 §11] |
| K4 | Two-loss test, both ways: "if X wins, Y loses Z" [6 §9.2]. Do both sides claim to know, differing on **how**? | WK (§6.4) | K5 |
| K5 | Does the work **grant both** sides (§1): for each, someone it does not condemn argues or acts for it in a scene of its own, or the work shows its loss as a loss? A premise, a system, an opponent's formal line = no. The side is granted at the cost the conflict sets against it: someone the work does not condemn must accept that cost, not only want the same good (a sympathetic father who seeks his race's survival peacefully does not grant a villain's plan to save it by killing humanity). Granted is not endorsed: a sincere defence in a scene by someone the work does not condemn grants the side, and `answer` records any rejection; a deceived supporter grants nothing [R 2026-12-22] [6 §1.4] | tension: MT sub-key | K6, the ungranted side's good as `claimed_good` |
| K6 | Does a named, shown agent violate the good (acts, or plans and starts to act), and does the work condemn it or dwell on the harm as a wrong? A made threat counts: its makers violate, even when a means of mass harm is only built or developed and never released [6 §11] [6 §3.2] | MV-<good harmed> (appendix violations) | no entry |
| K7 | Does a bearer act or argue, in a scene, for a **further** good? Does a violation harm another kind of good, even one only mentioned? Do the same violators' acts serve aims the work stages apart? [6 §9.4] | possibly a second entry; violations: one entry per kind of harm (a harm only mentioned is `secondary`), and within one good one entry per aim | same entry: a new bearer, victim (of the same aim) or beat of the same fight; a harm that only serves as a step toward another wrong by the same violator belongs to that wrong (a captivity kept only to experiment, a lie that only lures the victims to the lab), unless the work weighs the step's harm on its own: a killing, another grave harm (maiming, a life put in danger, a child taken from its family) the work shows, or a step with its own outcome (an escape, a rescue) stays a separate entry; scenes of its own alone are not enough. Then, in order (curator, 2026-12-22): deaths that result from a misuse get their own entry, while a killing that is itself the misuse stays one entry; different violators with different aims get separate entries; a harm only mentioned counts only beside a wrong already coded in the work |
| K8 | Same code again for a distinct conflict with its own bearers and outcome? [6 §11] | second entry, own `conflict` label | one entry |

**MT sub-key**: place the pair named at K4 (first yes wins for that pair; another pair the work
weighs is K7); then check §6.3 and the appendix MT [6 §4] [6 §10]:

| # | Question | Code |
|---|---|---|
| M1 | A wrong already done, and a choice between answering it and mercy? (revenge alone: no) | MT-E3 |
| M2 | Is a being the **means**: would the goal fail without it? (if whether it is a person is itself argued, AC-G1 too) | MT-C1 (user's purpose granted, K5) / MV-dignity |
| M3 | Someone **makes or changes** something (a being, a body, a birth, kinds, a society, death) against the received order? | MT-A1 (threshold §3) |
| M4 | Is the finding out, looking, opening, proving or telling itself recoiled from and defended against a veil? | MT-A2 |
| M5 | Take the agent's own gain or loss out of the picture: does the conflict disappear? | yes: M6 (kind D); no: M7 (kind B) |
| M6 | What does the claim on me rest on? the received order (custom, faith, taboo, gods), whoever voices it → MT-D4; another guarding my own welfare against my freedom → MT-D2; my family's own good → MT-D3; anyone else's (people, community, state, law) → MT-D1 | D1–D4 |
| M7 | What decides the sides? the circles (my own against outsiders) → MT-B1; a count (any fewer against more, two against one included) → MT-B3; neither (same distance) → MT-B2 | B1–B3 |

## 3. Thresholds

| Code | Present only when | Trace |
|---|---|---|
| the thread | a field that drives the story is part of what is at stake. The next row says when for genetics, the one after it for the other fields. A field only in the background opens no entry | [shared §3] |
| thread, `genetic` | genetics is part of what is at stake: the harm is a genetic change or bears on heredity or genetic kinship; or a pole's good depends on genetics (a cure from a DNA-matched donor, kinship revealed by DNA); or the claim is about heredity; or the harm is done to or by a being that exists through a genetic act (made, cloned, engineered, changed), even if the making came before the story and the harm is by ordinary means (capture, slaughter, a rampage): it exists because of the act, like Frankenstein's creature. The harm must come from the making (its made nature, powers or purpose, or how its status leads others to treat it), not from ordinary life it lives; no sharp line, judge: Stitch's engineered destruction is on; a clone's ordinary jealousy (Ruth, *Never Let Me Go*) is off. A being conceived by ordinary descent is not made by a genetic act, unless it was conceived for a genetic purpose (`by_heredity`: a child conceived as a donor for a sibling, a eugenic breeding). Not: a harm that only sets off a genetic act (a disease leading to DNA tests) or that a genetic tool only solves (DNA in forensics); genetics as only someone's job. (When the fact coding marks the field `identification: yes`, identifying a person by DNA is itself at stake: what the test, its telling, its misuse or its refusal does to someone is on.) The facts' wider thread is context. On it too: what happens because of a genetic act, done to make it, protect it, use it or stop it, or done by its products, even by ordinary means (a city bombed to contain a made virus; a witness killed and the killing covered up to protect a genetic secret; killings by people a made plague changed; a state seizing embryos after a made virus left people infertile). A natural inborn kind (people born with powers) counts only where the story ties the harm to the kind's genetics at that point (a gene test or DNA record, breeding, a cure, an experiment or a programme to change the kind, an argument about heredity the story takes up); a label the work gave the kind elsewhere is not enough (a mob lynching a man born with a power is off unless it is); a made or altered cause in the background is on (an engineered virus behind a zombie world). A germ that is made or developed, or a natural germ that is developed, held or deployed as a weapon, counts as a genetic act, and the harm of its spread and use is on, even when no gene is mentioned; a natural outbreak is not (facts sheet §5.4) [R 2026-12-22]. Not: genetics as only the setting or a prize (gangs killing each other with ordinary violence over a sample), or a dispute where genetics is only the topic (a free-speech fight in a debate about GM food). | [6 §11] |
| thread, other fields | the harm or the good at stake comes from an act of the field (a treatment, a test, a confinement, a conception), from its error, neglect, refusal or failure, or from what is done to make it, hide it, use it or stop it; or it is the illness, the injury or the childlessness that the field's act is about, in someone whose case drives the story; or the claim is about what the field may or can do, or about what such an act made of someone. In `nature_study` it is also the harm or the good that comes from finding, studying, keeping, opening or protecting an animal, a plant or a place, and the danger of the animal that is studied or explained (a wild animal nobody made or released is a force without a will: `NV`). A person who has been treated is on the thread only in what comes from the treatment. In `nature_practice` it is the harm or the good that comes from controlling, growing, moving, releasing, managing or protecting animals, plants or a place, and the pest, the plague or the drought that the work is about (`NV` when nobody made or released it) [curator 2026-12-29]. Not: a hospital, a clinic or an asylum as only the setting; a doctor, therapist or vet as only someone's job, their loves and crimes outside the work (in `nature_study`, and so in `nature_practice`, the private story of someone who studies or does the work is on the thread only when it is carried out through the study or the study decides how it ends: a husband who uses his wife's collecting trip to be rid of her is on; a naturalist whose wife deceives him at home is off [curator 2026-12-27]); a passing patient | [shared §3] |
| all | one pole, or the violation, is carried on the thread, visibly harmed, argued or defied in a named, shown character; a single warning, a line about a fate, a threat never carried out, an objection only implied by a reply carry nothing (except: another kind of harm done by a violation already present, K7; the making named as playing God, §6.2) | [6 §11] |
| MV | a named, shown violator acts or plans and starts; the work condemns it or dwells on the harm as a wrong; a misdeed in one line or a harm no one weighs is not one; the victim need not resist | [6 §11] |
| NV | harm shown in a named someone, and the struggle or suffering in scenes of their own; a disease only as background is not one | [6 §11] |
| MT-A1 | someone names the making or changing as wrong in itself; or a catastrophe follows from the making itself; or a natural harm the work presents as to be accepted is set against a struggle to master it (K3a); a hybrid or crossing of kinds only when someone argues the boundary | [6 §11] [6 §3.2] |
| cleanliness on a pole | gore as spectacle is not enough: someone recoils or protects, and someone argues or acts for facing the flesh | [6 §11] |
| MT-D1, my good against others' | only when the work grants both | [6 §11] |
| AC-G1 | the work asks whether the being is (still) a person; a person shown gone without the question is a welfare harm | [6 §6] |
| AC-H1 | an entry when the story deals with what made someone who they are (someone the work treats as a person, made or born, monsters included) and takes a stance on it: argued, tested, or asserted and contested by nothing in the work (heredity simply asserted → `borne_out: nature`). Whether the trait was made or inherited does not matter (*Lilo & Stitch*: Stitch was made, and Lilo's love overcomes what he was made for; *Dune*: Paul, bred for a destiny, and whether he can escape it). A eugenic programme the story deals with (breeding better people from chosen parents, heredity control to improve the race) is an entry on nature even when it is about future people, not one person. The origin of a power that the story only uses as its premise, stated and never at issue, opens no entry, made or inherited; nor does a passing line about genes that no scene takes up (an opening voice-over); a creature the work does not treat as a person (*Piranha*'s fish) opens none (curator, 2026-12-22); a passing qualification ("not the only factor") does not overturn it, only the story showing another force at work does | [6 §6] |
| AC-H1 luck | only when the work asks what made the person and answers "chance"; a plot accident is not an account | [6 §6] |

## 4. Goods (`value` of a pole, the good of an MV or NV, `claimed_good`) [6 §2.1] [6 §2.3]

Goods in themselves, not means: power over nature is a means; record the good it serves. Only
these eleven ids: a due is `esteem`, a bond or a people's unity `belonging`, a promised privacy `freedom`.

| Good (id) | What it is | Vices, for `vice` |
|---|---|---|
| `welfare` | life as a person (alive and oneself), health, relief, wealth, interests, peace of mind, happiness, fulfilment; death and loss of oneself are its gravest harms | greed, cruelty, recklessness, neglect, ruthlessness |
| `freedom` | making one's own choices and acting on them (how to live, whom to love, children, belief, privacy); harmed only when someone blocks or overrides | tyranny, coercion, complicity in oppression |
| `dignity` | treated as someone, not something: body or life not made another's tool without a choice one could refuse; consent by one who could refuse removes the harm, consent made by upbringing or force does not; held by any being the work treats as someone | exploitation, objectification, cruelty |
| `possession` | what one made, bred, bought or keeps, and its use | theft, sabotage |
| `belonging` | love, attachment, membership (kin, partner, friends, group, maker and creature) and what the relation asks | betrayal, abandonment |
| `security` | confidence that no harm will come: protection, peace, safety (law and order are means to it) | lawlessness, sedition, terror |
| `received_order` | what is received, not made, kept whole: natural (nature's or God's order, finitude, boundaries of kinds, the unchosen child, the body as given, the dead owed rest, the sacred) or traditional (customs, norms, taboos, rites) | hubris, desecration |
| `cleanliness` | the flesh (blood, gore, the body's inside, filth, rot, the corpse) kept out of sight and touch | defilement, squalor, gratuitous display of gore |
| `knowledge` | understanding, finding out, knowing one's origin and risks | lying, deceit, cover-up, fraud, obscurantism |
| `esteem` | one's place in the community: respected, credited, ranked high; lost as shame (being put outside harms belonging too) | plagiarism, stolen credit, discrimination, humiliation |
| `integrity` | self-respect: living by one's own standards; lost as guilt | self-betrayal, hypocrisy, corruption |

Virtues and vices say how an agent acts on a good, never a pole. Happiness against fulfilment in
one life is one good, not a tension, unless the work sets the striving as integrity or esteem. A
free choice that harms only oneself is freedom or welfare, not dignity. Vices that look alike:
`cruelty` is harm sought for its own sake; `ruthlessness` is harm done as a means to one's own end,
without regard for the victim (killing a witness or an obstacle); `tyranny` is a standing rule over
someone's life, `coercion` a force or threat that brings about one act. When none fits, `vice` is
`not_stated`, with a doubt.

## 5. The entries [6 §3] [6 §4] [6 §5] [6 §6]

Pole 1 always limits or is owed. Changing the good or whose it is gives another tension; facets
(relation, beneficiary, scale; not recorded) never do. No code has subkinds.

| Code | Pole 1 · Pole 2 |
|---|---|
| MV-<good> | no poles: violator, victims, the good harmed (one code per good) |
| NV | no poles: victims, the good harmed (welfare, or belonging; never freedom) |
| MT-A1 received order against the creation | received_order · what the making serves (welfare, security, esteem, possession) |
| MT-A2 veiled against known | every good the work gives for the veil (received_order, welfare, freedom (a promised privacy), belonging (a people's unity), cleanliness) · knowledge |
| MT-B1 my own against others | outsiders' welfare, freedom or belonging · my family's or people's good |
| MT-B2 one against another | the claim the story raises first · the other (same distance from the agent) |
| MT-B3 one against many | the fewer's welfare, freedom or dignity · the more's welfare (a count) |
| MT-C1 dignity against use | the being's dignity · the user's possession, welfare, knowledge or esteem |
| MT-D1 others against me | others' security, welfare, esteem (their due) or belonging · my freedom, welfare, esteem, integrity, cleanliness or belonging (a bond) |
| MT-D2 protection against freedom | my welfare, guarded by another · my freedom |
| MT-D3 my family against me | my family's belonging or welfare · my freedom, welfare, esteem, integrity or cleanliness |
| MT-D4 received order against freedom | received_order (+ belonging when a family or community voices it) · freedom to live or love otherwise |
| MT-E3 punishment against mercy | `punish` · `help` (duties, not goods) |
| WK ways of knowing | the establishment's received way · the challenger's: `evidence`, `rigour`, `orthodoxy`, `faith`, `intuition`, `heterodoxy` |
| AC-G1 person or thing | `thing` (product, body, shell; when lost: the body that lives on) · `person` |
| AC-G2 the same or another | `body` (identity follows the body's making; when changed: the body that lives on) · `mind` (continuing mind and history) |
| AC-H1 what makes us | the forces set against each other, in the order `nature`, `nurture`, `luck`, `will`; several forces on one side joined by `+` in that order (`nature+nurture` against `will`); a claim nothing contests → pole 1 its force, pole 2 `not_applicable` (no bearers) |

## 6. Tests: telling entries apart

### 6.1 Goods (all rows [6 §10 Goods] unless marked)

| Boundary | Test → result |
|---|---|
| welfare / security | harm suffered or spared now (a cure) → welfare; confidence harm will not come (a wall, surveillance, a ban on a dangerous experiment) → security |
| received order / security | respected because received (a village's reverence for how children come) → received_order; for fear of harm (a law against clones because they are dangerous) → security |
| freedom / welfare | blocked or overridden by someone → freedom; capacity lost to illness, injury, age → welfare |
| fulfilment / esteem / integrity | aims reached or wasted, seen or not → welfare; recognition by others, lost as shame → esteem; own standards, lost as guilt → integrity |
| freedom / dignity | stopped from choosing (marriage barred, quarantine, forced sterilisation) → freedom; used for another's purpose (experiment without consent, harvesting) → dignity |
| dignity / esteem / integrity | harmed by use as a thing even if accepted without power to refuse → dignity; disgrace, low rank, shame (the "in-valid") → esteem; betraying one's standards, guilt, even unseen → integrity |
| cleanliness / received order | disgust at the flesh itself → cleanliness; a category crossed (hybrid, monster, forbidden union) or the dead disturbed → received_order; another group → MT-B1, or MV-esteem/MV-freedom when condemned |
| someone treated or confined against their wishes, for their own good | a tension, MT-D2 (their welfare guarded by another · their freedom), when the work grants both sides; not a violation for that alone. Research done on someone against their wishes is not this: MV-dignity, when the work condemns it (curator, 2026-12-26) |
| two goods in one act | tensions: the one the work dwells on, the other only if weighed in a scene of its own; violations: one entry per kind of harm, even one only mentioned (`secondary`), as K7 (a cover-up that kills a witness → MV-knowledge and MV-welfare, the killing having its own aim); a harm that is only a step toward the other wrong stays inside it, except a killing, another grave harm or a step with scenes of its own, as K7 [6 §10 Violations] |
| obedience / rebellion | fix by the good the authority serves (state: security; doctor, parent: welfare of those in care; church: received order; maker, owner: possession; science establishment: knowledge) against the good the rebel defends |

### 6.2 Violations (all rows [6 §10] unless marked)

| Boundary | Test → result |
|---|---|
| tension / violation | claimed good granted (K5: a scene of its own, or its loss shown as a loss) → tension; else → MV with `claimed_good` (a scientist plays God to cure: aim respected → MT-A1; only hubris → MV-received_order, `claimed_good: welfare`). Pairs: appendix violations [6 §1.2] |
| using / harming | used as instrument (harvested, tested, bred, sold, owned) → MV-dignity; killed as obstacle, exposed to risk, left to die → MV-welfare |
| MT-C1 / MV-dignity | user's purpose granted by K5's test → MT-C1; not granted (only a premise, the system, the user's formal line) → MV-dignity, the user's good as `claimed_good` [6 §10] |
| NV / MV / MT | epidemic with no maker (*Contagion*) → NV; a made or released threat (a laboratory virus) → MV-welfare by its makers (+ MV-received_order when anyone in the work, the maker included ("I am God"), says the making is playing God or names it wrong in itself, even in one line, or the framing says so (a line that calls the making itself wrong: unnatural, a desecration, the maker as God; not danger or illegality only (a broken ban → MV-security), praise, a claim of ownership or a charge of hypocrisy; the framing is the work's own voice: narration, a title card, the closing moral [R 2026-12-22]); a disaster that follows from the making is, on its own, the welfare harm); a quarantine that confines is done by someone (MT-D1); a person harming without will (a fit, a compulsion) → NV if the work does not condemn them, MV if it holds them responsible despite the inheritance, AC-H1 possibly beside it [6 §3.2] |
| earned / given | effort against birth is no tension: condemned sharing by birth → MV-esteem (standing) or MV-freedom (genetic caste: *GATTACA*'s in-valids barred from space); birth's claim granted → MT-A1 or AC-H1 |
| E3 and impunity | revenge with no mercy at stake → not MT-E3; turning in a relative who broke the law → MT-D1; impunity → the original MV with `outcome` `prevails` or `unpunished` (§7 order) [6 §4 MT-E3] |

### 6.3 Moral tensions (all rows [6 §10 Moral tensions] unless marked)

| Boundary | Test → result |
|---|---|
| A1 / B3 | "not yet, not like this" (waiting for proof) → MT-B3 |
| A1 / A2 | knowing only as first step of a stressed making → MT-A1; looking, opening, proving itself recoiled from → MT-A2 |
| A2 veil: cleanliness / received order | recoil from the flesh → cleanliness; from profanation of the sacred or the dead's rest → received_order; both stressed (*Frankenstein*'s charnel work) → both goods |
| A2 / D1, D3, MV-knowledge | a secret kept to spare the one kept from it (*Switched at Birth*) → MT-A2; kept for the keeper's own interest → MT-D1 or MT-D3, or MV-knowledge when condemned |
| A1 / D4 | making or changing against the order → A1; living or loving against it → D4 |
| B / D | own gain or loss removed and the conflict vanishes → kind D (M6); saving self and family at strangers' cost → what the work dwells on |
| D1 / D3 / D4 | claim rests on received order → D4 (even if family voices it); on claimants' own good → D3 family, D1 anyone else; both grounds → the one dwelt on, or two entries; do not ask blood or custom unless plain [6 §4 MT-D4] |
| D4 / D1 | a village's reverence for how children come, against a cloned child's life → D4; a rule enforced for safety, out of fear of harm → D1 |
| D1 neighbours | protection against freedom → D2; received order against a making or knowledge → A1, A2; taboo against a life or love → D4 |
| B3 waiting | parents' untested cure against risk to others (*Lorenzo's Oil*) → MT-B3; only the patient at risk → prudential, no tension, unless the cautious side argues for others; the cautious side an institution → next row |
| institution or state (a rule, a procedure, a weapon) | first K5. Its side granted in a scene of its own → by who is at risk: many others → B3; my own people against outsiders → B1; a bare rule against me → D1; a rule protecting the very person it restricts → D2. Not granted → violation (a rule upheld only by a formal line against a dying child → MV-welfare, `vice: neglect`) [6 §10] |
| favoured / counted / used | goal reached without the being (in the way, left behind) → favour: D1/D3 (own good a side), B1/B2 (not), B3 (a count); goal needs the being → MT-C1; one used for many (clones raised for organs) → C1 if the work dwells on their treatment as things, B3 if on the count, both if both |
| C1 / B1, D1 | using someone for a goal → C1; whom to favour → B1, D1 [6 §4 MT-C1] |

### 6.4 Ways of knowing and accounts (all rows [6 §10 WK, Accounts] unless marked)

| Boundary | Test → result |
|---|---|
| WK / A2 | one side refuses to know ("do not test it") → MT-A2; both claim to know, differ on how → WK |
| WK / D1 / MV-knowledge | orthodoxy silencing a dissenter → MT-D1 (freedom of thought), or MV-knowledge if condemned (*Life in Bloom*: Mendelists obstruct Michurin, film's view); WK only when the work weighs the ways themselves |
| race for credit | both granted (*Life Story*) → MT-D1; credit stolen, from the work's view (Franklin's data) → MV-esteem [6 §5] |
| AC-G1 / welfare harm | person shown gone without asking whether they are → welfare (MV or NV) |
| AC-G1 / MT-C1 | G1 first; once the world answers "a person", using it → MT-C1 or MV-dignity |
| AC-G1 / AC-G2 | "is anyone still there?" → G1 (lost); "is she still Alice?" (*Still Alice*) → G2; both argued → two entries |
| H1 luck / nature / nurture | genes, upbringing, what chance writes into the body → nature or nurture even if called luck; destiny by gods or blood → nature |
| will / freedom | barred from choosing → freedom (MT-D4, MV-freedom); author of oneself → will (AC-H1); both may coexist (*GATTACA*: caste MV-freedom, Vincent's rise AC-H1 will) [6 §6] |

## 7. Fields (closed values; sentinel in brackets)

◦ = thin-dossier field: write the sentinel unless the dossier or facts show the value [F creators r3].

| Field | Values and rule | Trace |
|---|---|---|
| `code` | as §5; MV goods with `_`: `MV-received_order` | [6 §3.1] |
| `conflict` | short label, always; tells repeats of one code apart | [6 §11] [S §5] |
| `centrality` | the entry's place in the plot, not how clearly the dossier states it nor how sure you are of the entry. First name, from the dossier, the main plot of the thread (the fact coding's `central_conflict` helps), its climax and its resolution; in units, the unit's own. `central` if the entry launches that plot and comes back in a later scene, or the climax is set in it, or the resolution settles it (several may be central). Else `secondary`: a premise or backdrop, a one-scene debate the resolution leaves unsettled, a cost the resolution names, a closing vow, a conflict arising only in the last scene, a minor misdeed. In a unit made of separate episodes with no single climax, `central` if the entry launches the unit's arc, recurs across its episodes or settles it | [6 §11] [F units] |
| pole `value` | a good id (§4), a duty (`punish`, `help`), a way (WK) or an account pole (§5); several goods on one pole joined by `+` | [6 §12] [6 §4] |
| pole `bearers`, `acts` | participant ids who argue or act for the pole in a scene the dossier describes (one who only suffers the loss is not a bearer; one participant may bear both poles); the action `order`s cited for the pole [`[]`] | [J §9.1] [6 §11] |
| pole `at_stake` | a few words on what is risked or kept ("her freedom (quarantined)" · "the town's lives"); AC: what is claimed | [6 §12] |
| `mode` | MT, WK, read from the bearers, first that fits: the one who decides the conflict holds both poles and is torn before acting → `dilemma` (a minor bearer's wavering, or regret named after acting, is not); each pole has its own bearers → `opposition`; only one pole has bearers, the other only harmed but granted → `implicit` (MT-A1 with only the catastrophe speaking for the order: `implicit`). A pole with no bearer that the work grants nothing is a violation (K5). MV, NV, AC: `not_applicable` | [6 §11] |
| `answer` | MT, WK: `pole_1` / `pole_2` (the side the work endorses, not who wins: §1) · `compromise` (keeps both goods) · `open` · `tragic` (both affirmed, bearers of both ruined) · `no_ending`; MV, NV, AC: `not_applicable` | [6 §12] |
| `borne_out` | WK: `pole_1` · `pole_2` · `both` · `neither` · `open`; AC-G1, AC-G2: `pole_1` · `pole_2` · `open`; AC-H1: `nature` · `nurture` · `luck` · `will` · `together` (none decides alone) · `not_nature` (heredity is defeated, and the work does not say by which force: nurture and will often cannot be told apart) · `open`; else `not_applicable` | [6 §12] |
| `other.remainder` | answer `pole_1`/`pole_2`: `yes` when the work makes the winning side bear the loss of the other good, shown as a loss; else `no`; other answers [`not_applicable`] | [6 §12] |
| `violator`, `victims` | MV: violator ids, victim ids; NV: `violator: []`, victims; else `[]`. Violators: whoever the work holds responsible for the harm, including those who order, fund or direct it, even off screen (the company that commissions the work, the lab behind its conditioned soldier); not those it presents as not responsible: one whose will was taken away (a bred soldier conditioned to kill), one acting under real coercion while objecting; one who willingly follows orders counts. Judge from the framing. Victims: everyone the work shows harmed by the wrong: those its acts harm, a wrongdoer killed or hurt by their own creation, relatives who grieve, people put in fear or under threat; not those who only oppose the wrong; a member of a listed group only when harmed in particular; a population that is not a participant → `[]` with a doubt. Violators also include a superior who knowingly lets the wrong run; not backers only suspected or preachers who ask for no act [R 2026-12-22] | [6 §12] |
| `acts` | MV: the acts the violators do or leave undone (making a threat, releasing it, covering it up); what a made virus, or another made thing with no will of its own, then does is evidence of the harm, not an act of the wrong; NV: the acts by which the force harms (an onset, a `transmit`), `[]` when the facts give it none, then the counter-acts (diagnosis, treatment, also one that fails) in `evidence` with one dossier line for the harm; else `[]` | [6 §12] [J §9.1] |
| `other.framing_disputed` | `yes` when the work itself stages a dispute over whether the thing is a wrong or a good worth weighing (a character defends the scientist against a mob the work half believes); AC: `no` [`no`] | [6 §11] |
| `other.pole_cites` | per pole: `relations` (`"A relation B"`) and `abstract` (idea, practice, knowledge ids) the pole stands for [`[]`]; a pole cites only what it holds or wants, never what it opposes, forbids or hides (that goes in the `conflict` label and `evidence`) [R 2026-12-22]; the same rule for a pole's `acts`; MV, NV: `other.cites` | [J §9.1] [S §5] |
| `other.situation` | AC-G1: `made` (is a made being a person?) · `lost` (is someone still there?); AC-G2: `copy` (is a copy the same?) · `changed` (is a changed one the same?); else not recorded (appendix WK/AC) | [J §15] |

**`whose`**: required on every MT pole [`not_stated` ◦ when the work does not say]; not recorded
on MV and NV; duties, ways and accounts [`not_applicable`] [6 §12] [6 §4]. Say who holds the good, seen from the agent
who chooses or acts: `own` the agent itself · `kin` relatives by blood or rearing, or a family as
a whole · `partner` a spouse or lover alone · `group` a group or kind as such (pupils, clones, mutants, a people) ·
`community` the community the agent lives among (a town) · `strangers` people outside the agent's
circles · `one_person`, `many_people` unrelated, counted · `future_people` · `made_being`.
Special lists: MT-A2 knowledge pole `one_person` · `oneself` · `a_people` · `humankind` · `science`;
MT-C1 pole 2 `user` · `users_own_people` · `others` · `the_many` · `science`; a received-order pole
`nature` · `god` · `tradition` [6 §4] [6 §2.1].

| Family | Own fields in `other` (sentinel) | Trace |
|---|---|---|
| MV | `claimed_good` (good id: what the violator says or shows they serve, read generously but not invented; revenge → `esteem`, a due collected; money or power for its own sake → `none`, money becoming `welfare` only when shown serving a need, power becoming `security` only when sought against a real threat; `not_stated` only when the work never shows the motive; the good the violator names for this act, else the facts' motive, else a dossier line; a cover-up takes the claimed good of the wrong it protects; escaping punishment → `welfare`; pleasure in harm → `none`; several violators: the leader's good, the others in `doubts` [R 2026-12-22]); `vice` ◦ (§4 [`not_stated`]); `by_omission` `yes` for a failure to act [`no`]; `outcome`, one for all violators when their fates agree: decide in order (curator, 2026-12-22): regret about this wrong → `redeemed`; stopped, punished, exposed at a cost the work shows, or killed by their own creation → `defeated`; the intended harm done and nobody pays → `prevails`; the harm standing but unintended or only partly done → `unpunished`. `defeated` (stopped or punished, even when a violator's fate is not told: the weapon recovered, the plan foiled, the makers exposed or killed by their own creation; a confession without regret) · `prevails` (the intended harm is done and nobody pays, even when the violator later dies by their own design) · `unpunished` (the harm stands and nobody pays, but it was unintended or only partly done) · `redeemed` (regret shown, in words or acts) · `no_ending` (the violation left pending, even after a ruling against the violator that an appeal leaves open) · `mixed` (fates the story shows that differ in kind; an untold fate does not make it mixed), then `outcomes` maps each violator to its own outcome [`{}`]; `torn` `yes` when the violator's hesitation is shown [`no`]. Judge the outcome from the whole work, not only the entry's unit: a fall in a later unit that answers this wrong (the lab burned, ending its programme) counts; a fall for something unconnected does not. A later wrong by the same violator is its own entry and does not change this one's outcome; `redeemed` only for regret about this wrong | [6 §12] |
| NV | `source` `natural` · `made` (the work says people made the threat but shows no maker: a lab-made virus whose lab is never seen, an accident no one is blamed for; a shown maker makes it an MV) · `unknown` (no agent the story knows) (curator, 2026-12-22); `outcome` `overcome` · `survived_at_cost` · `lost` (the loss happens or is stated as certain) · `no_ending` (incl. a loss only foretold) | [6 §12] |
| MT-B1 | `others` `community` · `strangers`; `manner` (outsiders a group) `brother` · `included` · `tolerated` · `attacked` [`not_applicable`] | [6 §12] |
| MT-C1 | `user_relation` ◦ `maker_owner` · `scientist` · `anyone_else` [`not_stated`] | [6 §12] [6 §4 MT-C1] |
| MT-E3 | `position` `wronged` · `on_behalf` · `wrongdoer` | [6 §12] |

## 8. Evidence and doubts

| Rule | Trace |
|---|---|
| **Citation minimum** (curator, 2026-12-22): `acts` are the harming acts, including those a violator ordered (an act on a pole has a bearer of that pole as agent); `evidence.actions` adds the actions that show the harm and settle the outcome; the citations (`pole_cites`, `cites`) are the relation the wrong or pole rests on and the ideas the cited acts are about | [R 2026-12-22] |
| Every entry cites action `order`s (and relations, ids) in `evidence.actions`; at most one short dossier quote, only where the facts do not show it (a recoil: revulsion has no fact slot) | [F creators r4] [6 §12] |
| Quote what happens or is said, never a critic's judgement, a reading or the reception; for real-event works only sentences about the work | [F evidence] |
| `doubts`: one line each: a hesitation between codes, a thin dossier, a fact that seems miscoded | [S §5] |
| No listed value fits: code the closest one and name the gap in `doubts` | [F principle 4] |
