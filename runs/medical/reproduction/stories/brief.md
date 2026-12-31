# Which stories of each series qualify

We study how fiction portrays assisted reproduction. Of each series, one story will be drawn at random among those that qualify. You decide which qualify. Judge only by these rules, never by how the
technique or the doctors come out, how good the story is, or how much is known of it.

**Technique:** insemination, egg or sperm donation, IVF, embryo transfer or freezing, eggs or sperm frozen, artificial wombs and hatcheries (without cloning). What counts is the technique, never its purpose or outcome.

**A story qualifies (`yes`)** when the technique, done or not, drives it or is a real strand of it: without it, that story would lose its plot or part of it would change. Included:
1. Only the consequences are shown (a child looks for the donor; a parent's secret comes out), when the story exists because of the technique.
2. The technique is planned, refused, faked or claimed, and never done, when the plot turns on that.
3. Rare techniques in people: ovarian tissue frozen, a uterus transplanted to receive an embryo, embryos made for research.

**It does not (`no`):**
4. Only a mention, a joke or a line: the plot stands without it. Clips that repeat another story.
5. Infertility with only tests, drugs, operations or timed intercourse, and no technique of the list.
6. Surrogacy, when the technique is only implied. When the IVF, the insemination or the donation is itself shown or spoken of as part of the plot, the story qualifies for that technique.
7. Techniques used on animals.
8. Clones; aliens or the supernatural, unless a human doctor or laboratory uses the technique.
9. A pregnancy by ordinary intercourse, even with somebody asked for it as a "donor".

**One story or several.** An arc over several episodes is one story, taken whole, for as long as its central conflict goes on (the same people, the same struggle unsettled). When several rows are parts of one arc, give them the same
`story_group`. Two cases in one episode, or two unconnected episodes, are two stories. A series that is one continuous story about it has one. If a note tells of a story that no row has, add it with the id `<imdb_id>-x1`.

**When a row does not say enough**, open the series' `runs/shared/run_c/dossiers/<imdb_id>.enrichment.md` or the episode's `runs/shared/run_c/dossiers/episodes/<tt>.md`. Open nothing else in the project, do not search the web, and do not
open other folders beside yours. Edit nothing outside your folder. Never commit.

**Write** `verdicts.json` in your folder: a JSON list with one record for every row of your part, in order, no null values:
`{"story": "tt0000000-01", "qualifies": "yes" | "no" | "unsure", "rule": "yes, or the number of the rule above that decides", "story_group": "A", "episodes": ["tt..."], "reason": "one sentence", "sure": "yes" | "no"}`
`story_group` is a letter, within the series: the same for rows that are one story, different otherwise. `episodes`: every IMDb id of the row's episodes that you can find; `["not_stated"]` if none. Use `unsure` only if the evidence cannot
decide. Check with a short `uv run python` script that every row is there once.

**Final message**, under 120 words: rows, how many yes, no and unsure, and the hardest calls.
