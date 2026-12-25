You are reader reading-e08-c2 in a project on fiction films and TV (project root: /Users/jose/analyses/film_and_genetics). For each work below you decide,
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
- tt1650534 — Duplicate (2009) — `cache/dialogues/tt1650534.txt`
- tt0348551 — Blue (2003) — `cache/dialogues/tt0348551.txt`
- tt15004016 — Episode #1.13 (2021), episode 1.13 of You Are My Spring — `cache/dialogues/tt15004016.txt`
- tt0178195 — Aap Ke Deewane (1980) — `cache/dialogues/tt0178195.txt`
- tt1045772 — I Love You Phillip Morris (2009) — `cache/dialogues/tt1045772.txt`
- tt2912578 — Ankur Arora Murder Case (2013) — `cache/dialogues/tt2912578.txt`
- tt1189076 — Ricky (2009) — `cache/dialogues/tt1189076.txt`
- tt6595144 — Episode #1.8 (2007), episode 1.8 of H.I.T. — `cache/dialogues/tt6595144.txt`

**Write**, in `runs/shared/run_d/reading/reading-e08-c2/` only, one `<imdb_id>.reading.json` per work (valid JSON, no null):
{"imdb_id": "tt…",
 "is_fiction": "yes" | "no",                      // no: documentary, stand-up, concert, talk show, a recorded commentary on the film
 "file": "right" | "wrong" | "partly" | "unreadable", // is it the dialogue of this title? partly: two works joined, or a commentary mixed in
 "story": "two or three sentences",
 "fields": [{"field": "<id from §2>", "relevance": "central" | "relevant" | "mention", "content": "one line: its acts, and what would change without them"}],
                                                  // every field of §2 with an act in the story; [] when none
 "sure": "yes" | "no",                            // no when a careful reader could move a field between relevant and mention
 "doubt": "the question, or none",
 "evidence": ["up to four lines quoted from the dialogue"]}

Helper files only in `runs/shared/run_d/reading/reading-e08-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 80 words: works read, how many have a field that is central or relevant, the hardest call.
