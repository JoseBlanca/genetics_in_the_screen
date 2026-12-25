# Feedback, enrich-b66-c1

## Titles

- tt0312151, Juana la virgen: dossier and series enrichment written. No chapter dossiers.

## Too thin

- tt0312151: the premise, the insemination and the first 40 chapters are covered; the second half is known from scattered chapter summaries, and **the ending is not told** by any page that could be read. There is no dialogue.

## What was unclear or did not fit in the brief

- The prompt asks to "find and write only the episodes with a story on this field: reproductive"; the brief says that a daily serial is coded from its series file alone, with no chapter dossiers. I followed the brief: the insemination arc is in the series file with its chapters.
- WebSearch returns a written summary with details from pages that webget cannot open. The brief says "to search only", so I took nothing from these summaries. They hint at an ending (Mauricio with cancer again, Carlota cured after some time, a jump of many years) and name the woman who should have been inseminated. Someone who can open these pages by hand could complete the file:
  - https://www.tapatalk.com/groups/telenovelasinternetforum/telenovela-juana-la-virgen-resumenes-aqui-les-van-t4481.html
  - https://www.tapatalk.com/groups/forodelatelevisionchilena/teleserie-juana-la-virgen-resumenes-de-los-ultimos-t9971.html
  - https://www.tapatalk.com/groups/forodetelenovelasenpuertorico/alguien-me-puede-ayudar-juana-la-virgen-tiene-dos--t31381.html
  - https://www.tapatalk.com/groups/malaysianlatintelenovelasblackforum/final-epi-juala-la-virgen-t1577.html
  - https://www.tumblr.com/tosailuponthesea/106550248590/juana-la-virgenjane-the-virgin
  - https://tubitv.com/series/300005113/juana-la-virgen (chapter summaries; from the United States)
- `code/webget.py` prints its `[cache] URL` line to stderr, so a page saved with `>` has no URL; saving with `> file 2>&1` puts it on the first line, and the brief could say so. (`scratch/add_urls.sh` was written for this and never run.)
- `code/webget.py` stops with a UnicodeEncodeError on a URL with non-ASCII letters (a Russian Wikipedia address).
- Apple TV has a page per chapter with a summary that changes with the country's shop; some only repeat the premise. Useful for other telenovelas.

## Minutes per title

- tt0312151: not measured. The clock ran from 17:58 to 23:37, but that includes waiting time, so it is not the working time.

## Questions for the curator

- None on whether episodes belong. One on the fields: if the forum pages confirm that Carlota is treated for her mind and that Mauricio falls ill again, the series would gain a psychiatric (or "mind, not stated") and a medical story that the present file cannot support.
