# Feedback: scope-b38-c2

## Departure from the prompt

- tt9310390: `enrich_context.py` lists no dialogue, with or without `--episodes`, but the dossier and
  the enrichment name six files in `cache/opus/texts/`. I ran one `zgrep` over those six files,
  although the prompt allows only the files the command lists. I opened nothing more there. The
  coding rests on the dossier and the enrichment, and no quote was taken from that search. One hit is
  in neither: a line in tt12875088 (episode 3) with the words "DNA tests, lie detectors...". I did
  not read around it or code it; the curator may want to check whether it is a genetic `mention`.

## Rules that were unclear

- One story of a series (tt9257510, tt9310390): the command calls these works films, and the sheet
  says to judge the story as the whole work. I left `storylines` empty; the sheet does not say
  whether to.
- tt9257510, "a parent matches in 5% of cases and a brother or sister by the same parents in 25%":
  the sheet does not say whether tissue matching between relatives is genetic when nobody names
  genes. I did not list it. The same doubt arises in tt9310390 with the marrow argument.
- tt9310390, Bev's illness after her operation: it belongs to another story but causes a turn in this
  one. I applied "at most a `mention`, also when it touches this one".

## Thin dossiers

None too thin to decide. tt34571017 has no dialogue, and its sources do not say whether the IVF is
shown or only told; this bears on `relevant` against `mention`.

## Minutes per work

Not measured: the three works were done together.
