# Conflicts sheet (B)

You read one work's dossier and its fact coding and write `<imdb_id>.conflicts.json` (shape in
`conflicts_format.md`). Traces: `[6 §n]` = tensions document; `[F …]` = foundations; `[S §n]` = pipeline
spec; `[J §9.1]` = judgements. Appendices: `conflicts_appendix_violations.md` (MV, NV),
`conflicts_appendix_mt.md` (MT), `conflicts_appendix_wk_ac.md` (WK, AC): open one when the key sends you.

## 0. Ground rules

| Rule | Trace |
|---|---|
| The work's view decides, never yours or today's: which goods it grants, which vices it condemns, whether an authority is legitimate | [6 §8.5] [F creators r5] |
| Presence and answer are coded apart: first decide an entry exists, then its answer | [6 §8.3] |
| Code only from the dossier and the facts; readings and labels in the dossier (a critic's or writer's interpretation, a maker's statement, the reception) carry nothing; plot facts and dialogue count from any dossier section | [6 §11] [F evidence] |
| `coding_basis: anthology` → `entries: []` and one doubt | [F units] |
| A series coded in units: run the key per unit, cite only that unit's actions (shared backstory via `caused_by`), put the label in `unit`; otherwise `unit: not_applicable` | [F units] |
| Not fields, never coded: tragedy or melodrama, ideology, growth of the hero | [6 §1.3] [6 §6 AC-H1] [6 §7] |

## 1. The creators' view

What counts is how the work's makers present what happens, as good or bad, for the audience of
their time: an inference from the work, never a report of anyone's opinion [F creators].

| Cue | Where in the facts [F creators] |
|---|---|
| what characters say | `argue`, `reveal`, `conceal` and their topics; counts only as far as the story backs the speaker (events prove them right, the protagonist, rewarded or punished) |
| framing | whose story (protagonist, `narrative_role` of agent and patient), genre and register, narration (`agent: the_work`), the resolution chosen (`practice_at_end`, who is rewarded) |
| intention | `motive` (self-serving: wealth, power, ambition, pleasure, reputation, liberty, jealousy, cruelty; other-serving: compassion, love, obligation, conscience, redress; orders neutral), `purpose`, `foreseen` harms |
| consequences | outcomes, consent, and who suffers them: weigh each harm by the patient's `narrative_role`, vulnerability and whether it follows from the patient's own acts |
| what befalls each | the outcome of the action that ends its story, set against its own earlier acts |

Five rules [F creators]: (1) an inference, not a formula: weigh the cues, exceptions exist (*The
Black Stork* endorses an unconsented killing); (2) the work's judgement, not the characters': a
violator's own claim is `claimed_good`, not a granted good; (3) only when clearly inferable: an
entry present but left unsettled by the work takes `open` (`borne_out: open`), and when presence
itself is not clearly inferable there is no entry; (4) every entry cites what it rests on (§9);
(5) never correct the work by today's view: a 1930s eugenic film's eugenics is a good it grants.

| In the conflicts the view decides | Trace |
|---|---|
| **tension**: the work shows both views and lets us feel both: someone it does not condemn argues or acts for each good, or it shows the loss of each as a loss | [6 §1.4] [F creators] |
| **violation**: it shows one side only as a vice; the violator's claim goes in `claimed_good` | [6 §1.4] |
| **goods**: read the work's ranking (sympathy, framing, what it lets characters regret), not the outcome: the losing good may be the honoured one | [6 §7] |
| **accounts**: read what the story world shows to be true, even against the work's sympathy (H); for G, read both the world and the sympathy | [6 §7] |
| **ways of knowing**: `borne_out` from the story world, the answer from the work's preference | [6 §7] |

## 2. Decision key

Scan the facts for candidates: acts with harm outcomes, `defies`, `argue`/`reveal`/`conceal`, ideas
with `borne_out`, relations at issue, the end of each central participant [6 §12]. Each appendix lists
which facts show each code. For each candidate conflict on the genetic thread, ask in order:

| # | Question | Yes | No |
|---|---|---|---|
| K1 | Is a good (or an account) **visibly** harmed, argued for or defied in someone the story names and shows, on the genetic thread? [6 §11] | K2 | no entry |
| K2 | Is a claim argued or tested about what a being **is** (person or thing; same or another) or **what made it** so (nature, nurture, luck, will)? [6 §9.1] | AC entry (§6 tests; appendix WK/AC), then K3 for any other conflict | K3 |
| K3 | Is a good harmed by a force **without a will** (disease, heredity, epidemic, predator, death, disaster) that nobody the story knows made or released? [6 §3.2] | K3a | K4 |
| K3a | Does the work present the harm as part of the received order, to be accepted (a natural death or other natural harm)? [6 §3.2] [6 §11] | MT-A1: go to M3 | NV, if the struggle or suffering is shown in scenes of its own [6 §11] |
| K4 | Two-loss test: "if X wins, Y loses Z", both ways [6 §9.2]. Do both sides claim to know, differing on **how**? | WK (tests §6) | K5 |
| K5 | Does the work **grant both** sides (§1)? A dispute the work lets stand = yes [6 §11] | tension: MT sub-key | violation: K6 |
| K6 | Does a named, shown agent violate the good (acts, or plans and starts to act), and does the work condemn it or dwell on the harm as a wrong? A made threat counts: its makers violate [6 §11] [6 §3.2] | MV-<good harmed> (appendix violations) | no entry |
| K7 | Does a bearer act or argue, in a scene, for a **further** good? [6 §9.4] | possibly a second entry | same entry: a new bearer, victim or beat of the same fight |
| K8 | Same code again for a distinct conflict with its own bearers and outcome? [6 §11] | second entry, own `conflict` label | one entry |

**MT sub-key**: place the pair named at K4 (first yes wins for that pair; another pair the work weighs is K7); then check §6 and the appendix MT [6 §4] [6 §10]:

| # | Question | Code |
|---|---|---|
| M1 | A wrong already done, and a choice between answering it and mercy? (revenge alone: no) | MT-E3 |
| M2 | Is a being the **means**: would the goal fail without it? (if whether it is a person is itself argued, AC-G1 too) | MT-C1 (user's purpose has weight) / MV-dignity |
| M3 | Someone **makes or changes** something (a being, a body, a birth, kinds, a society, death) against the received order? | MT-A1 (threshold §3) |
| M4 | Is the finding out, looking, opening, proving or telling itself recoiled from and defended against a veil? | MT-A2 |
| M5 | Take the agent's own gain or loss out of the picture: does the conflict disappear? | yes: M6 (kind D); no: M7 (kind B) |
| M6 | What does the claim on me rest on? the received order (custom, faith, taboo, gods), whoever voices it → MT-D4; another guarding my own welfare against my freedom → MT-D2; my family's own good → MT-D3; anyone else's (people, community, state, law) → MT-D1 | D1–D4 |
| M7 | What decides the sides? the circles (my own against outsiders) → MT-B1; a count (any fewer against more: one against many, two against one) → MT-B3; neither (same distance) → MT-B2 | B1–B3 |

## 3. Thresholds

| Code | Present only when | Trace |
|---|---|---|
| all | one pole, or the violation, is carried on the genetic thread, visibly harmed, argued or defied in a named, shown character; a single warning, a line about a fate, a threat never carried out, an objection only implied by a reply carry nothing | [6 §11] |
| MV | named, shown violator acts or plans and starts; work condemns or dwells on the harm as a wrong; a misdeed in one line or a harm no one weighs is not one; the victim need not resist | [6 §11] |
| NV | harm shown in a named someone, and the struggle or suffering in scenes of their own; a disease only as background is not one | [6 §11] |
| MT-A1 | someone names the making or changing as wrong in itself, or a catastrophe follows from the making itself, or a death or other natural harm the work presents as part of the received order, to be accepted, is set against a struggle to master it (K3a); a hybrid or crossing of kinds only when someone argues the boundary | [6 §11] [6 §3.2] |
| cleanliness on a pole | gore as spectacle is not enough: someone recoils or protects, and someone argues or acts for facing the flesh | [6 §11] |
| MT-D1, my good against others' | only when the work grants both | [6 §11] |
| AC-G1 | the work asks whether the being is (still) a person; a person shown gone without the question is a welfare harm | [6 §6] |
| AC-H1 luck | only when the work asks what made the person and answers "chance"; a plot accident is not an account | [6 §6] |

## 4. Goods (`value` of a pole, the good of an MV or NV, `claimed_good`)

Goods in themselves, not means: power over nature is a means; record the good it serves [6 §2.1].

| Good (id) | What it is [6 §2.1] | Vices, for `vice` [6 §2.3] |
|---|---|---|
| `welfare` | life as a person (being alive and oneself), health, relief, wealth, interests, peace of mind, happiness, fulfilment; death and loss of oneself are its gravest harms | greed, cruelty, recklessness, neglect |
| `freedom` | making one's own choices and acting on them (how to live, whom to love, children, belief, privacy); harmed only when someone blocks or overrides | tyranny, coercion, complicity in oppression |
| `dignity` | being treated as someone, not something: body or life not made another's tool without a choice one could refuse; consent by one who could refuse removes the harm, consent made by upbringing or force does not; held by any being the work treats as someone | exploitation, objectification, cruelty |
| `possession` | what one made, bred, bought or keeps, and its use | theft, sabotage |
| `belonging` | love, attachment, membership (kin, partner, friends, group, maker and creature) and what the relation asks | betrayal, abandonment |
| `security` | confidence that no harm will come: protection, peace, safety (law and order are means to it) | lawlessness, sedition, terror |
| `received_order` | what is received, not made, kept whole: natural (nature's or God's order, finitude, boundaries of kinds, the unchosen child, the body as given, the dead owed rest, the sacred) or traditional (customs, norms, taboos, rites) | hubris, desecration |
| `cleanliness` | the flesh (blood, gore, the body's inside, filth, rot, the corpse) kept out of sight and touch | defilement, squalor, gratuitous display of gore |
| `knowledge` | understanding, finding out, knowing one's origin and risks | lying, deceit, cover-up, fraud, obscurantism |
| `esteem` | one's place in the community: respected, credited, ranked high; lost as shame (being put outside harms belonging too) | plagiarism, stolen credit, discrimination, humiliation |
| `integrity` | self-respect: living by one's own standards; lost as guilt | self-betrayal, hypocrisy, corruption |

Virtues and vices say how an agent acts on a good, never a pole [6 §2.3]. Happiness against
fulfilment in one life is one good, not a tension, unless the work sets the striving as integrity
or esteem [6 §2.1]. A free choice that harms only oneself is freedom or welfare, not dignity [6 §2.1].

## 5. The entries

| Code | Pole 1 (limits or is owed) · Pole 2 | Trace |
|---|---|---|
| MV-<good> | no poles: violator, victims, the good harmed (one code per good) | [6 §3.1] |
| NV | no poles: victims, the good harmed (welfare, or belonging; never freedom) | [6 §3.2] |
| MT-A1 received order against the creation | received_order · what the making serves (welfare, security, esteem, possession) | [6 §4] |
| MT-A2 veiled against known | every good the work gives for the veil (received_order, welfare, freedom (a promised privacy), belonging (a people's unity), cleanliness) · knowledge | [6 §4 MT-A2] |
| MT-B1 my own against others | outsiders' welfare, freedom or belonging · my family's or people's good | [6 §4 MT-B1] |
| MT-B2 one against another | the claim the story raises first · the other (same distance from the agent) | [6 §4 MT-B2] |
| MT-B3 one against many | the fewer's welfare, freedom or dignity · the more's welfare (a count: one against many, or two against one) | [6 §4] [6 §10] |
| MT-C1 dignity against use | the being's dignity · the user's possession, welfare, knowledge or esteem | [6 §4 MT-C1] |
| MT-D1 others against me | others' security, welfare, esteem (their due) or belonging · my freedom, welfare, esteem, integrity, cleanliness or belonging (a bond) | [6 §4] |
| MT-D2 protection against freedom | my welfare, guarded by another · my freedom | [6 §4] |
| MT-D3 my family against me | my family's belonging or welfare · my freedom, welfare, esteem, integrity or cleanliness | [6 §4] |
| MT-D4 received order against freedom | received_order (+ belonging when a family or community voices it) · freedom to live or love otherwise | [6 §4 MT-D4] |
| MT-E3 punishment against mercy | `punish` · `help` (duties, not goods) | [6 §4 MT-E3] |
| WK ways of knowing | the establishment's received way · the challenger's: `evidence`, `rigour`, `orthodoxy`, `faith`, `intuition`, `heterodoxy` | [6 §5] |
| AC-G1 person or thing | `thing` (product, body, shell; when lost: the body that lives on) · `person` | [6 §6] |
| AC-G2 the same or another | `body` (identity follows the body's making; when changed: the body that lives on) · `mind` (continuing mind and history) | [6 §6] |
| AC-H1 what makes us | the forces set against each other, in the order `nature`, `nurture`, `luck`, `will`; nature and nurture both against will → pole 1 `nature+nurture` | [6 §6] |

Changing the good or whose it is gives another tension; subkinds and facets (relation, beneficiary,
scale) never change it [6 §4]. No code has subkinds [6 §4] [6 §6].

## 6. Tests: telling entries apart

| Boundary | Test → result | Trace |
|---|---|---|
| welfare / security | harm suffered or spared now (a cure) → welfare; confidence harm will not come (wall, surveillance, a ban on a dangerous experiment) → security | [6 §10] |
| received order / security | respected because received (a village's reverence for how children come) → received_order; for fear of harm (a cloning ban because clones are dangerous) → security | [6 §10] |
| freedom / welfare | blocked or overridden by someone → freedom; capacity lost to illness, injury, age → welfare | [6 §10] |
| fulfilment / esteem / integrity | aims reached or wasted, seen or not → welfare (fulfilment); recognition by others, lost as shame → esteem; own standards, lost as guilt → integrity | [6 §10] |
| freedom / dignity | stopped from choosing (marriage barred, quarantine, forced sterilisation) → freedom; used for another's purpose (experiment without consent, harvesting) → dignity | [6 §10] |
| dignity / esteem / integrity | owed whatever one feels, harmed by use as a thing even if accepted without power to refuse → dignity; disgrace, low rank, shame (the "in-valid") → esteem; betraying one's standards, guilt, even unseen → integrity | [6 §10] |
| cleanliness / received order | disgust at the flesh itself → cleanliness; a category crossed (hybrid, monster, forbidden union) or the dead disturbed in their rest → received_order; another group → MT-B1, or MV-esteem/MV-freedom when condemned | [6 §10] |
| two goods in one act | record the one the work dwells on; the other only if weighed in a scene of its own (also a second MV for one act: a cover-up that kills a witness → knowledge and welfare) | [6 §10] |
| obedience / rebellion | fix by the good the authority serves (state: security; doctor, parent: the welfare of those in care; church: received order; maker, owner: possession; science establishment: knowledge) against the good the rebel defends | [6 §10] |
| using / harming (MV) | used as instrument (harvested, tested, bred, sold, owned) → MV-dignity; killed as obstacle, exposed to risk, left to die → MV-welfare | [6 §10] |
| tension / violation | the violator's claimed good granted → tension; shown only as vice → MV with `claimed_good` (pairs: appendix violations) | [6 §10] |
| A1 / B3 | "not yet, not like this" (waiting for proof) → MT-B3 | [6 §10] |
| A1 / A2 | knowing only as first step of a stressed making → MT-A1; looking, opening, proving itself recoiled from → MT-A2 | [6 §10] |
| A2 veil: cleanliness / received order | recoil from the flesh → cleanliness; from profanation of the sacred or the dead's rest → received_order; both shown → both goods | [6 §10] |
| A2 / D1, D3, MV-knowledge | a secret kept for the keeper's own interest → MT-D1 or MT-D3, or MV-knowledge when condemned | [6 §10] |
| B / D | own gain or loss removed and the conflict vanishes → kind D (D1, D2, D3 or D4: M6); saving self and family at strangers' cost → what the work dwells on | [6 §10] |
| D1 / D3 / D4 | claim rests on received order → D4 (even if family voices it); on claimants' own good → D3 family, D1 anyone else; both grounds → the one dwelt on, or two entries; do not ask blood or custom unless plain | [6 §10] [6 §4 MT-D4] |
| A1 / D4 | making or changing against the order → A1; living or loving against it → D4 | [6 §10] |
| D4 / D1 | a rule enforced for safety, out of fear of harm → D1 | [6 §10] |
| D1 neighbours | protection against freedom → D2; received order against a making or knowledge → A1, A2; taboo against a life or love → D4 | [6 §10] |
| B3 waiting | only the patient at risk → prudential, no tension, unless the cautious side argues for others; an institution's procedure against persisters → D1 | [6 §10] |
| favoured / counted / used | goal reached without the being (in the way, left behind) → favour: D1/D3 (own good a side), B1/B2 (not), B3 (a count); goal needs the being → MT-C1; one used for many → C1 if dwelling on thing-treatment, B3 on the count, both if both | [6 §10] |
| C1 / MV-dignity | user's claim has some weight → MT-C1; none → MV-dignity | [6 §10] |
| C1 / B1, D1 | using someone for a goal → C1; whom to favour → B1, D1 | [6 §4 MT-C1] |
| E3 | revenge with no mercy at stake → not MT-E3; turning in a relative who broke the law → MT-D1; impunity → the original MV with `outcome: prevails` | [6 §4 MT-E3] [6 §10] |
| earned / given | effort against birth is no tension: condemned sharing by birth → MV-esteem (standing) or MV-freedom (genetic caste); birth's claim granted → MT-A1 or AC-H1 | [6 §10] |
| WK / A2 | one side refuses to know ("do not test it") → MT-A2; both claim to know, differ on how → WK | [6 §10] |
| WK / D1 / MV-knowledge | orthodoxy silencing the dissenter → MT-D1 (freedom of thought) or MV-knowledge if condemned; WK only when the ways themselves are weighed; race for credit → MT-D1, or MV-esteem if stolen | [6 §10] [6 §5] |
| AC-G1 / welfare harm | person shown gone without asking whether they are → welfare (MV or NV) | [6 §10] |
| AC-G1 / MT-C1 | G1 first; once the world answers "a person", using it → MT-C1 or MV-dignity | [6 §10] |
| AC-G1 / AC-G2 | "is anyone still there?" → G1 (lost); "is she still Alice?" → G2; both argued → two entries | [6 §10] |
| H1 luck / nature / nurture | genes, upbringing, what chance writes into the body → nature or nurture even if called luck; destiny by gods or blood → nature | [6 §10] |
| will / freedom | barred from choosing → freedom (MT-D4, MV-freedom); author of oneself → will (AC-H1); both may coexist | [6 §10] |
| NV / MV / MT | made or released threat → MV-welfare by makers (+ MV-received_order if the making is condemned); a quarantine that confines is done by someone (MT-D1) | [6 §3.2] |

## 7. Near misses

| This | Nearly the same, but | Trace |
|---|---|---|
| A scientist plays God to cure; the work respects his aim → MT-A1 | the work shows it only as hubris → MV-received_order, `claimed_good: welfare` | [6 §1.2] |
| *Contagion*'s epidemic → NV | a virus released from a laboratory → MV-welfare by its makers | [6 §3.2] |
| *Lorenzo's Oil*: parents' untested cure against risk to others → MT-B3 | only the patient himself at risk → no tension (prudential) | [6 §10] |
| *Never Let Me Go* dwelling on clones as things → MT-C1 | dwelling on one life against many saved → MT-B3; both → both | [6 §10] |
| *Life Story*: race for credit, both granted → MT-D1 | Franklin's data taken, from the film's view → MV-esteem | [6 §5] [6 §3.1] |
| *Life in Bloom*: Mendelists obstruct Michurin, film's view → MV-knowledge | the work weighs both ways of knowing → WK | [6 §3.1] [6 §10] |
| *GATTACA*: in-valids barred from space → MV-freedom | Vincent rising by his own effort → AC-H1, will borne out (both entries) | [6 §6] |
| A village's reverence for how children come, against a cloned child's life → MT-D4 | a law against clones because they are dangerous → MT-D1 | [6 §10] |
| *Still Alice*: "is she still Alice?" → AC-G2 | "is anyone still there?" → AC-G1 lost; dementia shown without the question → welfare | [6 §6] |
| *Switched at Birth*: secret kept to spare them → MT-A2 | secret kept for the keeper's interest → MT-D1/D3 or MV-knowledge | [6 §10] |
| *Frankenstein* charnel work recoiled from as gore → cleanliness on the veil | as profanation of graves → received_order; both stressed → both goods | [6 §10] |

## 8. Fields (closed values; defaults in brackets)

| Field | Values and rule | Trace |
|---|---|---|
| `code` | as §5; MV goods written with `_`: `MV-received_order` | [6 §3.1] |
| `conflict` | short label, always; tells apart repeats of one code | [6 §11] [S §5] |
| `centrality` | `central`: launches the thread's main plot and is staged again, or the climax is set in it, or the resolution settles it (several may be); else `secondary`: premise, backdrop, one-scene debate left unsettled, a cost the resolution names, a closing vow, last-scene conflict, minor misdeeds | [6 §11] |
| pole `value` | a good id (§4), a duty (`punish`, `help`), a way (WK), or an account pole (§5); several goods on one pole joined by `+`; only these ids, never a plain word: a due is `esteem`, a bond or a people's unity `belonging`, a promised privacy `freedom` | [6 §12] [6 §4] |
| pole `whose` | required on every MT pole (`not_stated` when the work does not say): `own` · `kin` · `partner` · `group` · `community` · `strangers` · `one_person` · `many_people` · `future_people` · `made_being` · `not_stated`; MT-A2 knowledge pole: `one_person` · `oneself` · `a_people` · `humankind` · `science`; MT-C1 pole 2: `user` · `users_own_people` · `others` · `the_many` · `science`; received order: `nature` · `god` · `tradition` [`not_applicable`: duties, ways, accounts] | [6 §12] [6 §4] [6 §2.1] |
| pole `at_stake` | a few words on what is risked or kept ("her freedom (quarantined)" · "the town's lives"); AC: what is claimed | [6 §12] |
| pole `bearers`, `acts` | participant ids who argue or act for the pole; action `order`s cited for it (needed by the judgements) [`[]`] | [J §9.1] |
| `violator`, `victims`, `acts` | MV: violator ids, victim ids, the violating acts (incl. an omission); NV: `violator: []`, victims, the harming acts; else `[]` | [6 §12] [J §9.1] |
| `answer` | MT, WK: `pole_1` / `pole_2` (the side the work endorses, not who wins) · `compromise` (keeps both) · `open` · `tragic` (both affirmed, bearers of both ruined) · `no_ending`; MV, NV, AC: `not_applicable` | [6 §12] |
| `borne_out` | WK: `pole_1` · `pole_2` · `both` · `neither` · `open`; AC-G1, AC-G2: `pole_1` · `pole_2` · `open`; AC-H1: `nature` · `nurture` · `luck` · `will` · `together` · `open`; else `not_applicable` | [6 §12] |
| `mode` | MT, WK: `dilemma` (one character holds both, hesitation shown) · `opposition` (each pole a different character) · `implicit` (one carried, the other only harmed but granted; if the work grants it nothing, it is a violation); violations get no mode; else `not_applicable` | [6 §11] |
| `other.remainder` | answer `pole_1`/`pole_2`: `yes` when the winning side bears the other good's loss, shown as a loss; `no` [`not_applicable`] | [6 §12] |
| `other.framing_disputed` | `yes` when the work itself stages the dispute; [`no`] | [6 §11] |
| `other.authority` | when an authority is involved: `state` · `church` · `parent` · `doctor` · `employer` · `maker` · `scientific_establishment` [`none`] | [6 §12] |
| `other.legitimacy` | `granted` · `denied` · `disputed` (the tension), from the work's view [`not_applicable`] | [6 §12] [6 §2.1] |
| `other.facets` | `relation`, `beneficiary`, `scale`: a few words each (MT, WK) [`not_stated`] | [6 §4] [6 §12] |
| `other.pole_cites` | per pole: `relations` (`"A relation B"`) and `abstract` (idea, practice, knowledge ids) it cites [`[]`]; MV, NV: `other.cites` | [J §9.1] [S §5] |
| MV `other` | `claimed_good` (good id [`none`]); `vice` (§4 [`not_stated`]); `by_omission` `yes`/[`no`]; `outcome` `defeated` · `prevails` · `redeemed` · `no_ending`; `torn` `yes` (hesitation shown)/[`no`]; `whose` of the good | [6 §12] |
| NV `other` | `source` `natural` · `unknown`; `outcome` `overcome` · `survived_at_cost` · `lost` · `no_ending`; `whose` | [6 §12] |
| MT-B1 `other` | `others` `community` · `strangers`; `manner` (outsiders a group) `brother` · `included` · `tolerated` · `attacked` [`not_applicable`] | [6 §12] |
| MT-C1 `other` | `user_relation` `maker_owner` · `scientist` · `anyone_else` [`not_stated`] | [6 §12] [6 §4 MT-C1] |
| MT-E3 `other` | `position` `wronged` · `on_behalf` · `wrongdoer` | [6 §12] |

## 9. Evidence and doubts

| Rule | Trace |
|---|---|
| Every entry cites action `order`s (and relations, ids) in `evidence.actions`; add at most one short dossier quote only where the facts do not show it (e.g. a recoil: revulsion has no fact slot) | [F creators r4] [6 §12] |
| Quote the story (plot, dialogue, from any dossier section), never a critic, a reading or the reception; for real-event works only sentences about the work | [F evidence] |
| `doubts`: one line each: hesitations between codes, a thin dossier, a fact that seems miscoded | [S §5] |
