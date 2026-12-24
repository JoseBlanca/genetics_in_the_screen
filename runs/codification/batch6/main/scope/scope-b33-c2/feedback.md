# Feedback, scope-b33-c2

## Rules that were unclear

- tt8806524: "`relevant` when it belongs to one season or one villain" does not say what to do when
  two different genetic storylines fill two of three seasons (the cloned daughter in season 2, the
  Borg DNA in season 3). I chose `relevant`, because no single genetic being or project runs
  through the series.
- tt8806524: the sheet does not say which episodes to list for an arc whose genetic nature is
  revealed late. Jack is hunted from 3.1, but the genetics is first spoken of in 3.6 and explained
  in 3.9. I listed all of season 3.

## Dossier: too thin, and wrong in places

- It omits the main genetic content: nothing on the Borg DNA, on Jack's inheritance or on
  Project Proteus. I decided from the dialogue.
- It calls Kore a "synthetic" being. In 2.8 (tt14440086, line 440) she is made by "somatic nuclear
  cell transfer", and in the recap of 2.6 Soong is "a geneticist".
- It says Vadic is a Romulan who blames Picard for the destruction of Romulus. In 3.7
  (tt22012536) she is a Changeling, a former prisoner of Project Proteus.
- It says the synthetics were made with genetic engineering; the dialogue I searched says
  positronic neurons.

## Dialogue files

- `cache/opus/texts/tt9420278.txt.gz` (listed as 1.3) holds dialogue of season 3: Beverly telling
  Picard about Jack, the same lines as in tt19402762 (3.3). I did not use it.
- `cache/opus/texts/tt14435150.txt.gz` (listed as 2.5) has no line with Soong, Kore or the
  Shenzhen Convention, so it may be another episode. I took Soong's hearing from the recap in 2.6,
  and listed 2.5 as its episode on that basis.
- `works/sources/tt8806524/dialogue/opus_en.txt`, filed under the series, is from an episode of
  season 3.
- `enrich_context.py --episodes` says "dialogue" for each episode but gives no path, and it fails
  with "no entry" when run on an episode id. I found the files in `cache/opus/texts/`.

## What I did and did not read

- Read in full: the dialogue of 2.8, 3.7 and 3.9. The others were searched by keywords and read
  around the hits. Images are not covered: see the "Project Khan" doubt in the JSON.
- To find the dialogue paths I searched `code/enrich_context.py` for them and saw those lines only.
- I also saw the lines matching my keywords in the source files of `works/sources/tt8806524/`,
  which `enrich_context.py` lists as sources. Nothing in the decision rests on them.

## Minutes per work

- tt8806524: not measured; I have no start time.
