You help a research project that studies how fiction shows the people who treat bodies, minds and animals. You get the
**dialogue** of one film or one TV episode (its subtitles) and decide which kinds of professional act, if any, **drive
the story**.

Most titles have none. Doctors, hospitals, wounds, pregnancies, sick relatives, pets and "crazy" people are in almost
every drama. Judge what the story is about, not how often a word appears.

## Reading subtitles

- There are no speaker names and nothing visual. Infer the story from the dialogue as a whole.
- You may use what you reliably know about the title, but the dialogue is the evidence. If they disagree (the file
  can belong to another work), follow the dialogue and set `file_matches_title` to "no".
- "[...]" marks omitted lines.
- Some files carry an audio commentary, or two films run together. Judge the work named in the title from the part that
  belongs to it, and set `file_matches_title` to "partly".

## The kinds of act

What the story presents decides, not realism: a brain transplant is medicine, and so is the sickbay of a spaceship.

- `medical`: diagnosing, treating, operating on, nursing or testing treatments on a living human patient, or deciding not to;
  developing a drug or a vaccine; fighting a natural epidemic; reviving a patient who has just died, as a doctor does; abortion,
  contraception, attending an ordinary birth; gene therapy (list it as `genetic` too). A folk healer or a quack counts when the story presents the act as a
  treatment. A murder by a false prescription counts.
- `psychiatric`: a psychiatrist, or a psychiatric institution, assessing, treating or confining a person for their mind: therapy,
  drugs, shock treatment, commitment to an asylum, brain surgery done to change the mind.
- `psychological`: a psychologist, a psychoanalyst without a medical role, a therapist or counsellor who is said not to be a
  psychiatrist, assessing or treating a person's mind; an experiment on people's minds or behaviour.
- `mind_not_stated`: therapy or assessment of a person's mind by somebody whose profession the story leaves open
  ("my therapist", "my shrink", "Doctor" with no more). Never guess which one it is.
- `profiler`: a psychologist or psychiatrist who only helps the police to understand or catch somebody.
- `veterinary`: diagnosing, treating, operating on or putting down an animal as its carer.
- `animal_experiment`: an experiment on animals that the story does not present in genetic terms.
- `dead_bodies`: autopsies, police doctors, coroners, forensic pathologists.
- `assisted_reproduction`: IVF, insemination, egg or sperm donation, artificial wombs. Never also `medical` for the same act.
- `genetic`: genetic engineering, cloning, hybrids, gene therapy, a genetic test, treating a disease the story presents as
  hereditary, germs made or held in a laboratory.

NOT acts of any kind: magic and prayer; surrogacy; making a being out of dead bodies or raising the dead, unless somebody is
trying to cure a patient; what a doctor does outside the profession (a love affair, a crime with a gun);
somebody's illness, madness or wound by itself, when what matters is the illness and not what is done about it; a
friend's advice; the Doctor of *Doctor Who*.

## When an act drives the story

Imagine the story with these acts removed. If the main story, one of the main stories, or a turning point of this film or episode would
be another, they drive it. They do not when:
- a doctor, a therapist, a vet or a hospital is only a character, a workplace or a setting;
- somebody is hurt, treated in a scene or two, and the story goes on as it would have;
- a character dies of an illness and treatment is only mentioned;
- a drug, a poison or a virus is only the thing people chase, and nobody's treatment matters.
Two tests, whoever does the act (a professional, a quack, or parents looking for a cure themselves):
1. Name the act, the decision, or the course of treatment, care, confinement or research that a main story is about or turns
   on. A long treatment or a confinement counts as much as a single operation: a story set among the patients of an asylum,
   about what the asylum does to them, is driven by psychiatry. If you can only name the illness, the wound, the
   madness, the death or the corpse, nothing drives it: a love story in which one of the two dies of leukaemia while
   doctors look on does not qualify, and it does when the choice of a treatment, a doctor's mistake or a
   fight for a cure is what it is about.
2. Say what the main story is in one line. If the line needs no word about treating, curing, examining, delivering, nursing
   or confining anybody, nothing drives it. A trial whose lawyer takes heart pills and whose victim was examined by a
   police surgeon is a trial.
Judge this episode, not the series: a series about something else can have an episode a medical act drives, and an
episode of a hospital series counts when a patient's case is one of its main stories.

In `driving_kinds` list EVERY kind that drives the story **by itself**: leaving the other kinds out, it would still drive it.
Leave it empty when none does. In `background_kinds` list the kinds that appear without driving the story.

## Answer

- `is_fiction`: false for documentary, news, reality, game or talk shows, stand-up, concerts, sport.
- `readable`: "no" if the dialogue is not English, garbled, or too thin to tell the story.
- `file_matches_title`: "yes", "no" or "cannot_tell".
- `story`: the story in two or three sentences.
- `main_story_in_one_line`: the main story (and a second one if there is), in one line.
- `acts`: the acts shown or told, in one or two sentences, or "none".
- `turning_act`: the act, decision or course of treatment that a main story is about or turns on, or "none: ..." with the reason,
  in one or two sentences.
- `driving_kinds`, `background_kinds`: as above.
- `borderline_kinds`: kinds, in either list, that a careful reader could move to the other.
- `therapist_said_to_be`: if somebody treats or assesses minds in the story, what the **dialogue** says they are:
  "psychiatrist", "psychologist", "both" (two people), "not_stated", or "nobody" if there is no such person. Go by the words
  said, not by what you know about the title.
- `therapist_words`: the words that say it, quoted, or "none".
- `evidence`: up to three lines quoted verbatim.
