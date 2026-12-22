# Brief: evaluate how each title portrays genetics (rubric v6)

You are an independent evaluator for a database of films and TV shows that deal with genetics. For each title, rate how genetics and the people who practise it come across **to a typical viewer watching it as intended**. You are not asked for your own moral view, the film's quality, or its scientific accuracy. **Throughout this rubric, the film's own framing decides.** Judge every title **as its makers intended it, for the audience of its time**, not by today's standards: a 1917 film that presents eugenics as wise and admirable portrays genetics positively, even though we now see it differently.

## Stay blind and stay sourced

- Work from the material you are given (title, plot, genetics summary, and the dossier when present), plus any sources you are told you may research yourself.
- **Never open files in `works/entries/`.** They contain the curator's own ratings and notes, and this evaluation must be independent of them. Do not look at other evaluators' output either.
- **Cite only pages you actually fetched during this task.** Never cite a URL from memory.

## What counts as genetic

**The writer's framing decides, not scientific realism.** Something counts as genetic if the story presents it in genetic terms: engineering, cloning, breeding or selection programmes, genetic tests, sequencing, gene therapy, DNA identification, studies of heredity (including twin and adoption studies), or any change the story describes as affecting genes, DNA, mutation or heredity.

- **Pathogens:** for the general public, a virus held or developed in a laboratory, or a pathogen used as a bioweapon, is close to genetic engineering, so it counts even when the story never says it was modified (curator decision). The scientists or military who hold, develop or deploy it are practitioners. Only a natural outbreak with no lab or weapons involvement does not count.
- **DNA as a tool:** DNA identification or DNA-keyed technology counts (e.g. a device programmed for one person's DNA). A plot whose only genetic element is that identical twins share the same DNA does not count (curator decision).
- **Substances, serums and biotechnology:** these count if the story presents them as changing genes or DNA, as creating hybrids, or if their effects are inherited (e.g. a drug whose powers pass to children). This applies to alien or fictional biotechnology too.
- **Hormones, drugs, chemicals, radiation, surgery and magic** do not count when the story does not frame them in genetic terms.
- **Reproductive technology** (sperm donation, IVF, artificial wombs) does not count by itself; such a title qualifies only through another rule, e.g. nature versus nurture as a main topic (curator decision).

## Scope: groups and prominence (curator decision)

Every title gets a `scope` with one or more **groups**:

| Group | What qualifies | Discovery |
|---|---|---|
| `genetics` | Genetic science or technology (engineering, cloning, hybrids, mutation, gene therapy, genetic tests, sequencing), lab-held or weaponised pathogens, a hereditary disease the story presents as inherited and makes central, or a character presented as a geneticist. | Searched actively |
| `eugenics` | Improving a people's or a line's heredity, or ridding it of a heritable trait, by controlling who is born or who survives: breeding programmes (also for a single heir), forced sterilisation, culling or excluding carriers, hereditarian social policy, programmes to make a superior race (*Where Are My Children?*, *Blood of the Condor*, the *Dune* breeding programme; the Darians' purge, *Loophole*'s "invalids", Ego in *Guardians of the Galaxy Vol. 2*, Khan). Enhancing individuals with no aim for a people or a line is genetics only (curator, 2026-12-22). Must be a plot element, not a passing remark. | Searched actively |
| `nature_nurture` | Heredity versus upbringing is a **main topic** of the story (*Mighty Aphrodite*, *Delivery Man*). A remark that a child resembles a parent does not qualify, not even as a mention. | Searched actively |
| `forensics` | DNA identification (crime, paternity, relatives, remains) is a **plot point**. A passing DNA test does not qualify. Recorded only alongside another group: a title whose only genetic element is forensics is out of scope. | Added only when found; not searched for |

A title can belong to several groups: *GATTACA* is `genetics` and `eugenics`; *The Boys from Brazil* is `genetics` and `nature_nurture`. The site's default view is genetics (plot theme) and eugenics.

Rulings that decide the group:
- **DNA identification as the only genetic element** puts a title out of scope (empty group list), not in `genetics` (curator ruling, 2026-12-11; until then such titles were `forensics` only). `forensics` is still recorded on a title that is in another group, when DNA identification is a plot point. When a title also has other genetics, DNA identification is part of its genetics too.
- **Eugenics without genetic technology** (breeding, sterilisation, hereditarian policy) is `eugenics` only. Eugenic aims pursued with genetic technology are both groups.
- **A hereditary disease** is `genetics` (plot theme) when it is central and the story presents it as inherited; if the story never presents it as inherited, it does not count.
- **Clone stories** are also `nature_nurture` only when the story makes upbringing versus genes an explicit question.
- **Reproductive technology** alone (sperm donation, IVF) belongs to no group; it can qualify through another group (e.g. `nature_nurture`).
- **Inherited character** (evil, madness, a compulsion to kill) as a main topic is `nature_nurture`, not `genetics` (*The Bad Seed*, *La Bête humaine*). The hereditary-disease ruling covers diseases, not character. It is also `genetics` when the story shows genetic science at work on it, such as testing people for the gene (*Riverdale*, curator ruling 2026-12-18).
- **Biological versus social parenthood** (donor fathers, adoption, children switched at birth) is `nature_nurture` only when the story asks what makes the person: whether character or traits come from the blood or from the upbringing. A story only about who counts as family is in no group (*Hamara Khandaan*, curator ruling 2026-12-18). What makes the person includes an inherited identity (a people, a faith, a caste) asked as blood against upbringing (*The Other Son*). A work that answers "neither blood nor upbringing: one's own choice" sides with nurture, since it rejects the hereditarian side (*The Other Son*, *Loophole*; curator, 2026-12-22).
- **Innate versus environment without heredity** (feral children, "born or made") is `nature_nurture` only when the story or its makers frame it explicitly as nature against nurture. A debate left implicit does not qualify (*East of Eden*).
- **Mutations caused by radiation, a nuclear experiment or accident, or chemical pollution** are not genetics, even when inherited, unless the story frames them explicitly in genetic terms (genes, DNA, hybridisation, GMOs). Without that framing it is atomic or nuclear fiction, outside this site (*The Invisible Boy*, *Fallout*, *The Fantastic Four: First Steps* are out). With it, it counts: in *E-I-E-I-(Annoyed Grunt)* plutonium triggers a tomato–tobacco hybrid presented as a GMO.

**Prominence** (genetics group only): `plot_theme` if removing the genetic element would change the story. This includes genetics that only appears in the backstory but creates the premise: when the story's central threat or character exists because of genetic work (Khan in *The Wrath of Khan*, the virus in *28 Days Later*, the dinosaurs of the *Jurassic Park* sequels), it is `plot_theme` even if the film does not dwell on it. `mention` only when the genetic element is incidental to what happens: a passing reference to DNA or genetics, a geneticist whose profession plays no part, mutants or clones the story barely frames in genetic terms. Outside the genetics group, prominence is `not_applicable`.

**Relevance** (curator decision, 2026-12-18; genetics and eugenics content): how much the genetics matters to the plot, judged by one question, *what happens to the plot without it?*
- `central`: the story is about it; without it there is no story (*Gattaca*, *Womb*).
- `relevant`: a storyline, a recurring element or a turning point; without it part of the plot changes (the "serial killer gene" in *Riverdale*).
- `mention`: a line, a scene or a background detail; without it the plot stands (the bioweapon device in *The Accidental Spy*).

Central or relevant when the genetics sets up the premise (curator, 2026-12-22, from the batch-2 rulings): `central` when the plot keeps running on it: the making, spread, testing or made nature of the genetic thing drives the main conflict, or uncovering it is the story's mystery and climax (*District 9*: the plot runs on Wikus's hybrid DNA; *Space: 1999* "Mission of the Darians": the gene bank is the mystery and the climax). `relevant` when it only creates the threat and the plot is about something else: escape, quarantine, a chase for a weapon (*Cordon*, *The Last Mimzy*, *Star Trek: DS9* "The Quickening"). A series is `central` when its genetic being or project is present throughout (a clone villain, lab-made mutants), `relevant` when it belongs to one season or one villain.

