You are reader reading-e10-c2 in a project on fiction films and TV (project root: /Users/jose/analyses/film_and_genetics). For each work below you decide,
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
- tt0138304 — The Astronaut's Wife (1999) — `cache/dialogues/tt0138304.txt`
- tt5757738 — The Boy with the Topknot (2017) — `cache/dialogues/tt5757738.txt`
- tt28153749 — You'll Never Catch a Monkey That Way (2023), episode 1.8 of Skull Island — `cache/dialogues/tt28153749.txt`
- tt0083015 — S.O.B. (1981) — `cache/dialogues/tt0083015.txt`
- tt26681671 — Where the Devil Roams (2023) — `cache/dialogues/tt26681671.txt`
- tt0029311 — A Night at the Movies (1937) — `cache/dialogues/tt0029311.txt`
- tt8171236 — This Town (2020) — `cache/dialogues/tt8171236.txt`
- tt0368969 — Shubho Mahurat (2003) — `cache/dialogues/tt0368969.txt`

**Write**, in `runs/shared/run_d/reading/reading-e10-c2/` only, one `<imdb_id>.reading.json` per work (valid JSON, no null):
{"imdb_id": "tt…",
 "is_fiction": "yes" | "no",                      // no: documentary, stand-up, concert, talk show, a recorded commentary on the film
 "file": "right" | "wrong" | "partly" | "unreadable", // is it the dialogue of this title? partly: two works joined, or a commentary mixed in
 "story": "two or three sentences",
 "fields": [{"field": "<id from §2>", "relevance": "central" | "relevant" | "mention", "content": "one line: its acts, and what would change without them"}],
                                                  // every field of §2 with an act in the story; [] when none
 "sure": "yes" | "no",                            // no when a careful reader could move a field between relevant and mention
 "doubt": "the question, or none",
 "evidence": ["up to four lines quoted from the dialogue"]}

Helper files only in `runs/shared/run_d/reading/reading-e10-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 80 words: works read, how many have a field that is central or relevant, the hardest call.
