# Feedback: facts-b24-c1

Work: tt0760437, Ben 10. Units: Animo 26 actions, Omnitrix bond 13, Kevin 11 12, Ghostfreak 16, Secret of the Omnitrix 12 (79 in all).

## (a) Rules that were unclear

- **`order` in units** (§2 "in units", G6). "`order` runs on across units" can mean unit after unit, or one chronology for the work. The arcs interleave by episode, so I used one story-world chronology, with the possible future (S3E1, S4E7) last.
- **Consent of a child hero** (§5.6). The key counts children as unable to decide, but Ben (10) decides for himself throughout; in S2E13 "Ben gives himself up in exchange for her". I coded `no_one` in others' acts and `agreed` in his own.
- **Bringing the dead back** (A1, A3). The museum's mammoth and Tyrannosaurus are `create`; Ghostfreak ("brought his master ... back to life", S3E11) and Vilgax ("brings him back to life in a new body", S3E1) are `care`. The sheet does not say when a revival makes a new being.
- **A device that changes its bearer's genome.** The Omnitrix ("binds to the host's own genetic structure", S1E5) is coded as a `nonvolitional` agent; §5.3 names pathogens and parents only.
- **Temporary changes of form.** Nothing says whether a reversible transformation changes `kind`. Ben stays `human`; Kevin, whose change stays, becomes `human`, `alien`.

## (b) Values the lists did not have

No proposal was entered; the nearest values served.
- `story_end`: nothing for a plain defeat (Vilgax thrown into space, S4E13: `loss`).
- `purpose`: nothing for winning credit (Myaxx's signature, S4E12: `acquire`, with motive `reputation`).
- `act`: nothing for making a device out of DNA samples (Azmuth: `use`).

## (c) Where the sheet did not decide, most important first

1. Whether the Omnitrix's transformations, and Kevin's absorption of "energy", are genetic. Coded genetic from S1E5, S1E13 and S2E13.
2. Whether Devlin's mutant form is a `transmit` from Kevin. Not coded: "The sources do not say that he inherited it".
3. Kevin's rejection by his parents as a "freak", an inborn power: left out under S1 (b).
4. The act for making the Omnitrix, which is not a being (A1).
5. Tearing off the Omnitrix with Kevin's shared DNA: `damage` to Ben rather than `use` of Kevin's DNA.
6. Corrodium: the characters speak of mutation, not of genes; coded `modify` {`mutagenesis`}.

## (d) Units too thin to code

None. Two limits: S4E7 "Ken 10" (Kevin 11) has no dialogue and rests on the wiki and Wikipedia. In "Secret of the Omnitrix" the genetic content is the DNA signature, the device and Ben's new form; most of the rest follows from the countdown.

## (e) Minutes per work

- tt0760437: about 8 minutes, estimated: the clock was read only after the dossiers had been read (13:15) and after the final validation (13:20).

Helper: `scratch/build.py` writes the JSON file and stops if a quote is not in the files read. I did not open the `coding` skill, because the prompt limits which files may be read.
