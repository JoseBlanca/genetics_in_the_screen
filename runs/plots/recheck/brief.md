# Brief for the re-reading of four plot moves

Project: /Users/jose/analyses/film_and_genetics (database of fiction about genetics). Readers have already marked 23
plot moves in each story. The curator has now ruled that beings born genetically different (natural mutants, people
believed to carry bad heredity) are never "creations": only beings made, cloned, bred or altered by people are. You
re-mark four moves under the new definitions, for the stories of your group.

Read `runs/plots/reading/definitions.md` (moves 12, 13, 23 and the new 24, and the opening paragraph on "the
creation") and `runs/plots/recheck/stories.json`; do the stories whose "group" you are given. For a series, judge
only the storyline named in "story".

Start from the earlier marks of each story (the file in "earlier_marks"; find the story by imdb_id and story): their
"why" sentences and quotes show where to look. Check against the texts where a mark may change: `works/dossiers/<imdb_id>.md`,
`works/dossiers/<imdb_id>.enrichment.md`, the episode dossiers in `works/dossiers/episodes/`, `works/sources/<imdb_id>/`,
and dialogue in `cache/opus/texts/`. Do NOT open `works/codings/`, `results/` or `code/`. Don't browse the web.
Don't commit. Write only in your own folder.

Write `marks.json` in your folder: a list with one object per story:
{"imdb_id", "title", "story", "born_different": [<names of the characters or groups born genetically different or
changed by nature, else empty>], "moves": {"creation_used", "creation_rejected", "creation_free",
"persecuted_for_genes": each {"mark": "yes"|"no"|"unsure", "why": "<one sentence; for yes or unsure a short quote and
its file>"}}, "order": [<all the story's "yes" moves, the earlier ones with these four updated, in the order they first
happen, backstory first>]}.
Copy imdb_id, title and story exactly. Check with Python that the file parses, has every story of your group, and
that "order" holds exactly the earlier "yes" moves other than these four plus the four's new "yes" marks.

Final reply, five lines at most: that the file is complete, how many of the four marks changed, and any case the
definitions did not settle.
