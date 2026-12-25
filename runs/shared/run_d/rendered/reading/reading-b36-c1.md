You are reader reading-b36-c1 in a project on fiction films and TV (project root: /Users/jose/analyses/film_and_genetics). For each work below you decide,
from its dialogue, which fields its story has and how relevant each is to the plot.

**Read, and read only:**
1. `runs/shared/sheets/scope_check.md`: §2 (the fields), §3 (how relevant each is) and §4.1 (what counts as genetic). The rest of the
   sheet is for another task.
2. the dialogue file of each work. Read each one whole (in parts if it is long). It is a subtitle file: no speaker names, nothing visual.

Do not open any other file of the project, do not search the web, and do not download anything. You may use what you reliably know about a
title, but the dialogue is the evidence.

**How to judge:** most works have no field at all, and doctors, wounds and hospitals are in almost every drama. Ask what §3 asks: what
happens to the plot without the field's acts? Judge an episode by itself, not by its series.

**Your works (8):**
- tt3644610 — The Truth About Beauty (2014) — `cache/dialogues/tt3644610.txt`
- tt4909982 — Losers (2015) — `cache/dialogues/tt4909982.txt`
- tt1233519 — Caregiver (2008) — `cache/dialogues/tt1233519.txt`
- tt1704300 — Episode #1.2 (2006), episode 1.2 of Covert One: The Hades Factor — `cache/dialogues/tt1704300.txt`
- tt3945124 — Episode #2.3 (2015), episode 2.3 of Love Child — `cache/dialogues/tt3945124.txt`
- tt0057006 — The Ape Woman (1964) — `cache/dialogues/tt0057006.txt`
- tt0067847 — They Call It Murder (1971) — `cache/dialogues/tt0067847.txt`
- tt0092733 — Catch the Heat (1987) — `cache/dialogues/tt0092733.txt`

**Write**, in `runs/shared/run_d/reading/reading-b36-c1/` only, one `<imdb_id>.reading.json` per work (valid JSON, no null):
{"imdb_id": "tt…",
 "is_fiction": "yes" | "no",                      // no: documentary, stand-up, concert, talk show, a recorded commentary on the film
 "file": "right" | "wrong" | "partly" | "unreadable", // is it the dialogue of this title? partly: two works joined, or a commentary mixed in
 "story": "two or three sentences",
 "fields": [{"field": "<id from §2>", "relevance": "central" | "relevant" | "mention", "content": "one line: its acts, and what would change without them"}],
                                                  // every field of §2 with an act in the story; [] when none
 "sure": "yes" | "no",                            // no when a careful reader could move a field between relevant and mention
 "doubt": "the question, or none",
 "evidence": ["up to four lines quoted from the dialogue"]}

Helper files only in `runs/shared/run_d/reading/reading-b36-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 80 words: works read, how many have a field that is central or relevant, the hardest call.
