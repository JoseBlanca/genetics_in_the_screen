# Feedback of enrich-b67-c1

## Titles

- tt38644602 Marie and Her Three Daddies: dossier and series enrichment written. About 10 minutes.

## What was unclear or did not fit

- The prompt asks to "find and write only the episodes with a story on this field: reproductive", but this is a daily serial of 120 chapters, and the brief says a daily serial is coded from its series file alone, with no chapter dossiers. I followed the brief: no episode dossiers; the series file gives each arc with the chapters where it begins, turns and ends.
- The brief gives the rule for "a telenovela"; I took a Korean daily drama of 120 half-hour chapters to be the same thing.
- `code/webget.py` fails on URLs with characters outside ASCII (`UnicodeEncodeError`): they have to be percent-encoded first. It also reads every page as UTF-8, so pages in EUC-KR (news.nate.com) come out as rubbish. I decoded them from `webget.get()` with a scratch script (`scratch/fetch_lanes.py`), so all downloads still went through webget.
- After many requests to Nate, several timed out for some minutes; its desktop address answered later.

## Too thin

- None as a whole. Within the title, the outcome of Sol's transplant, his fate and Ki-bun's, and the content of the azoospermia study are not told by the pages that could be read.
- Refused (403): tvreport.co.kr, sports.khan.co.kr, mhnse.com, hancinema.net, namu.wiki, asianwiki.com, mydramalist.com, popgeeks.com, jsmagazine.net. koreadaily.com: page gone (410). There is no dialogue in the corpus.

## Questions for the curator

- Should a daily serial get dossiers of its key chapters when the prompt limits it to one field? If so, the chapters would be: 1 (the conception and the mixed samples), 23 (the story of the birth told), 50 (Marie recognises her father as K1), 55 (the medical students' sperm), 64 (Marie confronts the director), 87 (the exchanged labels), 89 (the paternity test) and 120 (the end).
