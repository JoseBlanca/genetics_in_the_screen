# Scope check: the sheet

You decide, for each work, whether it belongs in a database of fiction about genetics, assisted
reproduction, medicine, the mind, the care of animals, the study of nature and its applied knowledge; which of these **fields** its story has;
how **relevant** each is to its plot; and, for genetics, in which groups the work is and, for nature
versus nurture, which side the story takes. Another agent decides the same works independently; the curator settles where
you differ. Decide from the evidence; never guess beyond it. All the rules you need are in this file.

The fields are equals: ask the same questions of each, in every work, whatever the work seems to be
mainly about.

## 1. Procedure, for each work

1. Read the dossier. For a series, also the episode dossiers that the dossier or the series'
   enrichment file names (in `episodes/`, beside the dossier), and the enrichment file itself if it
   is listed.
2. List the dialogue there is, with the command your prompt gives (add `--episodes` for a series).
   Where the dossier leaves a question open (is the gene inherited or made? is the therapist a
   psychiatrist or a psychologist? would the story change without the operation?), search the
   dialogue for the words that settle it with `zgrep -i` on the files it lists, and read around the
   hits. Quote what you use. Words: `gene`, `DNA`, `heredit`, `clone`, `blood`, `born`, `raised`;
   `fertil`, `donor`, `surrogate`, `embryo`; `doctor`, `surg`, `operat`, `patient`, `vaccine`;
   `psychiatr`, `psycholog`, `therap`, `analyst`, `asylum`; `vet`, `put down`; `species`, `specimen`,
   `zoolog`, `biolog`, `botan`, `fossil`, `expedition`.
3. Go through the nine fields of §2 one by one. For each that has an act in the story, decide its
   relevance (§3).
4. Apply the genetic rules (§4): groups, nature versus nurture, identification.
5. For a series, do the same for each storyline (an arc, or a single episode), then for the series
   as a whole.
6. A single episode is judged by itself: only what happens in it counts, not the rest of its series.
   When your prompt says that only some episodes of a series are coded, judge those as if they were
   the whole run.
7. Write down every doubt: the question, the scenes that raise it, and what you chose.

## 2. The fields

What the story presents decides, not scientific realism: an impossible operation done to cure a patient is medicine, as a
dinosaur clone is genetics.

| Field (id) | What belongs to it |
|---|---|
| `genetic` | what §4.1 counts as genetic, and eugenics (§4.2) |
| `reproductive` | bringing about a pregnancy or a birth by technical means: IVF, insemination, egg and sperm donation, frozen or exchanged embryos, artificial wombs and hatcheries (without cloning); the technique used decides, never its purpose or outcome: insemination done for a cruel experiment is `reproductive` as much as a couple's treatment; rare techniques in people count (ovarian tissue frozen, a womb transplanted to receive an embryo, embryos made for research), techniques used on animals do not; a technique planned, refused, called off, faked or only claimed counts when the plot turns on it; so does a story that exists because of a technique used before it began (a child looks for the donor); infertility with only tests, drugs or timed intercourse does not (treating it is `medical`), nor does a surrogate whose IVF is only implied |
| `medical` | **treating people**: diagnosing, treating, operating on or nursing a living human patient, or deciding not to; an untried treatment given only to save this patient; treating and containing a natural epidemic; reviving a patient who has just died, as a doctor does; abortion, contraception and ordinary births |
| `medical_research` | **trying to learn or develop something** about the human body, its diseases or their remedies, beyond one patient's care, with or without a patient: looking for the cause of a disease or an epidemic; developing a drug, a vaccine, an operation or a device put in the body; a trial or an experiment on people, on animals or on oneself; a drug or an operation tried on healthy people to change or strengthen them |
| `psychiatric` | a psychiatrist or a psychiatric institution assessing, treating or confining a person for their mind: therapy, drugs, shock treatment, commitment to an asylum; brain surgery done to change the mind |
| `psychological` | a psychologist, a psychoanalyst without a medical role, a therapist or a counsellor assessing or treating a person's mind; an experiment on people's minds or behaviour |
| `mind_not_stated` | as the two above, when the story does not say which of the two professions it is: never guess |
| `veterinary` | diagnosing, treating, operating on or putting down an animal as its carer |
| `nature_study` | **studying living nature to know it**: watching, following, describing, collecting, classifying or testing animals, plants or their environment, in the wild or in captivity, whatever the person's profession or title, amateurs included; fossils too, and living dinosaurs, invented species and the life of other planets when they are studied as nature; studying or testing animals or plants in order to control them or fight them; examining the wounds or remains of a victim to know which animal did it; defending nature, when done by those who study it or because of what a study found |
| `nature_practice` | **applying knowledge of living nature to act on it**: acting on animals, plants, or a wild or cultivated place, to change, control, use, protect or restore them, by using what is known of them (how an animal behaves or what it needs, how a crop grows, what kills a pest, how soil, water or a wild place works), known from science, a book, a tradition or experience; farmers and amateurs included, whatever the title: controlling a pest or a plague; growing crops, trees or livestock when the story turns on how it is done (a method, a disease, a drought, a plan to make something grow); bringing a species to a place or back to it; managing wildlife, water or a wild place (sharing out or damming the water of the fields too, when the story turns on it, whoever owns it); protecting or restoring a species or a place; making a dead place or planet live (a stated project to do it is enough); rescuing, raising or returning to the wild one animal with knowledge of it; protecting a herd or a population from a disease. The end may be bad: a pest released on crops by what is known of it counts. When the knowledge applied cannot be named, it is not of the field |

