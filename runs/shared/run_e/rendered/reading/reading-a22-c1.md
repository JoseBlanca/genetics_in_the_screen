You are reader reading-a22-c1 in a project on fiction films and TV (project root: /Users/jose/analyses/film_and_genetics). For each work below you decide, from its
dialogue, how relevant two activities are to the plot: treating people, and studying or experimenting.

**Read, and read only:**
1. `runs/shared/sheets/scope_check.md`: §2 (the fields; here you need the row `medical` and the cases under the table), §3 (how relevant
   something is) and §4.1 (what counts as genetic). The rest of the sheet is for another task.
2. the dialogue file of each work. Read each one whole (in parts if it is long). It is a subtitle file: no speaker names, nothing visual.

Do not open any other file of the project, do not search the web, and do not download anything. You may use what you reliably know about a
title, but the dialogue is the evidence.

**The two activities.** What is done decides, not the job title. Judge each by itself, with the question of §3: what happens to the plot
without it?
- `treating`: what the row `medical` of §2 lists, done for the person treated: diagnosing, treating, operating, nursing, deciding not to,
  births, abortion, contraception. Finding out what one patient has is treating, however hard it is.
- `research`: trying to learn or develop something about the human body, its diseases or their remedies: an experiment on people, on animals
  or on oneself; a trial; developing a drug, a vaccine, an operation or a device put in the body; looking for the cause of a disease or an
  epidemic; also a drug or an operation tried on healthy people to change or strengthen them.
- An untested treatment tried on a patient to cure them is both. So is a doctor who treats patients in one part and does research in another.
- Not `research`: work that only the police need; experiments on the mind or on behaviour alone; work on genes, clones or heredity (note it
  in `genetic`), unless medical research as described goes on too; a machine or a weapon that has nothing to do with the body.
- List what the story shows or tells as having been done, also when it was done before the story begins, and even if it is a fraud or a
  cover for something else (say so in `content`).

Do not judge whether the activity is good or bad, or the people who do it: that is not asked, and it must not move your answer.

**Your works (8):**
- tt1355627 — Evil Bong 2: King Bong (2009) — `cache/dialogues/tt1355627.txt`
- tt0038354 — Beware of Pity (1946) — `cache/dialogues/tt0038354.txt`
- tt1410789 — Toxic (2009), episode 6.21 of NCIS — `cache/dialogues/tt1410789.txt`
- tt0059464 — Monster a Go-Go (1965) — `cache/dialogues/tt0059464.txt`
- tt0246261 — Surakksha (1979) — `cache/dialogues/tt0246261.txt`
- tt0020635 — Alraune (1929) — `cache/dialogues/tt0020635.txt`
- tt0092677 — Blue Monkey (1987) — `cache/dialogues/tt0092677.txt`
- tt15676700 — Let's Start Our Quiet Life Together (2021), episode 1.3 of Banished from the Hero's Party, I Decided to Live a Quiet Life in the Countryside — `cache/dialogues/tt15676700.txt`

**Write**, in `runs/shared/run_e/reading/reading-a22-c1/` only, one `<imdb_id>.activity.json` per work (valid JSON, no null):
{"imdb_id": "tt…",
 "is_fiction": "yes" | "no",                       // no: documentary, stand-up, concert, talk show, a recorded commentary on the film
 "file": "right" | "wrong" | "partly" | "unreadable", // is it the dialogue of this title? partly: two works joined, or a commentary mixed in
 "story": "two or three sentences",
 "treating": {"relevance": "central" | "relevant" | "mention" | "none", "content": "one line: its acts, and what would change without them"},
 "research": {"relevance": "central" | "relevant" | "mention" | "none", "content": "one line, the same",
              "aim": ["disease" | "change_healthy_people" | "knowledge" | "other" | "not_stated"],   // [] when none
              "on": ["people" | "oneself" | "animals" | "samples" | "not_stated"]},                 // [] when none
 "same_person_does_both": "yes" | "no" | "not_stated" | "not_applicable", // not_applicable when one of the two is none
 "genetic": "central" | "relevant" | "mention" | "none",
 "sure": "yes" | "no",                             // no when a careful reader could move either activity between relevant and mention
 "doubt": "the question, or none",
 "evidence": ["up to four lines quoted from the dialogue"]}

Helper files only in `runs/shared/run_e/reading/reading-a22-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 80 words: works read, how many have each activity central or relevant, the hardest call.
