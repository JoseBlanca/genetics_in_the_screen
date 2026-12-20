# Brief for the re-reading of the creation moves

Project: /Users/jose/analyses/film_and_genetics (database of fiction about genetics). Readers have already marked 24
plot moves in each story. The curator has ruled (2026-12-20) that a "creation" includes beings changed by accident
through human action of any kind (a mutagen, an engineered plague, bombs, radiation from a rocket, a laser), and beings
that inherit a change people made in a parent. These count as creations for EVERY move. Some earlier marks were made
when such beings were not counted as creations ("they were made by accident, so they are not creations"), so nine
moves that depend on the creation are read again, for the stories of your group.

Read `runs/plots/reading/definitions.md` in full (the opening paragraph on "the creation" and "Doubtful cases,
settled" matter most) and `runs/plots/creation_moves/stories.json`; do the stories whose "group" you are given. For a
series, judge only the storyline named in "story".

The nine moves: warning_ignored, creation_loose, creation_harms, turns_on_maker, creation_used, creation_rejected,
maker_falls, creation_dies, creation_free. Each story gives its "current_marks" for them and its "current_order" (all
its "yes" moves, in the order they first happen). Start from the earlier readings: "first_marks" (find the story by
imdb_id and story) and, if not "none", "accidental_or_inherited_layer". Their "why" sentences and quotes show where to
look. Check against the texts: `works/dossiers/<imdb_id>.md`, `works/dossiers/<imdb_id>.enrichment.md`, the episode
dossiers in `works/dossiers/episodes/`, `works/sources/<imdb_id>/`, and dialogue in `cache/opus/texts/`. Do NOT open
`works/codings/`, `results/` or `code/`. Don't browse the web. Don't commit. Write only in your own folder.

Judge every creation in the story, the beings made or altered on purpose as well as the accidental and inherited ones.
"The maker" of an accidental creation is whoever's action changed it (for move 11 and move 21); say who in the "why".
A being born different or changed by nature is still never a creation.

Write `marks.json` in your folder: a list with one object per story:
{"imdb_id", "title", "story", "creations": [{"who": "<the being or group>", "kind": "on_purpose"|"accidental"|"inherited",
"maker": "<who made or changed it>"}], "moves": {each of the nine moves: {"mark": "yes"|"no"|"unsure", "why": "<one
sentence; for yes or unsure a short quote and its file>"}}, "order": [<all the story's "yes" moves: those of
current_order other than the nine, plus the nine's new "yes" marks, in the order they first happen, backstory first>]}.
Copy imdb_id, title and story exactly. Check with Python that the file parses, has every story of your group, has the
nine moves in each, and that "order" holds exactly the current "yes" moves other than the nine plus the nine's new
"yes" marks, each once.

Final reply, five lines at most: that the file is complete, how many marks changed, and any case the definitions did
not settle.
