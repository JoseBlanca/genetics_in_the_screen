# Feedback: enrich-b24-c1

One title: tt0760437, Ben 10 (2005). 17 episode dossiers, 1 series file, 23 pages fetched.

## Unclear in the brief, or did not fit

- **The premise is genetic, the scenes mostly are not.** The hero changes form in almost every episode by a device that holds alien DNA. I did not count a transformation as a genetic scene; I looked for episodes where DNA, mutation or cloning is stated or drives the plot.
- **Energy or DNA.** Kevin's change is told as absorbed energy in S1E7 and S2E3, and as merged DNA only in S2E13. The brief does not say what to do when a genetic reading comes later in the arc. I gave the earlier episodes dossiers as parts of the arc and said so in them.
- **A film in three parts.** The three parts of "Secret of the Omnitrix" have separate ids but one wiki page. The page is saved once, under tt1159741, and parts 2 and 3 cite it there.
- **Wiki pages on characters** mix this series with later ones that change the facts. I used only what they tie to this series.

## Dialogue files under the wrong id (cache/opus/texts)

- tt1119844 (Ready to Rumble) holds "Secret of the Omnitrix, Part 2" (tt1159742).
- tt1127383 (Ken 10) holds "Secret of the Omnitrix, Part 3" (tt17544392).
- tt1145489 (Negative 10, Part 1) holds "Ben 4 Good Buddy" (tt1139162).
- tt1093927 (Big Fat Alien Wedding) holds an episode of another Ben 10 series.
- `works/sources/tt0760437/dialogue/opus_en.txt` is S1E1 only, though it stands as the series' dialogue.

The files of episodes without a dossier were searched for genetic terms, but most were not checked against their titles, so other wrong ids are possible.

## Sources too thin

- "Ken 10" (tt1127383): no dialogue; it rests on the fan wiki and Wikipedia's summary, which disagree on who imprisons Kevin.
- No reviews or statements by the makers on the genetics were looked for beyond the pages listed.

## Checks

A script (`scratch/check_quotes.py`) looked for every quoted line labelled as dialogue in its file; all were found. The strings it still lists are titles, wiki quotations and quotations of the dossier. It does not check who speaks: most files have no speaker labels, and attributions rest on the scene and the wiki's plot.

## Minutes per title

tt0760437: about 10 minutes by the clock, from the time noted in `scratch/start.txt` to this file.

## Questions for the curator

Doubtful episodes that have a dossier:

- **S1E5 "Hunted" (tt0803905).** Bounty hunters chase Ben for the Omnitrix; one of them, Tetrax, tells him that it binds alien DNA to his own. One genetic exchange. Keep?
- **S1E13 "Secrets" (tt0803910).** Vilgax captures Ben and finds that the device has merged with his DNA. One genetic line. Keep?
- **S1E7 "Kevin 11" (tt0803906) and S2E3 "Framed" (tt0826281).** A boy absorbs the power of Ben's aliens and becomes a mixture of them; both episodes speak of energy, not DNA. Keep as parts of the arc?
- **S4E7 "Ken 10" (tt1127383).** Kevin's son, who has a mutant form like his father's, frees him and then turns against him. No source says that the power is inherited. Keep?
- **S4E12 and S4E13 (tt1159742, tt17544392).** The search by DNA signature leads to the creator's assistant; the creator then stops the device from exploding. Part 2 has one genetic exchange and Part 3 none. Keep as parts of the arc?

Doubtful episodes left without a dossier:

- **S3E11 "The Return" (tt1003814).** An alien posing as a NASA scientist revives Ghostfreak by machine and launches the mutagenic mineral into space; no genetic claim. It is told in the dossier of S3E12.
- **S4E4 "Big Fat Alien Wedding" (tt1093927).** A relative of Max's marries an alien against the wishes of the bride's parents. Nothing genetic in the summary, but its dialogue is missing.
