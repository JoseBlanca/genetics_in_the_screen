You are reader reading-b35-c1 in a project on fiction films and TV (project root: /Users/jose/analyses/film_and_genetics). For each work below you decide,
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
- tt1506592 — Dead Heat (2009), episode 7.6 of Cold Case — `cache/dialogues/tt1506592.txt`
- tt0709209 — Thor's Hammer (1997), episode 1.9 of Stargate SG-1 — `cache/dialogues/tt0709209.txt`
- tt14625702 — Blackout Love (2021) — `cache/dialogues/tt14625702.txt`
- tt0835410 — Splitsville (2003), episode 3.6 of Sealab 2021 — `cache/dialogues/tt0835410.txt`
- tt0071512 — The Flying Guillotine (1975) — `cache/dialogues/tt0071512.txt`
- tt0345605 — Mafia Doctor (2003) — `cache/dialogues/tt0345605.txt`
- tt0061428 — The Rats Woke Up (1967) — `cache/dialogues/tt0061428.txt`
- tt0478714 — The Optimists (2006) — `cache/dialogues/tt0478714.txt`

**Write**, in `runs/shared/run_d/reading/reading-b35-c1/` only, one `<imdb_id>.reading.json` per work (valid JSON, no null):
{"imdb_id": "tt…",
 "is_fiction": "yes" | "no",                      // no: documentary, stand-up, concert, talk show, a recorded commentary on the film
 "file": "right" | "wrong" | "partly" | "unreadable", // is it the dialogue of this title? partly: two works joined, or a commentary mixed in
 "story": "two or three sentences",
 "fields": [{"field": "<id from §2>", "relevance": "central" | "relevant" | "mention", "content": "one line: its acts, and what would change without them"}],
                                                  // every field of §2 with an act in the story; [] when none
 "sure": "yes" | "no",                            // no when a careful reader could move a field between relevant and mention
 "doubt": "the question, or none",
 "evidence": ["up to four lines quoted from the dialogue"]}

Helper files only in `runs/shared/run_d/reading/reading-b35-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 80 words: works read, how many have a field that is central or relevant, the hardest call.
