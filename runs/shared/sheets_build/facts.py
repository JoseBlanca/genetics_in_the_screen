from lib import edit
edit("facts.md", [
("  `1_foundations.md` · `R` `docs/rulings.md` · `J` `3_judgements.md` · `new` a rule added here.\n",
 "  `1_foundations.md` · `R` `docs/rulings.md` · `J` `3_judgements.md` · `new` a rule added here ·\n  `shared` the shared rules for all fields.\n"),
("2. Decide: the whole work, **units**, or `anthology` (§2). 3. Find the genetic thread and segment it (§3).\n",
 "2. Decide which fields drive the story (§2.1), then: the whole work, **units**, or `anthology` (§2.2).\n3. Find the thread of each field that drives it and segment it (§3).\n"),
("## 2. central_conflict and units [F units] [J §6]\n",
 """## 2. Fields, central_conflict and units
### 2.1 The fields [shared §2–3]
What the story presents decides, not scientific realism: an impossible operation done to cure a patient is medicine, as a
dinosaur clone is genetics. The fields are equals; each is coded by the same rules.

| Field (id) | What belongs to it |
|---|---|
| `genetic` | genetic science or technology and its products, laboratory-made or weaponised germs, heredity acted on or tested; exactly the genetic actions of §5.4 |
| `reproductive` | bringing about a pregnancy or a birth by technical means: IVF, insemination, egg and sperm donation, frozen or exchanged embryos{{ARTIFICIAL_WOMBS}}; {{BY_TECHNIQUE}} |
| `medical` | {{MEDICAL}} |
| `medical_research` | {{MEDICAL_RESEARCH}} |
| `psychiatric` | a psychiatrist or a psychiatric institution assessing, treating or confining a person for their mind; brain surgery done to change the mind |
| `psychological` | a psychologist, a psychoanalyst without a medical role, a therapist or a counsellor assessing or treating a person's mind; an experiment on people's minds or behaviour |
| `mind_not_stated` | as the two above, when the story does not say which profession it is: never guess |
| `veterinary` | diagnosing, treating, operating on or putting down an animal as its carer |

| Rule | |
|---|---|
| several fields in one act | choosing an embryo by its genes: `genetic`, `reproductive`; giving a gene therapy: `genetic`, `medical`, developing one: `genetic`, `medical_research`; treating and studying: {{TREAT_OR_STUDY}}; cloning: `genetic` only, never `reproductive`, also when the story shows the pregnancy or an artificial womb; ordinary IVF: `reproductive` only (never also `medical`, although doctors do it); psychiatry and psychology are never also `medical` or `medical_research` |
| which field of the mind | a profession the story states decides, also in the cast list; else a psychiatric institution, shock, brain surgery or drugs for the mind: `psychiatric`; else "therapist" or "counsellor", or an experiment on the mind: `psychological`; else `mind_not_stated` |
| only a mention | an act of a field that is only a `mention` is coded only when S1 (b)–(e) admits it for a field that drives the story; it keeps its own field |
| not in any field | {{NOT_MEDICINE}}; autopsies and the work of police doctors (no living patient), unless done to understand a disease (`medical_research`); a psychologist who only helps the police catch someone, unless they also treat or experiment on someone; magic and prayer; making a being from corpses or raising the dead: not `medical`, unless the person is trying to cure a patient (assembling a being is `medical_research` when somebody experiments to do it, never `genetic` unless the story puts it in genetic terms, §5.4); impregnation by an alien or a supernatural being, unless a human doctor or laboratory uses the technique; surrogacy, medical or not: a contested social practice, not assisted reproduction (IVF or another technique that itself drives the story still counts when a surrogate also appears); a doctor's acts outside the work (a love affair, a murder with a gun). A murder by a false prescription is `medical`. A folk healer or a quack counts when the story presents the act as a treatment |
| an experiment on an animal | not `veterinary`: it takes the field it is done for, and `animal_experiment: yes` (§5.5) |
| `fields` | every field with an act in the story, with its `relevance`: `central` (the story is about it: without it there is no story) · `relevant` (a storyline, a recurring element or a turning point: without it part of the plot changes; so is at least a field whose act created the premise) · `mention` (a line, a scene, a background detail: noted, its thread not coded). A field **drives** the story when it is `central` or `relevant`; several may drive one story. In units, one record per unit. When your prompt gives the work's settled fields, use them, and write a doubt if the files contradict them; an act that belongs to a field they leave out (a parentage kept secret, with no `genetic`) takes the settled field its thread is on, trait `none` |
| `identification` | on the `genetic` record: `yes` only when the settled fields say so: identifying a person by DNA is then itself the genetic practice the story is about, and its acts are on the thread (S1 (a)). Else `no` |

### 2.2 central_conflict and units [F units] [J §6]
Below, a story is **on a field** when that field drives it.

"""),
("a series whose genetics is one continuing story: one arc;", "a series whose story on its fields is one continuing story: one arc;"),
("with no continuing genetic story (CSI)", "with no continuing story on a field (CSI)"),
("with **more than one genetic story**: each continuing arc (short label: `\"Egghead\"`) and each stand-alone genetic episode the dossier describes", "with **more than one story on a field**: each continuing arc (short label: `\"Egghead\"`) and each stand-alone episode on a field the dossier describes"),
("when a genetic act or claim drives its plot,", "when an act of a field, or a claim about it, drives its plot,"),
("each stand-alone monster episode with a genetic plot is its own.", "each stand-alone monster episode with a genetic plot is its own. A hospital series: a case that runs over several episodes is an arc; an episode built on one case is a storyline of its own [shared §3]."),
("in which genetics is only the background: no action passes S1, because nothing in it is made or altered by a genetic act and nothing ties its acts to a natural kind's genetics (S1 (b)).", "in which the fields are only the background: no action passes S1, because no act of a field moves it, nothing in it is made or altered by a genetic act and nothing ties its acts to a natural kind's genetics (S1 (b))."),
("## 3. The genetic thread and segmentation [2 §3]\n", "## 3. The thread and segmentation [2 §3]\nEach field that drives the story has its thread, followed by the same rules; one action can be on several.\n"),
("Code an action only if **(a)** it is genetic (§5.4); or **(b)** an agent", "Code an action only if **(a)** it is an act of a field that drives the story (§2.1; genetic: §5.4); or **(b)** an agent"),
("a lynching of a man born with a power is off unless it is); **(c)**", "a lynching of a man born with a power is off unless it is); or the being was conceived by assisted reproduction, and the act comes from that making (on that field's thread only). **A person who has been treated is not a product:** their later acts are on the thread only when they come from the treatment, its failure or what it did to them (a patient left without speech by an operation who attacks the surgeon: on; a cured patient's divorce: off) [shared §3]; **(c)**"),
("**(e)** in a pathogen work, the pathogen's spread and the acts that fight, exploit or lie about it.", "**(e)** in a pathogen work (a made germ on the `genetic` thread, a natural epidemic on the `medical` or `medical_research` one), the pathogen's spread and the acts that fight, exploit or lie about it."),
("a thriller that follows from one genetic act is not coded whole.", "a thriller that follows from one act of a field is not coded whole."),
("Every named scientist or clinician performing a genetic act is a participant", "Every named scientist or clinician performing an act of a field is a participant"),
("counting only unprotected actions. **Never drop:**", "counting only unprotected actions. In a hospital story with many patients, code the cases that drive the story and leave out the passing ones [shared §3]. **Never drop:**"),
("| S11 | Genetics only mentioned: only genetic actions, acts done because of a genetic status, and ends of beings with one; `coding_basis: minor`. |",
 "| S11 | No field drives the story, they are only mentioned: only the acts of the fields, acts done because of a genetic status, and ends of beings with one; `coding_basis: minor`. |"),
("(several) | `scientist` · `clinician` · `investigator`", "(several) | `scientist` · `clinician` (psychiatrists, psychologists, nurses and vets included) · `investigator`"),
("add `authority` |\n| `affiliation`", "add `authority` |\n| `profession` (several) | of a `clinician`, as the story presents them: `doctor` (someone the story shows treating patients: a scientist who makes beings or raises the dead is not one because of that) · `nurse_midwife` · `psychiatrist` · `psychologist` (psychoanalysts and counsellors without a medical role included) · `therapist_not_stated` (treats minds, the story does not say as which) · `vet` · `healer` (folk healer, quack) · `paramedic` · `student` · `other` (dentist, technician, impostor, staff not told apart); everyone else `not_applicable` [shared §2] |\n| `affiliation`"),
("· `medical_institution` ·", "· `medical_institution` (hospital, clinic, asylum, practice) ·"),
("`idea` (a claim about heredity: evil is inherited) ·", "`idea` (a claim about heredity: evil is inherited; or about what a field's practice can or may do: minds can be cured by force) ·"),
("(meddling with heredity is wrong, cannot be controlled) |", "(meddling with heredity, or with life and death, is wrong, cannot be controlled) · `practice` (a field's practice does what it claims, or may be used so) [shared §1] |"),
("`denies` = heredity may be mastered.", "`denies` = it may be mastered. `practice`: `asserts` = it works or is right; `denies` = it does not, or is wrong."),
("cured\n", "cured\n") if False else ("Name the act by the **change in the patient**;", "Every act takes its `field` (§5.4). Name the act by the **change in the patient**;"),
("(clone, engineer, IVF; a virus, vaccine or enzyme made in a lab) → `create`.", "(clone, engineer, IVF, insemination; a new being assembled from bodies; a virus, vaccine, enzyme or new drug made in a lab) → `create`."),
("better or safer → `care` (drug, vaccine, guarding, rescue from danger).", "better or safer → `care` (drug, vaccine, operation, therapy, nursing, birth attended, a dead person brought back as themselves, guarding, rescue from danger)."),
("held as an end (prison, quarantine, zoo) → `confine`;", "held as an end (prison, quarantine, asylum, zoo) → `confine`;"),
("| A7 | A genetic project, samples, records? |", "| A7 | A project, samples, records or an institution of a field? |"),
("| **declining** a test,", """| a treatment that harms | meant to better the patient, whatever it does → `care`, with the harm as its outcome (`unforeseen` or `foreseen`) and `success` against its purpose; done to punish, subdue or be rid of the person → `damage` or `confine`, though called a treatment [shared §5] |
| the illness itself | not an outcome of the treatment: an illness that kills despite proper care is a `damage` with agent `none` (or the germ; an inherited one stays with its `transmit`), field `none`, the `care` `failed`; so is a miscarriage, a complication nobody caused, or an illness that does not kill, when the story turns on it; a death after care is stopped is the illness's, unless the story blames someone [shared §5] |
| care for someone else's end | done to a patient to serve others (kept alive or woken to be questioned) → `use`; a clinician forced to treat → `care`, the one who forces as `instigator` |
| research | whenever learning is an aim, purpose `know`. An act that treats and studies: `care` if it would be done without the study, else `use`; both purposes, both fields |
| an assessment | an examination, a diagnosis, a judgement that someone is sane or insane → `discover` (a wrong one: `failed`); telling it → `reveal`; the commitment that follows → `confine` |
| talking therapy | one `care` for the course of treatment; a new action where it turns (a breakthrough that is a `reveal`, a breach of trust, an end) |
| putting down an animal | `damage`, purpose `relieve` when done for its sake (A3) |
| donating eggs or sperm, carrying a child for others | `use` of the donor or carrier, by whoever takes or commissions: a donor's is `reproductive`, a surrogate's `field: none` with technique_reproduction `surrogacy`; a conception by IVF or insemination is a `create`, its child `origin: assisted` |
| **declining** a test,"""),
("| forgoing children so as not to pass on a hereditary trait | `prevent`, `by_heredity: yes`, technique `none` (*Married in Name Only*); other reasons: not coded |",
 "| forgoing children so as not to pass on a hereditary trait | `prevent`, `by_heredity: yes`, technique `none` (*Married in Name Only*); other reasons: not coded. Contraception, sterilisation or an abortion by medical means: `prevent`, field `medical` (also `genetic` when `by_heredity`) |"),
("### 5.4 Genetic? technique, trait [2 §2.4–2.5]\n| Item | Rule |\n|---|---|\n",
 """### 5.4 Field, technique, trait [2 §2.4–2.5]
| Item | Rule |
|---|---|
| `field` (several) | the fields the act belongs to (§2.1), or `none`. An act belongs to a field when it does, orders, declines, ends, tells or hides the field's practice, whether or not that field drives the story. `genetic` exactly when the next rows make it a genetic action. `none` for an `argue` (the idea or practice it is about has its own `field`) and for acts on the thread by ordinary means (a rescue, a chase, a killing) [shared §4] |
"""),
("An abortion for social reasons is not genetic.", "An abortion for social reasons is not genetic (`medical`)."),
("Only a natural outbreak with no lab or weapons involvement is not genetic.", "Only a natural outbreak with no lab or weapons involvement is not genetic (`medical`)."),
("(explosives on incubators, bodies from corpses, a job refused by genotype)", "(explosives on incubators, a job refused by genotype)"),
("| `technique` (several) | the scripts' marker of a genetic action.", "| `technique` (several) | the genetic technique, and the scripts' marker of a genetic action."),
("is not genetic: `not_applicable` [R 2026-12-18]; what the child inherits stays a `transmit`. |",
 """is not genetic: `not_applicable`, field `reproductive` [R 2026-12-18]; what the child inherits stays a `transmit`. |
| `technique_reproduction` (several) | field `reproductive`: `ivf` · `insemination` · `donation` · `surrogacy` (only marks that a surrogate carries the child: written on any act that shows it, whatever its field, and never by itself a reason for `reproductive`) · `freezing` (freezing or storage) · `embryo_choice` · `artificial_womb` · `none` (of the field, no technique used: a secret kept, a clinic closed) · `not_stated`; other acts `not_applicable` [shared §4] |
| `technique_care` (several) | fields `medical`, `medical_research` and `veterinary`: `surgery` · `transplant` · `drug` · `vaccine` · `examination` (examination, test or laboratory work) · `nursing` (nursing or basic care, a birth attended) · `emergency` (stabilising someone alive) · `isolation` · `device` (implant or device) · `reanimation` (reviving a patient who has just died; or bringing to life, by experiment, a being made from bodies; raising the dead otherwise is not of the field) · `putting_down` · `other` · `none` (also a `reveal` or `conceal`) · `not_stated`; other acts `not_applicable` [shared §4] |
| `technique_mind` (several) | fields `psychiatric`, `psychological`, `mind_not_stated`: `talking_therapy` · `hypnosis` · `drug` · `shock` · `brain_surgery` · `confinement` · `assessment` · `experiment` · `other` · `none` · `not_stated`; other acts `not_applicable` [shared §4] |"""),
("(a taste test of the product) [new: notes F6] |\n",
 """(a taste test of the product) [new: notes F6]. In medicine it says only that the means is untested: a last attempt to save the patient is `experimental: yes` with field `medical` and no `know`; what makes research is `know` and the field `medical_research` |
| `animal_experiment` | `yes` when the act tries something on an animal, or uses one, and changes something to see what happens or tests a product, in whatever field; else `no` (watching or tagging it; using it only to produce something). Treating a sick animal is not one, unless an untested treatment is tried on it to learn from it [shared §2, §4] |
| `practice_status` | acts that carry out, order, decline or end a practice of a field: how established is the practice **in the story's world, when the act is done**? `established` (ordinary practitioners do it as a matter of course) · `new` (known, but recent, rare or still being tried) · `unheard_of` (nobody is known to have done it before, or people did not think it possible) · `not_stated`. Judge it from the story, not from the technique's real history, and apart from three neighbours: whether it is legal or secret (`regime`), whether it is an untested treatment tried on a patient (`experimental`), whether it is realistic (`realism`). Victor Frankenstein's creature: `unheard_of`; a routine appendix operation: `established`; ordinary abortions done in secret where they are banned: `established`. `reveal`, `conceal`, `argue`, `transmit`, acts with no human agent and acts of no field: `not_applicable`, and so are an inquiry, an exclusion or an attack by someone who is no scientist or clinician, which carry out no practice. Judge the technique, not its misuse; an unnamed person is a human agent [shared §4] |
"""),
("the person tested, also by a covert DNA test), in genetic actions, `use`,", "the person tested, also by a covert DNA test), in acts of a field, `use`,"),
("(an owner experimenting on its animals: `no_one`), except a parent acting for its own child's benefit.", "(an owner experimenting on its animals: `no_one`), except a parent acting for its own child's benefit. An owner who agrees to a vet treating their animal is its `proxy`."),
("`not_stated` when not said (not counted as missing) |", "`not_stated` when not said (not counted as missing). An act declined: `not_applicable` when the patient or donor declines; when someone else does, the consent the patient (or guardian) had given to it |"),
("(a failed killing has no `life` outcome;", "(a failed killing has no `life` outcome; a death from the illness is not an outcome of the treatment that failed to stop it;"),
("year, type, country, genre, scope, prominence", "year, type, country, genre, scope, prominence") if False else ("| Facet | Values and key |\n|---|---|\n| `based_on_real_events`", "`regime`, `access` and `realism` take one value; when several fields drive the story, one per field [shared §1].\n\n| Facet | Values and key |\n|---|---|\n| `based_on_real_events`"),
("| `regime` | the genetic intervention the story turns on (tests included):", "| `regime` | the field's intervention the story turns on (tests included):"),
("| `realism` | the central genetic act by today's science:", "| `realism` | the field's central act by today's science:"),
("| `social_axis` (several) | the distinction the story ties to heredity:", "| `social_axis` (several) | the distinction the story ties to heredity, or to who is treated and how:"),
("no intervention ordinary people meet → `not_applicable`", "no intervention ordinary people meet → `not_applicable`. It describes the society, not one act or crime. Ordinary medical care: `universal`, unless the story makes who gets it an issue (`unequal`)"),
("misses something important for the genetics", "misses something important for the fields that drive the story"),
("| genetic action | act `create`, `transmit`, `modify`;", "| genetic action | act `create` (drugs, ordinary medicine and ordinary IVF apart: next rows; a being assembled from bodies is not one either, technique `not_applicable`, unless the story puts it in genetic terms: made by experiment, its field is `medical_research`, never `medical` because of that, and the acts that come from its making are on the thread as those of a genetic product are, S1 b), `transmit`, `modify`;"),
])
