# Feedback, facts-b06-c1

## (a) Rules that were unclear
- **One act that both changes a person and starts a new being** (Severed Ties, "he injects himself and regenerates a new arm ... the arm develops a life of its own and detaches"; Carnosaur, "This virus kills men and impregnates women with dinosaur embryos"). `product` exists only on `create`/`transmit`, so I coded a `modify` and a `create` for one injection or infection. S4 covers only the making of a germ or being made in preparation for another act.
- **A trial of a genetic treatment that heals its subject with their own genes** (Severed Ties, Stripes's leg). §5.2 gives `use` plus a `modify` "when the experiment changes the subjects' genes"; whether melding the donor's own genes into tissue is such a change is not decided.
- **Theft of engineered cells or germs** (Biollante, the Godzilla cells and the bacteria; Beavis and Butt-Head, the X-5 unit). I coded `use`, technique `none`, taking it as genetic material taken; the sheet speaks of "taking DNA or genetic material for its genes", which fits the cells better than a stolen weapon.
- **`coding_basis: minor` against a made pathogen as MacGuffin** (Beavis and Butt-Head, "No virus is ever released"). By §5.4 its making is genetic, but the story does not treat it as genetics. S11 and S1 (e) pull in opposite directions.
- **Conserving cells and animals of lost species** (The Double, "conserve living cells"). Care of a genetic stock, with no genetic method: coded `care`, technique `none`.
- **`access` for an attack with an engineered virus** (Carnosaur). "Done to people who cannot refuse it" fits, but the listed cases are institutions.

## (b) Values needed that the lists did not have
- No act for handing a germ or sample back, or recovering it (Beavis and Butt-Head, "he hands it to Flemming"): coded `confine`, purpose `contain`.
- No act for blackmail or threat (Biollante, Bio-Major and the Diet): kept only as the purpose evidence of the `free` that follows.
- No entry was added to `proposals`, because each case occurs once or twice.

## (c) Most important places where the sheet did not decide, ranked
1. Severed Ties and Carnosaur: splitting one act into `modify` and `create` (doubts on actions 5 and 6; 6, 7 and 8).
2. Beavis and Butt-Head: `complete` or `minor`.
3. Biollante: agency of a creature that may hold a dead woman's mind (`instinctive` chosen).
4. Carnosaur: whether Tiptree infected herself on purpose (agency `contested`, which leaves her purpose empty).
5. The Double: two ideas marked as built to test, one voiced (cloning is dangerous) and one carried by the plot (the double is the opposite).
6. Number of actions in Biollante (29) and Carnosaur (28): well over the target of about 15; most are protected.

## (d) Units too thin to code
None: no work of this set is coded in units.

## (e) Minutes per work (clock time, rounded)
| Work | Minutes |
|---|---|
| tt0097444 Godzilla vs. Biollante | 2.5 (with the reading of the sheet) |
| tt0101368 Severed Ties | 1.5 |
| tt0106521 Carnosaur | 1.5 |
| tt2226196 The Double | 1 |
| tt0115641 Beavis and Butt-Head Do America | 0.5 |

Evidence check: every `evidence`, `evidence_extra`, relation, participant and amendment quote was compared with the dossier and enrichment (`scratch/quotes.py`; markup, source labels and quotation marks ignored).
