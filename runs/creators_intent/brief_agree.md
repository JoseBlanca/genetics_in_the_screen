# Brief: one agreed summary per work

Two agents summarised each work independently (`summary_A.json`, `summary_B.json`, by `brief_summary.md`). Agent A drafts the agreed
summary; agent B checks it. The blindness of `brief_summary.md` still holds: only `quotes.json` and the two summaries, nothing else.

**A drafts** `works/<id>/summary_agreed.json`: same fields as the summaries, plus those below. Where the two differ, go back to the
quotes and decide by them, not by splitting the difference. Do not count your own version as the default.
**B checks** the draft against the quotes: every cited statement supports its sentence, nothing important lost, the labels follow the rules. B
corrects the file directly where the quotes settle it, and logs each change; what remains arguable goes in `unresolved`.

**Rules for the labels**
- `declared_view_of_genetics` is about how they say THE WORK presents genetics. A creator's general love or fear of science outside the work
  goes in the summary, and does not decide the label.
- `mixed`: they declare both a good and a harm, or say that the science is good or neutral and its use harmful.
- `neutral`: they speak of the science in the work without valuing it. `no_clear_intention`: they do not speak of it, or it is only an
  image of something else (prejudice, for example) and no view of the science follows.
- A person who writes and produces is a filmmaker. A novelist who produced the film and speaks of the film stays under `producers`.
- `strength` is how well the quotes support the summary's main conclusion, not how much they say on genetics.

**Added fields in each voice**
- "harm_in_the_work": "yes|no|not_stated" and "harm_evidence": [numbers]: do they say that genetics or its use brings harm in the work?
- "benefit_in_the_work": "yes|no|not_stated" and "benefit_evidence": [numbers]: the same for good. Benefits only in the real world do not count here.
**Added at the top level:** "differences": [{"voice", "field", "A", "B", "decided", "reason"}] (substantial ones only),
"changes_by_B": [..], "unresolved": "text or none".

Summaries stay at 100 to 180 words, plain English. Report in under 60 words, without your conclusions.