| Case | Rule |
|---|---|
| several fields in one act | choosing an embryo by its genes: `genetic` and `reproductive`; giving a gene therapy: `genetic` and `medical`; developing one: `genetic` and `medical_research` |
| treating or studying | finding out what one patient has is treating, however hard it is; an act that both treats a patient and studies something takes both fields, `medical` and `medical_research`; what is done decides, not the job title. Judge the relevance of each by itself (§3) |
| learning medicine | learning or teaching medicine (lectures, dissection, exams): no field |
| beings made from corpses, the dead raised | not `medical`, unless the person is trying to cure a patient (reviving someone who has just died, as a doctor does, is). Making a being out of dead bodies is `medical_research` when somebody experiments to do it, and belongs to no field otherwise; it is never `genetic`, unless the story puts it in genetic terms. Raising a dead person otherwise belongs to no field, unless the story puts it in genetic terms |
| cloning | `genetic` only, never `reproductive`, also when the story shows the pregnancy or an artificial womb |
| impregnation by an alien or a supernatural being | no field, unless a human doctor or laboratory uses the technique, even if aliens are involved |
| assisted reproduction | ordinary IVF is `reproductive` only, never also `medical`, although doctors do it; an operation that is a step of an IVF (eggs or sperm taken out) belongs to it, `reproductive` only; care for a harm the technique does, and the reduction of a multiple pregnancy, are `medical`, as abortion is; developing or testing a technique of reproduction takes both `reproductive` and `medical_research` |
| one story of a series | when the dossier says that it tells one story of a series, judge that story as the whole work; what the dossier gives to another story is at most a `mention`, also when it touches this one |
| the mind | psychiatry and psychology are fields of their own, never also `medical` or `medical_research` for the same act. Which one: a profession the story states decides, also in the cast list; else a psychiatric institution, shock, brain surgery or drugs for the mind: `psychiatric`; else "therapist" or "counsellor", or an experiment on the mind: `psychological`; else `mind_not_stated` |
| germs | a germ made, held or used as a weapon: `genetic` (§4.1); a natural epidemic: `medical` for treating and containing it, `medical_research` for finding its cause or a remedy; a vaccine or cure is not `genetic` unless the story makes it so |
| no living patient | autopsies and the work of police doctors belong to no field, unless done to understand a disease (`medical_research`) |
| profilers | a psychologist who only helps the police catch someone belongs to no field, unless they also treat or experiment on someone |
| magic and prayer | no field. A folk healer or a quack counts when the story presents the act as a treatment |
| surrogacy | no field, medical or not: a contested social practice, not assisted reproduction. A story driven by it does not have the field `reproductive` because of it. IVF or another technique that itself drives the story still counts when a surrogate also appears |
| a doctor outside the work | a love affair or a murder with a gun belongs to no field, whoever does it. A murder by a false prescription is `medical` |
| an experiment on an animal | not `veterinary`: it takes the field it is done for |
| nature or medicine | research on animals or plants for a medical or a genetic end (a drug tried on monkeys, a cure sought in the forest) is `medical_research` or `genetic`; it is also `nature_study` only when the animals or plants are studied for themselves too |
| not the study of nature | hunting, trade, training for shows, zoos and gardens, unless somebody also studies the animals or plants; defending nature with no study behind it; an alien met only as an enemy or a patient; watching animals with no wish to know, record or find them; giving or showing animals or plants only to please somebody; killing pests, by itself; a biologist who does none of this work in the story: not `nature_study` |
| study or practice of nature | finding out is `nature_study`, using what is known is `nature_practice` (testing what kills a pest: study; spraying it: practice); an act that does both takes both fields; so does the defence of nature by those who study it, when they act on nature with what they know |
| not applied knowledge of nature | a farm, a ranch, a vineyard or a garden as only the setting; hunting, taming, training, riding, zoos or trade, unless done to manage or protect a population; saving an animal out of affection with no knowledge of it used; a protest, a lawsuit or a sabotage in defence of nature that rests on no knowledge of nature; guarding animals from poachers, or hunting poachers down, when no knowledge of nature used for it can be named; killing one dangerous animal or a monster; people harmed by pollution or a poison, and those who investigate it; aliens who invade the Earth or change it for themselves; magic; breeding or crossing to change animals or plants, cloning or changing genes (`genetic`; pairing the last animals of a species so that it survives, with nothing said of heredity, is `nature_practice`); treating an animal as a patient (`veterinary`): not `nature_practice` |
| the expert who explains an animal that attacks people | the examining, tracking and explaining are acts of `nature_study`; §3 decides whether they are more than a mention. The attack itself is no act of the field |
| a profession only | someone who is a doctor, a nurse, a psychologist or a vet, and does nothing of the work in the story, does not bring in the field |

