# Feedback: enrich-b17-c1 (tt0123816, Earth: Final Conflict)

44 episode dossiers and the series file. About 10 minutes for the title (07:40 to 07:50), with six helper agents (forks) working at the same time for the episode dossiers. I ran a script over all their quotes and labels, and read about ten dossiers in full or in large part; the rest I checked only by script and by their reports.

## What was unclear or did not fit

- **The cache may hold the wrong file although the corpus has the right one.** `subtitle_corpus.py get` extracts the largest file per id. For this series that is often the wrong episode: 12 of the 22 season 1 files are season 5 episodes. The brief does not say what to do. I read the other files under the same id straight from the corpus zip (`scratch/versions.py`; list in `scratch/versions.txt`; matching texts in `scratch/e/<season.episode>.txt`). An option in `get` to list or choose versions would help.
- "Do not run `opensubtitles.py verify`: the session applies the verdicts": the verdicts here concern the OPUS cache, which verdicts by file name alone do not fix. The table below is what is needed.
- The guide of about 25 quoted lines per episode is slightly exceeded in some dossiers (3.6, 3.7 and 5.20, among others).
- The rule on "genetic beings merely present" is hard to apply to season 5, where making hybrids is the plot but genes are often not named. We counted a joining shown or a claim about hybrid DNA; not hybrids as guards or enemies.

## Cache files that hold another episode

| Id | Episode | Cache file holds | Matching OPUS file |
|---|---|---|---|
| tt0568650 | 1.1 Decision | 5.1 | 1952011540.xml |
| tt0568736 | 1.2 Truth | 5.2 | 1952011547.xml |
| tt0568638 | 1.4 Avatar | 5.4 | 1952011551.xml |
| tt0568665 | 1.6 Float Like a Butterfly | 5.6 | 1953634844.xml |
| tt0568684 | 1.10 Live Free or Die | 5.10 | 1953599211.xml |
| tt0568702 | 1.12 Sandoval's Run | 5.12 | 1954209985.xml |
| tt0568674 | 1.15 If You Could Read My Mind | 5.15 | 1953686535.xml |
| tt0568730 | 1.16 Wrath of Achilles | 5.16 | 1953692117.xml |
| tt0568733 | 1.19 Through the Looking Glass | 5.19 | 1953758514.xml |
| tt0568676 | 1.20 Infection | 5.20 | 1953812410.xml |
| tt0568654 | 1.21 Destruction | 5.21 | 1953722687.xml |
| tt0568722 | 1.22 The Joining | 5.22 | 1953694596.xml |
| tt0568640 | 2.9 Between Heaven and Hell | 2.10 Isabel | 1954783103.xml |
| tt0568658 | 3.3 Emancipation | 3.4 Déjà Vu | 1954445327.xml (filed under tt0568657) |
| tt0568657 | 3.4 Déjà Vu | 3.3 Emancipation | 1954375563.xml (filed under tt0568658) |
| tt0568707 | 4.3 Sins of the Father | 4.2 First Breath (a better transcript) | 1955055322.xml |
| tt0568659 | 5.9 Entombed | 5.8 Boone's Assassin | 1953350466.xml |

## Sources that were thin

- Fandom episode pages are full only up to about 1.11; later ones are stubs. TV Tropes answers 403. The York guide covers season 1; its pages for seasons 2 and 3 could not be fetched. For seasons 2 to 5 the plots rest on unlabelled subtitles and the Wikipedia list.
- Episodes with no hits for genetic terms were not read. "In Memory" (3.9) was only searched, and "The Fields" (3.18) read in part.

## Questions for the curator

Dossiers written, but in doubt:
- **1.7 Resurrection**: leaked documents show human bioengineering experiments; the word "genetic" comes only from the guides.
- **1.9 Scorpions Dream** and **3.3 Emancipation**: aliens bred and "bioengineered" into weapons; are the skrills genetic?
- **1.15 If You Could Read My Mind**: a poison matched to the victim's DNA; two scenes.
- **2.13 Second Chances**: rejuvenation of the elderly; genes only in the description of the procedure.
- **2.21 Message in a Bottle**: a probe copies Augur from a skin cell; one scene.
- **3.2 The Vanished**: Sandoval changes Lili's biology; only Wikipedia says DNA. Kept as the start of the hybrid child arc.
- **3.8 Pad'ar**: athletes turn out to be manufactured bodies with one DNA sequence.
- **4.21 Dark Horizons**: implants reprogrammed to kill Taelons; one scene and one question about Sandoval's cloned children. Kept as the end of that arc.
- **4.22 Point of No Return**: two species merge back into their ancestor, with no mention of genes. Kept as the end of that arc.
- **5.8 Boone's Assassin** and **5.11 Death Suite**: Zo'or revived in an Atavus body; a spa that hides a hybrid chamber. Genes are hardly named.
- **5.14 Art of War**: a Taelon says that hybrids must fail; the autopsy plot is not genetic.
- **5.16 Deportation** and **5.17 Honor and Duty**: hybrids interned after DNA scans; the ship finds Atavan DNA in Zo'or. Little genetics in the scenes.
- **5.18 Bad Genes**: Renee protects Howlyn's young son; genetics in the title and in samples for a cure.

No dossier, but in doubt:
- **1.20 Infection**: an alien microbe is made into a weapon; the cure is antibodies. Genes never named.
- **2.12 One Man's Castle**: minds moved into manufactured bodies.
- **3.10 The Cloister**: nuns joined with Taelons are pregnant; Zo'or is sterile.
- **3.18 The Fields**: the Taelons' food is made from people; one line on a "human component in the genetic makeup".
- **4.13 Dark Matter**: Ha'gel makes Liam human; it prepares "Epiphany", where his third DNA strand is lost.
- **5.10 Legacy**: closing joke about a monk as the source of the human genome.
- **5.22 Final Conflict**: end of the season's plot; hybrids mentioned only, so the hybrid arc's last dossier is 5.21.
