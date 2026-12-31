You are summariser **B**. Your works, in this order, one at a time: tt1194173, tt2234222, tt12299608, tt13879466, tt0145487. Write `summary_B.json` for each.

# Brief: summarise what the creators said they meant

For each work you are given, read `runs/creators_intent/works/<id>/quotes.json` (work from
`/Users/jose/analyses/film_and_genetics`) and write what its creators DECLARED about how the work portrays genetics:
genetic science and technology, the beings it makes, heredity, and the scientists, companies and institutions behind it.
For works about a disease the relevant science is also the medical research on it.

**Only the quotes count.** You know these films: do not use that knowledge, the plot or their reputation. Open nothing else: no
web, no other file of the project, no other agent's summary. If the quotes do not say it, the creators did not declare it.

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

**Output:** `runs/creators_intent/works/<id>/summary_<A or B>.json` (your letter is in your prompt). No nulls.
{"imdb_id", "voices": [{"voice", "speakers": [..],
 "summary": "100 to 180 words, plain English for a geneticist who is not a film scholar, citing statement numbers like [12]",
 "declared_view_of_genetics": "positive|mixed|negative|neutral|no_clear_intention" (the science and its use as the creators say the work presents it;
   `neutral` = they speak of it without valuing it; `mixed` = they declare both good and bad),
 "about_genetics": "central|one_theme_among_others|metaphor_for_something_else|not_about_it|not_stated",
 "says_it_is_about": "short phrase",
 "main_fear": "short phrase or none_declared", "main_hope": "short phrase or none_declared",
 "what_is_blamed": "short phrase (the science itself, its use, companies, ambition, society...) or none_declared",
 "strength": "strong|moderate|weak", "strength_reason", "key_statements": [2 to 4 numbers], "contradictions": "text or none",
 "harm_in_the_work": "yes|no|not_stated", "harm_evidence": [numbers], "benefit_in_the_work": "yes|no|not_stated", "benefit_evidence": [numbers]}],
 "voices_agree": "yes|partly|no|only_one_voice", "voices_note"}

Check that every cited number exists and supports the sentence. Write only those files. Launch no other agents, never commit.
Report in under 80 words: the works done and any doubt about the instructions. Do not report your conclusions.
