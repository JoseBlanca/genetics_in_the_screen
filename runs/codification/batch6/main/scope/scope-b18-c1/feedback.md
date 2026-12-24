# Feedback, scope-b18-c1

## Unclear rules

- **Relevance of a long series** (tt0123816). "Central when its genetic being or project is present
  throughout" does not say how to weigh a hybrid lead whose nature matters in only some episodes
  (Liam, seasons 2-5), or a run of different genetic projects one after another. I read both as
  "present throughout" and chose `central`.
- **Eugenics against hybrids or carriers who were made, not born** (tt0123816, *Subversion*,
  tt0568712: "They'd rather exterminate the hybrids completely"). The rule speaks of a heritable
  trait and of culling carriers; it does not say whether people altered by a process count. I did
  not rely on it.
- **Forensics for a series**: one episode out of 110 has it as its plot (*Crackdown*). The rule does
  not say whether one episode is enough for the series. I added it.

## Dossier

Enough to decide. No enrichment file exists. Among the episodes, only *Crackdown* has a dossier.

- *First Breath* (tt0568663) has its own dialogue file, in poor English; the file under *Sins of the
  Father* (tt0568707) is a better transcript of the same episode, as the dossier says.

## Dialogue stored under the wrong episode

Comparing the files of all 110 episodes (`scratch/duplicates.py`), these pairs hold the same
dialogue. Season 1 files with season 5 dialogue:

- 1.1 tt0568650 = 5.1 tt0568737
- 1.2 tt0568736 = 5.2 tt0568695
- 1.4 tt0568638 = 5.4 tt0568711
- 1.6 tt0568665 = 5.6 tt0568714
- 1.10 tt0568684 = 5.10 tt0568682
- 1.12 tt0568702 = 5.12 tt0568636
- 1.15 tt0568674 = 5.15 tt0568667
- 1.16 tt0568730 = 5.16 tt0568653
- 1.19 tt0568733 = 5.19 tt0568712
- 1.20 tt0568676 = 5.20 tt0568709
- 1.21 tt0568654 = 5.21 tt0568723
- 1.22 tt0568722 = 5.22 tt0568662

In each, the content belongs to season 5 (hybrids, Renee Palmer), so the season 1 episodes have no
dialogue of their own and must not be coded from these files.

Other pairs:

- 2.9 tt0568640 (*Between Heaven and Hell*) = 2.10 tt0568678 (*Isabel*): the dialogue is about Isabel,
  so the Taelon-DNA serum story could not be checked and rests on the dossier.
- 5.8 tt0568643 (*Boone's Assassin*) = 5.9 tt0568659 (*Entombed*): not determined which one it is.

## Time

tt0123816: about 2 minutes (clock 07:21:20 after reading the sheet and dossier, 07:23:03 at the end).