## 3. How relevant each field is

One question for every field, the same for all: *what happens to the plot without the field's acts?*

| `relevance` | Meaning |
|---|---|
| `central` | the story is about it; without it there is no story |
| `relevant` | a storyline, a recurring element or a turning point; without it part of the plot changes |
| `mention` | a line, a scene or a background detail; without it the plot stands: a passing reference, a wound dressed on the way, a hospital as a setting, someone whose profession plays no part |

A field **drives** the story when it is `central` or `relevant`; a `mention` is in the background.

- **What created the premise counts.** When the threat or the main character exists, or is as they are,
  because of an act of the field, the field is at least `relevant`, even if the act came before the
  story began. Then: `central` when the plot keeps running on it (doing it, spreading it, testing it or
  living with what it made drives the main conflict, or uncovering it is the story's mystery and
  climax); `relevant` when it only creates the threat or the situation and the plot is about something
  else (escape, a chase, a love story).
- **A series** is `central` in a field that is present throughout, even if some storylines are mentions
  of it; `relevant` when the field belongs to one season, one storyline or one character.
- Several fields can drive one story, and more than one can be `central`; judge each by itself, not
  against the others.
- An illness or an injury is not an act of a field. An illness story is `medical` when the
  diagnosing, treating, nursing or deciding not to treat moves it.
- A field with no act in the story is not listed: an illness nobody treats, someone's profession alone. An
  act of the field that is only spoken of is a `mention`. One exception: §4.4.
- **In scope.** A work is in scope when at least one field drives it, or when it is in at least one
  group of §4.2. Otherwise it is out; still list the fields it mentions.

## 4. Genetics

### 4.1 What counts as genetic

**The writer's framing decides, not scientific realism.** Something counts as genetic if the story
presents it in genetic terms: engineering, cloning, breeding or selection programmes, genetic tests,
sequencing, gene therapy, DNA identification, studies of heredity (including twin and adoption
studies), or any change the story describes as affecting genes, DNA, mutation or heredity.

- **Pathogens:** a virus held or developed in a laboratory, or a pathogen used as a bioweapon,
  counts even when the story never says it was modified; the scientists or military who hold, develop
  or deploy it are practitioners. Only a natural outbreak with no lab or weapons involvement does
  not count.
