# Feedback: enrich-b11-c1

Titles: tt3376556 El Árbol de Gabriel, tt3514324 Scorpion, tt3830828 Temporarily Dead. Each is one story of a series; for each, a dossier and an enrichment were written. No episode dossiers. No page was fetched: the sources saved for the older evidence were enough.

## What was unclear or did not fit

- **Medical research and "bringing back a soul"** (tt3830828). The pregnant women are put in clinical death during the IVF so that a dead man's soul enters the clone. The characters call it an experiment on them; the brief leaves "raising the dead for any end but curing a patient" out of every field. I listed the row as `medical_research` and marked the doubt under Uncertainties.
- **Labels.** The brief gives `[<episode_id> enrich_1]` and `[dialogue: <episode_id>]` for series files; a story of a series needs them too, and I used them.
- **Year.** Both Scorpion and Temporarily Dead are listed as 2017. For Scorpion it is the year when season 4 began; the treatments were shown from February to April 2018. For Temporarily Dead it is the year of season 2.

## Problems in the data

- `cache/opus/texts/tt3514324.txt.gz`, filed under Scorpion's series id, is episode 3.1, "Civil War". It does not match this story.
- `runs/shared/run_c/dossiers/episodes/tt9398918.md` (2.8) says that the unnamed woman of 45 "is probably Caroline Bard". The dialogue points rather to Haya Meiri: a lung disease in 2.8 and in her file in 2.12, and in 2.9 she had come the day before. I left her unnamed and changed nothing there.
- Scorpion's story file does not give the id of 4.21, which has a turn of the story (the failure and "trying again in a few months"): it is tt8184264. Nor those of 4.5 (tt7288202), 4.8 (tt7452640), 4.9 (tt7514104), 4.10 (tt7514054), 4.13 (tt7599994), 4.14 (tt7764894) and 4.15 (tt7765352).

## Not read in full

- Scorpion: 4.16, 4.18 and 4.22 read in full; the other twelve episodes searched by fertility words with context.
- Temporarily Dead: 17 episodes read in full (2.3, 2.4, 2.6, 2.8-2.17, 2.19, 2.24, 2.25, 2.39); seven searched by words (2.1, 2.5, 2.20, 2.21, 2.26, 2.32, 2.34); the rest of season 2 known only from the episode guide.

## Too thin

- tt3376556 El Árbol de Gabriel, for the ending only: nothing tells the chapters after episode 150, and there is no dialogue. The acts of the fields are clear.

## Minutes per title

Not timed by title. From my first helper script to the last dossier file: about 7 minutes for the three together. The reading done before that script is not counted.

## Questions for the curator

- Does the clinical death of the pregnant women in Temporarily Dead count as `medical_research`, or is it in no field, as raising the dead?
- In Scorpion the genetic element is one line: the tests name a Y chromosome deletion as the cause of the infertility. I gave it a row as `genetic`. Is a genetic cause named in a diagnosis enough for the field?
