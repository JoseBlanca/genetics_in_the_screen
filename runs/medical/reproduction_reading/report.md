# Reading of the assisted-reproduction titles

All 385 titles of `titles.tsv` have exactly one record in `read.json`. There are no null values, and
every `source_sentence` was copied from the title's own subtitle file.

Assisted reproduction is present in 225 titles, 157 are false hits and 3 are unclear.

## Counts

| role | episode | film | TV film | mini-series | TV special | short or video | total |
|---|---|---|---|---|---|---|---|
| drives the story | 76 | 16 | 2 | 0 | 0 | 2 | 96 |
| secondary strand | 74 | 11 | 2 | 0 | 3 | 0 | 90 |
| only mentioned | 26 | 12 | 1 | 0 | 0 | 0 | 39 |
| unclear | 2 | 1 | 0 | 0 | 0 | 0 | 3 |
| false hit | 79 | 71 | 3 | 4 | 0 | 0 | 157 |
| total | 257 | 111 | 8 | 4 | 3 | 2 | 385 |

| role | high | medium | low |
|---|---|---|---|
| drives the story | 64 | 32 | 0 |
| secondary strand | 61 | 23 | 6 |
| only mentioned | 20 | 15 | 4 |
| unclear | 0 | 0 | 3 |
| false hit | 133 | 23 | 1 |
| total | 278 | 93 | 14 |

| role | lines | full dialogue |
|---|---|---|
| drives the story | 35 | 61 |
| secondary strand | 12 | 78 |
| only mentioned | 14 | 25 |
| unclear | 0 | 3 |
| false hit | 137 | 20 |
| total | 198 | 187 |

Commonest techniques (a title counts under each of its techniques): surrogacy 76, artificial
insemination 49, in vitro fertilization 38, embryo transfer 32, sperm donation 28, sperm bank 25,
egg freezing 18. The names are free text. "Fertility treatment" and "infertility treatment", or
"embryo freezing" and "embryo storage", need merging before they are counted together.

Episodes are counted one by one, so a few serials weigh a lot: Gangnam Scandal has 11 titles, and
The Surrogacy 6. Designer Baby, The Lottery and Madonna verude have 4 each.

## How it was read

- The hit lines of all 385 titles were read.
- `full dialogue` means that the subtitle file was opened and its relevant parts were read. It does
  not mean that it was read from beginning to end.
- `lines` means that the hit lines decided. In 35 titles that drive the story the record rests on
  those lines. Most are episodes of serials about surrogacy or embryos.
- The roles and descriptions were decided by reading. A script only added the metadata and copied
  the quoted line.
- **Not done as asked:** `read.json` was not saved as the reading went on. The decisions were kept as
  notes and the file was written after the reading was finished.
- The reading left two small helpers in this folder, `show.py` and `context.py`. The subtitle texts
  that `subtitle_corpus.py get` fetches are in `cache/opus/texts/`.

## Doubtful kinds

1. **Unclear (3).** The Heiresses (tt0081821): a woman bears an heir for an infertile wife, and what
   was read does not say how the child is conceived. Ill-Bred (tt0629542): fertility drugs given to a
   man without his knowledge. Fish in the Dish (tt5539080): a home fertility test.
2. **Fertility tests, drugs and clinics without a named technique.** They were counted when there is
   a test, treatment or clinic, often with low certainty (L.A. Law, Scrubs, Silent Victim, Home and
   Away). Infertility or a sperm count alone was a false hit. Another rule would move these titles.
3. **Drives the story or secondary strand.** The line is thin in Dead Ringers (tt0094964), Le altre
   (tt0244389) and Janet King (tt5500978). In serials the role is that of the episode, not of the
   series. A running strand in a soap or ensemble series was called secondary.
4. **Cloning and artificial birth.** Clones implanted in women, embryos bred for a purpose and
   artificial wombs were counted (The Boys from Brazil, Zeorymer, L.U.C.A.). Embryos made for stem
   cells were not (Talking Points, tt0947375).
5. **Aliens and fantasy.** Alien parasites, alien inseminations and magic embryos were false hits
   (InAlienable tt1027874, Mucha sangre tt0378394), and so were the Borg children of Collective
   (tt0708867). Beings treated as people were counted.
6. **Conception by force or without a technique.** Zardoz (tt0070948), Resilience (tt0629716) and
   Aleluia, Gretchen (tt0139822) were false hits, because no technique appears in what was read.
7. **False or pretended assisted reproduction.** It was counted when the lie matters to the story:
   A Hole in One (tt0504852), The Secret of the Birth (tt7891094), Girl Gets Girl (tt2905422), Iron
   Ladies (tt8246378), and the dog's sperm in Fugitive Nights (tt0106976).
8. **Stand-up, sketches and documentaries.** A whole segment was called a secondary strand, and a
   single joke a mention. These titles may not be fiction with a story at all.
9. **Sexual surrogates.** They were false hits (Masters of Sex, Franklin & Bash, Too Close for
   Comfort). One Masters of Sex episode, Monkey Business, also has a real donor insemination.
10. **World infertility.** Children of Men (tt0206634) was a false hit, because its hit lines mention
    no technique. The full dialogue was not opened.

## Problems in the subtitle files

- **Bonnie and Clyde (tt0061418)** has the dialogue of another, modern film about a sperm donor. The
  record is a false hit for this title. The other film was not identified.
- **The Good Wife:** Heart (tt1608469) and Long Way Home (tt2223399) share the same dialogue about a
  disputed paternity. The file of Heart is probably the wrong one, so its certainty is low.
- **The Mindy Project:** tt4786532 and tt4786536 share the same scenes on egg freezing. One of the two
  is probably mislabelled.
- **Same lines in two titles:** Home and Away (tt1608704, tt1608705), Doctor Who (tt0811797,
  tt0811799) and I Love Lucy (tt0609275, tt0609342). Dinotopia is listed as a whole (tt0233044) and
  as episodes (tt1630852, tt1630853).
- **Surrogates (tt0986263)** has the director's commentary instead of the dialogue.
