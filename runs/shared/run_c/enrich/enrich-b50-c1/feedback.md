# Feedback: enrich-b50-c1

## Unclear in the brief, or did not fit

- **Daily serials.** The brief says that a daily serial gets no chapter dossiers. Temporarily Dead is a daily series (Sunday or Monday to Thursday, 77 episodes), and a review quoted by the Hebrew Wikipedia calls it a telenovela, but the prompt asks for its episodes. I wrote episode dossiers.
- **Cloning and IVF.** "Cloning is genetic only" leaves open the case of cloned embryos implanted by IVF in fertility patients. I counted as reproductive the IVF at the clinic, the sperm donations and the choice and deception of the patients, and as genetic the clones, their DNA and their explanation. Episodes with only the second have no dossier.
- **Arcs in every episode.** The Lottery is one arc over ten episodes; three of them (S1E6–S1E8) have the embryos only as the prize. The brief asks for a dossier where an act or claim of the field drives a scene, plus the first and last. I wrote those three because the existing series file already lists them, and say in each how little there is.
- **Older format.** The Lottery's four existing episode dossiers and its series file were genetics-only. I kept their text, renamed the headings, and added the field labels, the reproductive paragraphs and lines, and "How usual or new".
- **Quotes.** The Lottery's series file now has more than 25 quoted lines, over ten episodes.

## Sources too thin

- **Ramzor**: seasons 2 to 4 have no dialogue in the corpus and only short summaries. Its one reproductive episode has full dialogue.
- **Temporarily Dead**: episode summaries of one or two lines. The dossiers rest on the dialogue, a rough translation without speaker labels, so some speakers are inferred from the scene.

## Checks

- Every quotation marked as dialogue was compared by a script (`scratch/check_quotes.py`) with the cached text; those not found there are from reviews, recaps or the old dossiers, and are cited to them. The script does not check speakers or paraphrase.
- Read in full: Funeral Clown, the ten episodes of The Lottery, and the thirteen of Temporarily Dead with a dossier, plus S1E15, S2E11, S2E16 and S2E25. The others were searched by words only.
- Not run: the project's validator and tests (no entries or project code were changed).

## Minutes per title

Not timed per title: the three were worked on together. From the first command (19:37) to the last file (about 19:54), some 17 minutes in all, about 5 per title.

## Questions for the curator

- **The Lottery S1E6 "Sleep Deprived"** (tt3543446): the finalists are tested to choose who will carry the embryos; the scientists trace the virus. No act of assisted reproduction. Keep as reproductive?
- **The Lottery S1E7 "St. Michael"** (tt3543472): interviews and a rigged exam of the finalists; James is shot over Kessler's logs. Embryos only in the background. Keep?
- **The Lottery S1E8 "Truth Be Told"** (tt3543464): Angela dies of an overdose; Kessler's notes; the MayTwos want the embryos. No act of the field. Keep?
- **Temporarily Dead S2E11** (tt9398938): Dana finds that the foetuses of the two IVF patients have the same genome. Genetic only? No dossier written.
- **Temporarily Dead S2E16** (tt9398958): Caroline has disappeared; Dana supposes that the IVF sets off an immune reaction to the clone. No dossier written.
- **Temporarily Dead S2E17** (tt9398966): the amniotic fluid shows whose clone it may be. Genetic only? No dossier written.
- **Temporarily Dead S2E25** (tt9399000): Lotz's letter claims the cloned foetuses; Aliza says that the visits to the clinics made her want a family. A mention for me.
- **Temporarily Dead S1E15** (tt9398826): a woman pregnant after four years of fertility treatments is persuaded to abort because of kidney failure. I took it as medical, with the treatments as background.
- **Temporarily Dead S2E39** (tt9399038): written as the last of the arc; it has the birth, and no technique of the field.
- **Ramzor S3E5 "Genetic Counseling"** (tt1996986): a couple goes from one genetic test to another at a private company. Outside this prompt, but it looks like a genetic story with no dossier.
- **Temporarily Dead as a daily series**: should it be coded from its series file alone?
