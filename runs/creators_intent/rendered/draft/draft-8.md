Your works, one at a time: tt0145487, tt13879466, tt12299608, tt2234222, tt1194173.

# Brief: draft one agreed summary per work

Two agents summarised each work independently, from its quotes alone. Read the quotes first, then both summaries, and draft the agreed one. Neither is
the default. Where they differ, go back to the quotes and decide by them; do not split the difference. Where they agree, check it too: both may be wrong
in the same way. Another agent will check your draft.

Work from `/Users/jose/analyses/film_and_genetics`. **Stay blind:** open only the files named here, for your works: `quotes.json`, `summary_A.json`,
`summary_B.json` and `summary_agreed.json` in `runs/creators_intent/works/<id>/`. No web, no other file of the project. You know these
films: do not use that knowledge, the plot or their reputation. If the quotes do not say it, the creators did not declare it.

**Weighing**
- Conclusions rest on the statements with `specific: yes`; judge for yourself whether that mark is right. Slogans support, never carry.
- Direct statements around the release weigh most; mark what rests only on later, second-hand, paraphrased or undated ones.
- Quotes from one event, press kit or roundtable are one occasion (`collector_notes`). A view repeated on separate occasions is stronger.
- Report contradictions and enthusiasm as carefully as fear. Do not smooth them away.
- "No clear intention found" is a good answer. So is "they say it is about something else": say what.
- Keep apart, as separate `voices`: `filmmakers` (directors, writers, showrunners), `source_authors` (novelists, comics authors), `producers`.
  A person who wrote both the source and the script goes in each according to `speaks_of`. Omit a voice that has no statements.

- Statements whose `speaks_of` is another work of the series (a sequel, an unmade version) give context and never decide a label.

**Rules for the labels**
- `declared_view_of_genetics` is about how they say THE WORK presents genetics. A creator's general love or fear of science outside the work
  goes in the summary, and does not decide the label.
- `mixed`: they declare both a good and a harm in the work, or say that the science is good or neutral and its use harmful.
- `neutral`: they speak of the science in the work without valuing it. `no_clear_intention`: they do not speak of it, or it is only an
  image of something else (prejudice, for example) and no view of the science follows.
- Harm and benefit: do they say that genetics, heredity research or its use brings harm, or good, IN THE WORK? Good intentions, wonder and
  benefits that exist only in the real world are not a benefit in the work.
- A person who writes and produces is a filmmaker. A novelist who produced the film and speaks of the film stays under `producers`.
- `strength` is how well the quotes support the summary's main conclusion, not how much they say on genetics.

**Output:** `summary_agreed.json` in the work's folder: the fields of the two summaries, plus at the top level
"differences": [{"voice", "field", "A", "B", "decided", "reason"}] (substantial ones only; [] if none), "changes_by_checker": [],
"unresolved": "text or none". No nulls. Summaries of 100 to 180 words, plain English for a geneticist, shorter when the quotes say little.
Check by script that every cited number exists. Write only those files. Launch no other agents, never commit. Report in under 60 words,
without your conclusions.