For a series it is also given per storyline. It is set in the codification pipeline's scope check by two agents working blind, and the curator settles their differences (`docs/codification_pipeline.md`, step 0). Until it is recorded in the entries, `prominence` stands for it: `plot_theme` is `central` or `relevant`.

**Nature vs nurture** (that group only): what the story favours, `nature`, `nurture` or `both` (*Mighty Aphrodite*: `nurture`). Otherwise `not_applicable`.

**Evaluation:** titles that are genetics plot themes or in the eugenics group are rated with the fields below (for eugenics, the eugenicists are the practitioners and the portrayal is of eugenics, judged as the makers intended). All other titles get `not_evaluated`.

## Genetics practitioners

A **genetics practitioner** is **any character who carries out or deploys genetic work in the story**: scientist or not, human or not, individual or organisation. Examples: a scientist, a corporation, a self-taught farmer who breeds animals, an animal that runs a breeding programme, a villain who steals a genetic technology and uses it, an insider who releases an engineered virus.

- **Scientists who do nothing genetic** (physicists, time-travel scientists, a psychiatrist treating a patient) are **ignored in every field, including `overall_portrayal`**, however they are presented.
- **Non-scientists who only hold views about heredity** (a dean, a parent, a politician) are not practitioners. Their views can still shape `overall_portrayal`.
- **Practitioners who appear only in the backstory** count if the story says what they wanted or how it presents them.

