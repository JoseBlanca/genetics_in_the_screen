# Feedback: enrich-b32-c1 (tt9165444, Almost Family)

## What was unclear in the brief

- The premise is genetic and nearly every episode turns on kinship by DNA, but often as a claim (a person says they are a child of the doctor) and not as a test. I counted such claims as "a genetic claim that drives a scene", so all 13 episodes have a dossier.
- "About 25 quoted lines per film or episode": kept to between 11 and 28 quotations per file, some of only a few words.
- `enrich_context.py` lists the dialogue of the episodes as available, but the pilot's folder in `works/sources/` holds only a manifest; the text came from the OPUS corpus.

## Sources too thin

- Series sources in the cache: only Wikipedia (premise and cast). Six pages were added (episode guide, four reviews or press reports, one recap), all but the guide about the first one or two episodes.
- Refused (403): Tell-Tale TV (tried for the last two episodes), TV Fanatic, Pajiba. The Fandom page on Leon has no text.
- The episode plots therefore rest on the dialogue, read whole, and on the guide's short summaries. Most files lack speaker labels; speakers were taken from the scene. Silent action may be missing.

## Checks

- Every quotation was compared by script (`scratch/fix_and_check.py`) with the episode's dialogue or the saved pages. The only one not found word for word is a sentence of the dossier, shortened with "...", in the corrections.
- Speaker attributions were not checked against a second source.

## Minutes per title

- tt9165444: about 7 minutes.

## Questions for the curator

- tt10870438 (1.7, Thankful AF): Hannah pretends to be another of the doctor's children and comes to Thanksgiving; she avoids the DNA test, and Leon exposes her by her age. Is a false claim of kinship, with no test made, enough for a genetic episode?
- tt11548748 (1.11, Generational AF): Julia looks for her biological father through people who knew her mother, with no DNA work; Leon parts from his old mentor. Does the search alone make it genetic?
- tt10870426 (1.5, Risky AF), less doubtful: a biological son confronts and beats Leon because the discovery broke up his family; no test is shown.
