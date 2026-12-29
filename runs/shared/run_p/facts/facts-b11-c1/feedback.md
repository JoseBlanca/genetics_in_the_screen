# Feedback, facts-b11-c1

## (a) Rules that were unclear

- **Settled fields against the dossier** (§2.1). tt0421672 *Biotheraphy*: `nature_study` (central) is settled, but the
  dossier and the enrichment put GT medicine in `medical_research` and say of nature "the predicted effects on
  plankton and the oceans are stated, not studied on screen". Developing and testing GT was coded `nature_study`.
- **Knowledge that cannot be named** (§2.1, `nature_practice`). tt0386651 *Mountain Patrol*: the patrol tracks and
  catches poachers; the knowledge of nature it uses is hardly named ("near the antelope breeding grounds"). The
  settled field says that it counts. tt0487191 *Elfie*: "Elfie frees the caged dolphins" is under nature practice in
  the dossier, but falls under "saving an animal out of affection": coded `none`.
- **An act done in ignorance of nature** (§2.1). tt0342735 *Manderlay*: "the felled trees had been the windbreak".
  Is an act that goes wrong for lack of knowledge a practice of nature? Coded `nature_practice` as forestry.
- **An unforeseen harm carried by a natural process** (S4, S5 and §5.7). *Manderlay*, "A dust storm destroys the
  crop": the harm is an outcome of the felling and also the storm's own `damage`; coded on both, as in the
  *Jurassic Park* example, so it counts twice.
- **`practice_status` when the technique is ordinary but its object is not** (§5.5). *Manderlay*, felling the Old
  Lady's Garden; tt0460592 *Udayon*, farming among rocks: both `unheard_of`, `established` also defensible.
- **`halt` with an unknown agent.** *Mountain Patrol*, "the patrol was disbanded": the sheet asks for
  `practice_status` on it ("an unnamed person is a human agent"), and the validator warns that it should be
  `not_applicable`. I followed the sheet and left the warning.
- **A plan never carried out that is the reason for a settled `mention`.** *Biotheraphy*: the killer wants GT to make
  "all the creatures of the ocean extinct". Not coded as an act, so `nature_practice` stands only on a `reveal`.

## (b) Values needed that the lists did not have

- `purpose`: making amends (*Udayon*, Kunju gives the keys to his sister; coded `reward`).
- `act`: an act for selling a thing (*Mountain Patrol*, the seized pelts; coded `use` of a thing).
- `profession`: a researcher whose science is not told (*Biotheraphy*; coded `not_stated`).

## (c) Where the sheet did not decide, ranked

1. *Biotheraphy*: which acts belong to the settled `nature_study`, and whether Hirose's caution over the plankton
   makes `defends_nature: yes`.
2. *Elfie*: who sends the waves that disturb the dolphins, and whether it is `damage` or `free`. No sentence says
   that the sea people sent them.
3. *Udayon*: how much of the dispute over the forged will is on the farming thread. Coded for the ends of stories.
4. *Manderlay*: whether the work tests an idea (people's fixed types, "inherited behavior patterns"). None listed.
5. *Mountain Patrol*: the hopeless wound, a `discover` or a `care` declined.

One sentence I could not correct: the `central_conflict` of *Elfie* says "her nation" of Charisma, whose sex the
dossier does not state (coded `not_stated`). It was left because these sentences are never revised.

## (d) Units too thin to code

None: no work is a series.

## (e) Minutes per work

The works overlapped (the files of one were read while another was being written), so these are approximate shares of
about 10 minutes of clock time in all: *Manderlay* 3 (one write was refused and redone), *Mountain Patrol* 2,
*Biotheraphy* 2, *Udayon* 1.5, *Elfie* 1.5.