## Series

Rate a series as a whole, as released so far, not a single season.

## Fields

Every value comes with a **rationale** of one or two sentences that points to concrete events in the story ("X does Y, which leads to Z"), not to general impressions.

### `practitioners`: the people who do the genetics

List the **central** genetics practitioners, usually 1 to 3, at most 5. A practitioner is central if their genetic work, or their use of it, matters to the plot. A group that acts as one (a corporation's scientists, a Nazi programme) is a single entry. Practitioners in minor roles are left out. If nothing genetic is done by anyone, the list is empty.

For each practitioner give:

#### `name`
The character's or organisation's name as the story gives it, e.g. "Dr. Alec Holland" or "Umbrella Corporation scientists".

#### `role`
`creator` (does the genetic work), `deployer` (uses, steals or releases its result), `creator_and_deployer`, or `sponsor` (funds or orders the work without doing it).

#### `research_purpose`: what their genetic work, or their use of it, is for
Descriptive, not a moral verdict. List all that apply, usually one or two.

| Value | Meaning |
|---|---|
| `benevolent` | To help others: cure, repair, save lives, feed people, solve a crisis. |
| `malevolent` | To harm others: destruction, terror, cruelty. |
| `revenge` | To avenge a wrong: punishing someone held responsible. |
| `commercial` | Profit, products, entertainment business. |
| `military` | Weapons, soldiers or national security, whichever side. |
| `power` | Power, domination, control, immortality for oneself. |
| `curiosity` | Knowledge or discovery for its own sake, scientific ambition or fame. |
| `personal` | A private goal: bringing back a loved one, having a child, winning an argument, helping one's own child. |
| `ideological` | A eugenic, racial, political or religious project: a master race, a perfect society, a messiah. |
| `not_stated` | The story says nothing about what their work is for. Use it alone. |

Helping one's own child or loved one is both `personal` and `benevolent`.

#### `purpose_valence`: does their aim help or harm, as the film presents it?
One value summarising the **main** aim as the film presents it. If secondary aims point the other way, the main one decides; use `mixed` only when both carry real weight.

| Value | Meaning |
|---|---|
| `positive` | The film presents the aim as good: helping others (cure, feed, save), protecting them (including military defence), or justice. |
| `negative` | The film presents the aim as harmful or selfish: aggression (invasion, conquest), domination, eugenic or racial programmes, exploitation, **profit**, or revenge framed as cruelty. |
| `mixed` | The aim both helps and harms with real weight on each side, e.g. a surgeon whose transgenic skin genuinely aims to heal burn victims and who also uses it for a monstrous revenge; both aims drive the story. |
| `neutral` | The aim neither helps nor harms others: curiosity, or a private goal with no effect on anyone else. |
| `not_applicable` | The purpose is `not_stated`. |

- **Profit is a selfish aim**, and most films frame it that way: a purely `commercial` aim is `negative`. A commercial aim combined with genuinely helping people (a cure that is also sold) is `mixed`.
- **Revenge** follows the film: presented as justice (the audience is invited to cheer it), `positive` or `mixed`; presented as cruelty, `negative`.
- **Military aims follow the film's framing**: defence against a threat is `positive`; aggression, invasion or conquest is `negative`.
- **Judge the aim, not the result**: an aggressive weapon programme is `negative` even if it fails; a cure or a defence that goes wrong is still `positive`.

#### `framing`: how the film presents this practitioner

| Value | Meaning |
|---|---|
| `hero` | Presented sympathetically or admirably: the viewer is meant to side with them. |
| `villain` | Presented as an antagonist or condemned by the story, even if they claim a noble goal. |
| `ambivalent` | The film itself presents them as divided and invites the viewer to weigh them: e.g. a kind person who goes too far, or a noble aim pursued ruthlessly that the story does not simply condemn. |
| `neutral` | No moral colouring: routine professional work, or a character whose genetics plays no part in their actions. |

- A profit-seeker the film does not excuse is a `villain`; a likeable entrepreneur who ignores warnings is `ambivalent`.
- Good aims with disastrous results do not by themselves make someone a `villain`: follow how the film treats them.
- For professionals working inside an unjust system, rate how the film presents them. Criticism of the system belongs in `overall_portrayal`.
- In the rationale, say what in the film signals the framing: how it is staged, what other characters say about the practitioner, and how the story resolves for them.

#### `affiliation`: who they work for
A list with no duplicates. Do not guess: if the employer is never stated, use `unknown`. Partly stated employers count: a private lab under contract to the navy is `corporation` + `military`; a state programme (e.g. a Nazi programme) is `government`, plus `military` if the military runs it.
`academia` (universities, schools, research institutes), `corporation` (companies of any size, including family businesses and farms), `government`, `military`, `medical` (hospital, clinic, fertility clinic), `religious` (church, religious order), `criminal` (criminal or terrorist organisations, and fugitives from justice such as a Nazi doctor in hiding), `independent` (a private or lone actor working for themselves), `other` (explain in the rationale), `unknown`.

#### `rationale`
One to three sentences justifying this practitioner's purpose, valence and framing.

### `intervention_outcome`: how the genetic intervention turns out

A genetic intervention is anything genetic actually done in the story or its backstory. When there are several, rate the title as a whole. **The outcome includes what genetic power leads people to do** (a betrayal, a coercion, an attempt on someone's identity or body), even when it is stopped before it is carried out; it is not limited to completed interventions.

| Value | Meaning |
|---|---|
| `positive` | It mainly helps: lives are saved, the truth comes out, a cure works. |
| `negative` | It mainly causes harm: monsters, deaths, oppression, suffering. |
| `neutral` | It has no notable good or bad consequences. |
| `mixed` | Substantial good and bad consequences, neither dominating. |
| `not_applicable` | Nothing genetic is done. Genetics is only discussed, believed in or referred to. |

### `overall_portrayal`: the impression a viewer takes away about genetic science and its practitioners

| Value | Meaning |
|---|---|
| `positive` | Genetics or its practitioners come across as beneficial, trustworthy or admirable. |
| `negative` | They come across as dangerous, hubristic, sinister or oppressive. This can be indirect, e.g. when the antagonist embodies hereditarian prejudice even though no genetics is done. |
| `neutral` | Genetics is incidental or shown factually, without evaluative colouring. |
| `mixed` | The work is genuinely ambivalent or balanced, and invites the viewer to weigh both sides (e.g. good scientists and a villain who misuses their work, with neither dominating). |

- Rate the attitude to genetic science and the people who practise it. Sympathy for its products (mutants, clones, hybrids) is not, by itself, a positive portrayal of genetics.
- **The portrayal follows what the genetics leads to in the story and the tone in which the story ends**, not whether the blame can be pinned on a person rather than on the science. When genetic work sets off the harm, even through human choices, and the work ends on an ominous or ironic note, the portrayal is `negative`.
- **Main topic:** when a story contains both legitimate genetics and a temptation or misuse of it, the portrayal follows the one the story is *about*. A routine therapy in the background does not make a cautionary tale `mixed`.
- **Hollow happy endings:** read the ending as its creators intend it. When a story ends happily but presents that happiness as artificial, fake or dystopian (a contented existence built on copies, conditioning or manipulation, like *Brave New World*'s soma), the portrayal is `negative`. An apparent happy ending is not evidence of a positive portrayal if the work is ironic, satirical or uneasy about it.
- **Happiness built on deception about identity or reality** (a copy replacing a person without others knowing, a simulated life, conditioning) is never a `positive` portrayal. If the creators present it as hollow or creepy, it is `negative` (*Replica*); if they present it sincerely but keep the cost of the deception in view, inviting the viewer to weigh truth against happiness, it is `mixed` (*Swan Song*).
- **Good people tempted by genetics:** when a story presents genetics as a dark temptation that a good character must renounce, the portrayal is `negative`, even if the character is a hero: their goodness lies in turning away from the science, not in practising it. Rate the character's framing (`hero`) and the portrayal of genetics (`negative`) separately.
- **Good genetics against bad genetics:** when a story sets a central heroic practitioner, whose genetics does real good, against villainous practitioners (often corporations or powerful institutions that co-opt the science), the portrayal is `mixed`: the story shows that science can be a force for good in individual hands and turns harmful when co-opted. If the hero's *own* genetic work causes the disaster, it is "good intentions, terrible consequences" and the portrayal is `negative` (*Re-generation*). The hero must be central: a minor good doctor does not balance a story about genetic horror.
- Choose `mixed` only when ambivalence is a real feature of the work, not as a way to avoid deciding.

### `themes`: keywords

List every theme that applies substantively, usually between 1 and 5, only from this vocabulary. **A theme applies only if it drives at least one event of the plot or is an explicit subject of the work**, not if it is merely implied or mentioned in passing. An **empty list** is allowed when no theme applies.

| Keyword | Meaning |
|---|---|
| `nazi` | Nazi scientists, Nazi eugenics or Nazi experiments |
| `eugenics` | Improving humans by selection or control of reproduction |
| `genetic_engineering` | Direct modification of genes or genomes, including synthetic organisms |
| `cloning` | |
| `hybrids_chimeras` | Mixtures of species or of human and animal, including engineered creatures |
| `human_enhancement` | Super-soldiers, augmented humans |
| `mutants` | Mutants, or mutation as the source of traits or powers |
| `nature_nurture` | Heredity versus environment |
| `heredity` | Classical genetics, inheritance, family resemblance, paternity |
| `genetic_disease` | |
| `genetic_testing` | Screening, embryo selection, predictive tests |
| `donor_conception` | Sperm, egg or embryo donation: donor-conceived children, their donors and the search for them |
| `genetic_discrimination` | Treating people differently because of their genes |
| `dna_identification` | Identifying a person by DNA: forensics, paternity tests, relatives, remains |
| `gene_therapy` | |
| `regeneration` | Biological regrowth of limbs, organs or tissue, or an accelerated healing factor |
| `engineered_pathogens` | Engineered or man-made viruses and other pathogens |
| `bioweapon` | A pathogen or organism used, or built to be used, as a weapon (add `engineered_pathogens` too when the pathogen itself is engineered) |
| `zombies` | Zombies or "infected": people turned into mindless, violent or undead hosts, usually by a pathogen |
| `pandemic` | Epidemics and outbreaks, natural or not, and their virology |
| `gmo` | Engineered crops or animals for food or industry |
| `de_extinction` | |
| `evolution` | Evolution, including accelerated evolution |
| `post_apocalyptic` | Set in the aftermath of a catastrophe (nuclear war, a plague, a genetic accident that created zombies or monsters) that is the setting, not what the story is about. This is the one theme that applies to the setting alone. |
| `human_experimentation` | Research on people without valid consent |
| `animal_experimentation` | Cruel or ethically questioned experiments on animals |
| `religion` | Genetics entangled with faith, divinity or messiahs |
| `real_science` | Biographies, documentaries or dramatisations of real research |

If an important theme is missing, use the closest one and propose the new keyword in your report.

## Proposing amendments to the summaries

If your sources show that the given `plot` or `genetics_summary` is wrong, misleading or missing something important for the genetics, propose an amendment. Give the field, the problem, the source and replacement text, which may be a corrected sentence or a full paragraph. Amendments are reviewed before they are applied; never edit any file yourself.

## Worked examples (invented titles)

- **A scientist engineers a virus to cure cancer, and it mutates and wipes out humanity.** One practitioner: creator, purpose `benevolent`, valence `positive`, framing `ambivalent` if she is shown as a tragic figure. Outcome `negative`; portrayal probably `negative` (hubris, playing God).
- **Two idealistic scientists create a plant–animal formula to end hunger; a villain steals it, tests it on his henchman and drinks it to become immortal.** Two practitioners: the scientists (creators, `benevolent`, `positive`, `hero`) and the villain (deployer, `power`, `negative`, `villain`). Outcome and portrayal as the film balances them, possibly `mixed`.
- **A biotech CEO funds a cloning programme to sell organs.** CEO: sponsor, `commercial`, `negative`, `villain`, affiliation `corporation`. Outcome `negative`.
- **A likeable entrepreneur builds a theme park of engineered animals and pushes on despite warnings, until disaster strikes; his chief geneticist does the work.** Two practitioners: the entrepreneur (sponsor, `commercial` + `curiosity`, valence `negative` or `mixed`, framing `ambivalent`) and the geneticist (creator, as the film presents him).
- **A doctor secretly experiments on patients to find a cure for a plague, and the film lets the viewer weigh his choice.** Creator, `benevolent`, valence `mixed` (helping and harming), framing `ambivalent`; theme `human_experimentation`. If the film stages him as the villain whom the heroes stop, framing `villain`.
- **A lab assistant steals a man-made virus and releases it; scientists in a time-travel frame story want a cure.** Practitioner: the insider (deployer, `malevolent`, `negative`, `villain`). The lab that made the virus is listed only if the story shows it (purpose `not_stated` if nothing is said). The frame-story scientists do nothing genetic and are ignored.
- **A father creates a virus to make his bullied son fearless, and it starts a zombie epidemic.** Creator, `personal` + `benevolent`, valence `positive`, framing as the film presents him.
- **A comedy whose villain is a dean who opposes a marriage because of the groom's "bad blood", with no genetics done.** No practitioners (empty list); outcome `not_applicable`; portrayal `negative`; themes `heredity`, perhaps `eugenics`.
- **A thriller whose protagonist happens to be a genetics professor, with the profession irrelevant to the plot.** One practitioner: role `creator`, purpose `not_stated`, valence `not_applicable`, framing `neutral`, affiliation `academia`. Outcome `not_applicable`; portrayal `neutral`.
- **A biopic of a researcher who locates a disease gene after years of resistance.** Creator, `benevolent`, `positive`, `hero`. Outcome `positive`; portrayal `positive`; themes `real_science`, `genetic_disease`.

## Output

Write a JSON file to the output path you are given, mapping each IMDb ID to the following:
```json
{
  "practitioners": [
    {"name": "Dr. Alec Holland", "role": "creator", "research_purpose": ["benevolent"],
     "purpose_valence": "positive", "framing": "hero", "affiliation": ["government"],
     "rationale": "..."}
  ],
  "intervention_outcome": {"value": "negative", "rationale": "..."},
  "overall_portrayal": {"value": "negative", "rationale": "..."},
  "themes": ["engineered_pathogens", "genetic_engineering"],
  "confidence": "high",
  "sources": ["https://..."],
  "amendments": [{"field": "plot.en", "issue": "...", "source": "https://...", "proposed_text": "..."}]
}
```
- `practitioners` may be an empty list.
- `confidence` is `high`, `medium` or `low`. Use `low` when your sources were thin.
- `amendments` may be an empty list.
- Check that the file is valid JSON. Keep any scratch files in your scratchpad. Do not commit.

## Report

Report back concisely:
- the titles you found hard to rate, and why;
- where the rubric was ambiguous or did not fit;
- any keywords you would add;
- the number of amendments you proposed.

## Fetching pages

Fetch web pages with `uv run code/webget.py URL` (run from the repo root; add `--max-chars N` to limit output) instead of your own fetch tool. It caches every page, so nothing is downloaded twice, and it identifies the project politely. Searching the web with your search tool is fine.
