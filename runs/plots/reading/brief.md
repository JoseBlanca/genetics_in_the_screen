# Brief for the blind readers

You decide which of 23 "plot moves" really happen in some stories, from the texts about each work. The
project is in /Users/jose/analyses/film_and_genetics (database of fiction about genetics).

Read `runs/plots/reading/definitions.md` (the moves) and `runs/plots/reading/stories.json`;
do the stories whose "batch" you are given. For a series, judge only the storyline named in "story"
("conflict" says what it is about), not the rest of the series.

Evidence: `works/dossiers/<imdb_id>.md`, `works/dossiers/<imdb_id>.enrichment.md` if present, the episode
dossiers in `works/dossiers/episodes/` that belong to the storyline, the text files in `works/sources/<imdb_id>/`,
and the dialogue in `cache/opus/texts/` that the dossiers cite. In large folders, search for the characters and
episodes of the storyline. Don't rely on your own memory of the work for a mark; if memory disagrees with the
texts, say so in the note.

To stay blind, do NOT open `works/codings/`, `results/`, `code/`, or anything in `runs/` other than this brief,
the two files above and your own folder. Do not look for other readers' marks.
Don't browse the web. Don't commit. Write only in your own folder.

Write `marks.json` in your folder: a list with one object per story:
{"imdb_id", "title", "story", "moves": {<each of the 23 move names>: {"mark": "yes"|"no"|"unsure", "why":
"<one sentence; for yes or unsure include a short quote and its file>"}}, "missing_plot": "<one sentence if the
main plot step of this story is not covered by any of the 23 moves, else an empty string>",
"order": [<the names of the "yes" moves, in the order in which they first happen in the events of the story, backstory first>]}.
Copy "imdb_id", "title" and "story" exactly. All 23 moves must be present for every story. Check with Python that
the file parses, is complete, that "order" holds exactly the "yes" moves, and that the quotes are in the files cited.

Final reply, in five lines at most: that the file is complete, any story whose texts are too thin to judge, and any
problem with the definitions that changed a mark. Do not list the marks.
