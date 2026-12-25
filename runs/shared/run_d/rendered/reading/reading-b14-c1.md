You are reader reading-b14-c1 in a project on fiction films and TV (project root: /Users/jose/analyses/film_and_genetics). For each work below you decide,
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
- tt26424286 — Episode #1.8 (2022), episode 1.8 of A Family Affair — `cache/dialogues/tt26424286.txt`
- tt21662082 — Side Effects May Include Murder (2023), episode 1.11 of So Help Me Todd — `cache/dialogues/tt21662082.txt`
- tt3522806 — Mechanic: Resurrection (2016) — `cache/dialogues/tt3522806.txt`
- tt0116091 — Two Dads and One Mom (1996) — `cache/dialogues/tt0116091.txt`
- tt28529461 — Medium (2023) — `cache/dialogues/tt28529461.txt`
- tt6148932 — To the Sea (2017), episode 2.10 of Outcast — `cache/dialogues/tt6148932.txt`
- tt1313591 — Le petit vieux des Batignolles (2009), episode 2.1 of Au siècle de Maupassant: Contes et nouvelles du XIXème siècle — `cache/dialogues/tt1313591.txt`
- tt0063465 — Project X (1968) — `cache/dialogues/tt0063465.txt`

**Write**, in `runs/shared/run_d/reading/reading-b14-c1/` only, one `<imdb_id>.reading.json` per work (valid JSON, no null):
{"imdb_id": "tt…",
 "is_fiction": "yes" | "no",                      // no: documentary, stand-up, concert, talk show, a recorded commentary on the film
 "file": "right" | "wrong" | "partly" | "unreadable", // is it the dialogue of this title? partly: two works joined, or a commentary mixed in
 "story": "two or three sentences",
 "fields": [{"field": "<id from §2>", "relevance": "central" | "relevant" | "mention", "content": "one line: its acts, and what would change without them"}],
                                                  // every field of §2 with an act in the story; [] when none
 "sure": "yes" | "no",                            // no when a careful reader could move a field between relevant and mention
 "doubt": "the question, or none",
 "evidence": ["up to four lines quoted from the dialogue"]}

Helper files only in `runs/shared/run_d/reading/reading-b14-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 80 words: works read, how many have a field that is central or relevant, the hardest call.
