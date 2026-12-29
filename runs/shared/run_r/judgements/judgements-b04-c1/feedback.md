# Feedback, judgements-b04-c1

## (a) The sheet

- **Fields "that drive the story" and mentions (intro, §9).** The sheet does not say which `relevance` values drive the story. I took `central` and `relevant`, not `mention`. In *Full Moon High* the psychiatrist's worst acts (6, 7, 9) are coded only `medical_research`, a mention, so they get a direction only toward `psychiatric`. No row covers a psychiatrist's acts coded in another field; the nature row ("an act the facts give only to…" → `0`) would suggest `0`. I gave `1` to the two done within the case and `0` to the shooting.
- **The same gap in *I Like Bats*.** The psychiatrist hands his patient over for life (act 12, coded only `medical_research`). Whether it counts toward `psychiatric` decides between a `negative` and a `neutral` portrayal.
- **§10, two records.** Only `medical` with `medical_research` gets two. Jung is a practitioner of `psychiatric` and `medical_research` and behaves differently in each: one `weighs_people_first` value and one `presented` do not fit him.
- **§9 D3, limits on a practitioner's abuse.** Prudence's argument against sex between therapist and patient (*Beyond Therapy*, act 4) is `-1` by the letter, though she speaks for proper practice. C2 treats stopping a criminal practitioner as `1`.
- **C2, exposing.** "Exposing a harmful practice" is `-1` and "exposing a criminal practitioner, so that good practice goes on" is `1`. In *Bad Dreams* the criminal heads the programme and the one who exposes him is its good doctor; I used `1` for the exposure and `1` for the crimes, not `-1`.
- **§4, MT-D2 and a protagonist.** In *Zelig* the hero is carried `contested` only because he refuses hypnosis, in a secondary tension. The carried value then stands for his whole judgement. I confirmed it for another reason (his conformity).
- **§9, an institution on both sides.** The *Zelig* board scoffs at psychiatry and also gives Fletcher the case. I gave `0` toward `psychiatric`; the key has no row for it.
- **§10, "with a turn, the value before it".** Fletcher moves from ambition to care with no coded act of repentance; I put `yes`, with a doubt.

## (b) Scientist descriptions

- Three to six sentences fitted Brand, Fletcher, the Manhattan Hospital board, Jung, Wolf, Stuart, Charlotte, Berrisford and Karmen; several needed all six.
- Too thin: Szulc (*I Like Bats*), known only from the cast lists. His description says so.
- Recorded as not practitioners: Sindell and Mayerson (*Zelig*), the hospital and Karmen's colleague (*Bad Dreams*). The colleague is the agent of a psychiatric `discover`, so the sheet could be read the other way.

## (c) Facts and conflicts

- No `story_end` for participants whom a coded act kills: Ruth's new lover (*Zelig*, act 14), the men and the gardener (*I Like Bats*, acts 2 and 8), the followers (*Bad Dreams*, act 1). I gave them fates.
- *Beyond Therapy*: acts 2, 6 and 7 have no harm outcome, though the work's satire rests on them, so none enters the minimum set.
- *I Like Bats*: the coda (fanged daughter, dead gardener) is not coded; it could make the ending ironic.
- *Bad Dreams*: the drug switch is an experiment, but `medical_research` is not a settled field, so its harm counts toward `psychiatric`.

## (d) Minutes per work

The five works were read and then written in one pass, not one after another, so there are no separate times. By the clock the whole batch took about 5 minutes (13:34 to 13:39), an average of about 1 minute per work; this is a division, not a measurement.

The format check reported 0 files with problems on its first run. The helper `scratch/build.py` holds the hand-made judgements and fills in only the carried values, the minimum set and the reference checks.
