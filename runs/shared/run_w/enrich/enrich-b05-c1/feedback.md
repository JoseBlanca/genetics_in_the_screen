# Feedback: enrich-b05-c1

Titles: tt0440987 (Fafner), tt0874608 (Lewis), tt0923174 (Fushin no toki). All three are one story of a series, written as for a film. Three dossiers and three enrichments written; no episode dossiers.

## What was unclear or did not fit

- **The story files are easy to miss.** The task lists the titles as "no dossier yet" and mentions `<id>.story.md` only in general. I found them late, after planning for the whole series. Naming the story file beside each title would avoid this.
- **The context tool shows nothing for story titles.** `enrich_context.py` prints tt0440987 as a film with no sources and no dialogue, while both exist under the series and episode ids.
- **Older evidence.** The story files send the agent to the `run_c` dossiers. I read those, and no codings or entries.
- **Sources already saved.** The pages used were saved by an earlier agent. No new page was added to `works/sources/`.

## By title

- **tt0440987 Fafner.** Dialogue read for the episodes of the story. Whether Tsubaki's container is an artificial womb is doubtful (one source says it, the dialogue does not); the enrichment says so.
- **tt0874608 Lewis.** The dialogue filed under tt3695902 ("Entry Wounds: Part 2") is that of "The Lions of Nemea", both parts. It should be filed under tt3695904 and tt3695910. The `run_c` note that the baby was announced as a girl is not supported by the dialogue ("Yeah, or brother.").
- **tt0923174 Fushin no toki.** No dialogue exists in the corpus. The story is known from the broadcaster's synopses, one summary site and viewers' blogs, and the quoted lines are translated from reviewers' transcriptions. I read the main passages of these sources again; for some pages I relied on the `run_c` dossiers.

## Checks

The quoted lines of the Fafner and Lewis files were compared by script with the dialogue and saved sources, and all were found (`scratch/check_quotes.py`). The Fushin quotations are translations, so the script does not cover them; most were compared by eye with the Japanese.

## Too thin

- tt0923174, in part: enough for the plot, not for how the doctors behave, what the hospital asked, or the exact words about the insemination.

## Minutes per title

Not measured: I did not note the time at the start.

## Questions for the curator

- tt0923174: the insemination is claimed by one character, called a lie by another and left open by the series. I put it under reproductive, because the plot of the last two episodes turns on it. Is that right for a practice that may not have happened?