- **DNA as a tool:** DNA identification or DNA-keyed technology counts (a device programmed for one
  person's DNA). A plot whose only genetic element is that identical twins share the same DNA does
  not count.
- **Substances, serums and biotechnology** count if the story presents them as changing genes or
  DNA, as creating hybrids, or if their effects are inherited (a drug whose powers pass to
  children). This applies to alien or fictional biotechnology too.
- **Hormones, drugs, chemicals, radiation, surgery and magic** do not count when the story does not
  frame them in genetic terms. Ordinary medicine (a vaccine, a serum, a transfusion) is not genetics
  unless the story makes it genetic.
- **Reproductive technology** (sperm donation, IVF, artificial wombs) does not count by itself.
- **Schoolbook facts** (the father's chromosomes decide the sex) are not genetics.

### 4.2 Groups

`groups` are about genetics and heredity only; a work with none can still be in scope through
another field.

| Group | What qualifies |
|---|---|
| `genetics` | genetic science or technology (engineering, cloning, hybrids, mutation, gene therapy, genetic tests, sequencing), lab-held or weaponised pathogens, a hereditary disease the story presents as inherited and makes central, or a character presented as a geneticist |
| `eugenics` | improving a people's or a line's heredity, or ridding it of a heritable trait, by controlling who is born or who survives: breeding programmes (also for a single heir), forced sterilisation, culling or excluding carriers, hereditarian social policy, programmes to make a superior race (*Where Are My Children?*, *Blood of the Condor*, the *Dune* breeding programme; the Darians' purge, *Loophole*'s "invalids", Ego in *Guardians of the Galaxy Vol. 2*, Khan). Enhancing individuals with no aim for a people or a line is `genetics` only. Must be a plot element, not a passing remark |
| `nature_nurture` | heredity versus upbringing is a **main topic** of the story (*Mighty Aphrodite*, *Delivery Man*). A remark that a child resembles a parent does not qualify, not even as a mention |
| `forensics` | DNA identification (crime, paternity, relatives, remains) is a **plot point**. A passing DNA test does not qualify. Recorded only alongside another group, never alone |

A work can be in several groups: *GATTACA* is `genetics` and `eugenics`; *The Boys from Brazil* is
`genetics` and `nature_nurture`.

- **DNA identification as the only genetic element** gives an empty group list, not `genetics`
  (see §4.5). `forensics` is recorded on a work that is in another group, when DNA identification
  is a plot point; when a work also has other genetics, the identification is part of its genetics
  too.
- **Eugenics without genetic technology** (breeding, sterilisation, hereditarian policy) is
  `eugenics` only. Eugenic aims pursued with genetic technology are both groups.
- **A hereditary disease** is `genetics` when it is central and the story presents it as inherited;
  if the story never presents it as inherited, it does not count.
- **Clone stories** are also `nature_nurture` only when the story makes upbringing versus genes an
  explicit question.
- **Reproductive technology** alone (sperm donation, IVF) is in no group; it can qualify through
  another group (`nature_nurture`). Its field is `reproductive`.
- **Inherited character** (evil, madness, a compulsion to kill) as a main topic is `nature_nurture`,
  not `genetics` (*The Bad Seed*, *La Bête humaine*); the hereditary-disease rule covers diseases,
  not character. It is also `genetics` when the story shows genetic science at work on it, such as
  testing people for the gene (*Riverdale*).
- **Biological versus social parenthood** (donor fathers, adoption, children switched at birth) is
  `nature_nurture` only when the story asks what makes the person: whether character or traits come
  from the blood or from the upbringing. A story only about who counts as family is in no group
  (*Hamara Khandaan*). What makes the person includes an inherited identity (a people, a faith, a
  caste) asked as blood against upbringing (*The Other Son*).
- **Innate versus environment without heredity** (feral children, "born or made") is
  `nature_nurture` only when the story or its makers frame it explicitly as nature against nurture.
  A debate left implicit does not qualify (*East of Eden*).
- **Mutations caused by radiation, a nuclear experiment or accident, or chemical pollution** are not
  genetics, even when inherited, unless the story frames them explicitly in genetic terms (genes,
  DNA, hybridisation, GMOs). Without that framing it is atomic or nuclear fiction (*The Invisible
  Boy*, *Fallout*, *The Fantastic Four: First Steps* do not count). With it, it counts: in
  *E-I-E-I-(Annoyed Grunt)* plutonium triggers a tomato–tobacco hybrid presented as a GMO.

### 4.3 Relevance of the genetic field

§3, applied to the work's genetics and eugenics:

- `central`: the story is about it; without it there is no story (*Gattaca*, *Womb*).
- `relevant`: a storyline, a recurring element or a turning point; without it part of the plot
  changes (the "serial killer gene" in *Riverdale*).
- `mention`: a line, a scene or a background detail; without it the plot stands (the bioweapon
  device in *The Accidental Spy*): a passing reference to DNA or genetics, a geneticist whose
  profession plays no part, mutants or clones the story barely frames in genetic terms.

Genetics in the backstory that creates the premise (the threat or the hero exists because of genetic
work: Khan in *The Wrath of Khan*, the virus in *28 Days Later*, the dinosaurs of the *Jurassic Park*
sequels) is at least `relevant`. Then:

- `central` when the plot keeps running on it: the making, spread, testing or made nature of the
  genetic thing drives the main conflict, or uncovering it is the story's mystery and climax
  (*District 9*: the plot runs on Wikus's hybrid DNA; *Space: 1999* "Mission of the Darians": the
  gene bank is the mystery and the climax).
- `relevant` when it only creates the threat and the plot is about something else: escape,
  quarantine, a chase for a weapon (*Cordon*, *The Last Mimzy*, *Star Trek: DS9* "The Quickening").
- A series is `central` when its genetic being or project is present throughout (a clone villain,
  lab-made mutants), even if some storylines are mentions; `relevant` when it belongs to one season
  or one villain.

### 4.4 Nature versus nurture (that group only)

What the story favours: `nature`, `nurture` or `both` (*Mighty Aphrodite*: `nurture`). A work that
answers "neither blood nor upbringing: one's own choice" sides with `nurture`, since it rejects the
hereditarian side (*The Other Son*, *Loophole*). Otherwise `not_applicable`.

In this group, list `genetic` as a field that drives the story, whether or not any genetic science
appears, since heredity is what the story asks about: `central` when the story is about that question,
`relevant` when the question belongs to a part of it.

### 4.5 Identification by DNA

`identification` is `yes` on the `genetic` field when identifying a person by DNA (a crime, a
paternity, a lost relative, remains) drives the story and the work is in no group of §4.2. The field
is then `genetic`, `central` or `relevant`, and `groups` stays empty. In every other case it is `no`. A
DNA test that is only a line or a scene is `genetic`, `mention`, `no`.

## 5. Output: `<imdb_id>.scope.json`, one per work, valid JSON, no null

```
{
  "imdb_id": "tt…",
  "agent": "<your agent name>",
  "in_scope": "yes" | "no",
  "fields": [                        // every field with an act in the story, each once; [] if none
    {"field": "genetic" | "reproductive" | "medical" | "medical_research" | "psychiatric" | "psychological" |
              "mind_not_stated" | "veterinary" | "nature_study" | "nature_practice",
     "relevance": "central" | "relevant" | "mention",  // §3
     "identification": "yes" | "no",                 // yes only on genetic (§4.5)
     "content": "one line: its acts, and what would change without them"}
  ],
  "groups": ["genetics", "eugenics", "nature_nurture", "forensics"],   // those that apply, or []
  "nature_nurture": "nature" | "nurture" | "both" | "not_applicable",
  "storylines": [                                    // series only; [] for a film or an episode
    {"label": "<short name>", "episodes": ["tt…", …],
     "fields": [ … ],                                // as above, for this storyline
     "content": "one line: what the storyline is about"}
  ],
  "reason": "two to four sentences: what drives the story and why these fields, relevance and groups",
  "evidence": ["a quote or dossier line, with its source label", …],   // at least one when in scope
  "doubts": [{"question": "…", "scenes": "…", "chose": "…"}]           // [] if none
}
```

- `fields` and `groups` are the work's: for a series, across the whole run. A field that
  drives at least one storyline drives the series.
- List a storyline when a field drives it, or when it has genetic or eugenic content.
- Check your folder with the `check` command your prompt gives, and fix every error it reports.
