# Feedback, judgements-b01-c2

## The checker does not check judgements

`codify.py check --stage judgements --agent judgements-b01-c2` gives "0 files with problems", but that result says little.
I put a wrong `imdb_id`, an action that does not exist (`ref: 99`) and a made-up value (`nonsense`) in tt0061334, and it still gave 0.
Without `--agent` it lists only "missing" files, so for this stage it seems to test only that the files are there.
`validate_coding.py`, which the format sheet names for these checks, takes only `facts`.
I restored the file and checked the five with my own script, `scratch/verify.py`: references, values carried by §4, the minimum set, entries, directions, evidence and scientist rows.
It caught the broken file, and the restored files pass. Other coders' files may have errors that nobody has been told about.

## (a) The sheet

- **Fields that are only a `mention`** (all five works). The sheet says "for every field that drives the story, never for one only in the background" (The fields), and the format takes "a field the fact coding's `fields` says drives the story", but the facts list mentions in the same `fields`. My prompt asks for the portrayal of "each of those fields" and lists the mentions too. I gave directions, outcome and portrayal only for `relevant` and `central`. If the other coder included the mentions, the two will differ for that reason alone. Two of them (`mind_not_stated` and `nature_study` in tt0061334) have no action at all.
- **§5, a compromise the work leans on** (tt0061334). MT-D1 is answered `compromise`, so all is carried `contested`, though the work sides with Hayes. That took eight overrides. Is that what is wanted, or does it show that the answer should be `pole_2`?
- **§4, a relation cited by a pole** (tt0061334, `VT works_under OY`). It is carried `contested`, a value that means nothing for it. The sheet gives no way to drop it.
- **§9 D4, a stolen remedy** (tt0027194, acts 8 and 14). The rule speaks of a practice; here the thief wants the same treatment for himself. I gave `-1` toward `medical`; `1` could be argued.
- **§9, practitioners in medicine** (tt0027194). Someone who treats only himself is not a practitioner, so a driving field has none. The portrayal rests on the practice alone.
- **§6, who is judged in place of a creature without will** (tt0050084). The makers are "`minimum_set: yes`", but the expedition is not in the minimum set by its role. I marked it `no`.
- **§8, a bearer who holds a pole only at first** (tt0045546, Elson). Change or override? I kept `contested` with a change to `endorsed`.
- **§10, `weighs_people_first`** for someone who protects people outside their scientific work (tt0027194, Glendon locks himself up): I put `not_shown`.
- **§10, nature study beside a condemned genetic practice** (tt0055058). The acts of botany are ordinary, but the botanist is a murderer and his plants attack. `negative` and `neutral` both fit the table.

## (b) Scientist descriptions

- Three to six sentences fit most people. Decker, Glendon and Elson needed all six.
- Too thin to describe a person: Koroku (only named), Blankfort, Sharman, the vet in tt0061334, the doctors in tt0045546, Hawkins, Bob Kenton. I wrote what the sources hold and said so.
- Uhl's and Copp's fields of science are not stated.
- The enrichment has no section for McIntosh, the Venus expedition, Oyondi or Bob; their descriptions come from the dossier, the facts and the quoted lines.

## (c) Facts and conflicts

- `story_end` is missing for people plainly killed by a coded act: WV and CM (tt0027194), RI (tt0045546), CT (tt0055058). I gave them fates, with a doubt.
- tt0027194, action 7: Glendon's refusal of the remedy has no outcome, though the theft and a death follow.
- tt0045546: Elson's first refusal, on which his place in the WK entry rests, has no action.
- tt0050084, action 17: no harm coded in Rome, so the climax is outside the minimum set.
- tt0061334: the opening of the pens and the animals' return, which prove Hayes right, are not coded; I could only quote the dossier.

## (d) Minutes per work

The five were read and written together, not one after another, so no time was measured for each.
From the first clock reading (15:25, after the sheet and the first work were read) to the last check (15:30) it took about 5 minutes, or about 1 per work.
