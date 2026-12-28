You are reader reading-r319-c1 in a project on fiction films and TV (project root: /Users/jose/analyses/film_and_genetics). For each work below you decide, from its
dialogue, whether somebody in it assesses, treats, confines or experiments on a person's mind, which profession that somebody has, and how
relevant it is to the plot.

**Read, and read only:**
1. `runs/shared/sheets/scope_check.md`: §2 (the rows `psychiatric`, `psychological`, `mind_not_stated` and the cases under the table), §3 (how
   relevant something is) and §4.1 (what counts as genetic). The rest of the sheet is for another task.
2. the dialogue file of each work. Read each one whole (in parts if it is long). It is a subtitle file: no speaker names, nothing visual.

Do not open any other file of the project, do not search the web, and do not download anything. You may use what you reliably know about a
title to follow the story, but the dialogue is the evidence, and the only evidence for a profession.

**The three kinds of act.** Judge each by itself, with the question of §3: what happens to the plot without its acts?
- `psychiatric`: as in §2: a psychiatrist, or a psychiatric institution and its staff.
- `psychological`: as in §2, with one difference for this task (next point): a psychologist, a psychoanalyst without a medical role or a counsellor;
  or an experiment on people's minds or behaviour, whoever does it.
- `mind_not_stated`: the same acts by somebody whose profession the dialogue leaves open. **Here, and against the wording of §2, somebody called only
  "therapist", "shrink", "analyst's office", "doctor" or the like, with nothing that tells a psychiatrist from a psychologist, goes in this kind.**
  Never guess from the manner of the sessions. What does tell: the word itself, a hospital post in psychiatry, prescribing drugs or committing
  a patient (psychiatrist), a degree in psychology.
- When two people of different professions do such acts, judge each kind by the acts of its own people. The acts of one person go in one kind
  only, unless the person both treats as a psychiatrist and experiments on minds.
- None of the three: a psychologist or a psychiatrist who only helps the police to catch somebody or only gives an opinion about an absent
  person; madness, grief or an illness of the mind that nobody treats, assesses or confines; a friend's or a priest's advice; magic, or reading
  minds by a power; somebody of these professions who does none of the work in the story; treating the body.
- An impostor who treats people as a psychiatrist or a psychologist counts in the kind of the profession pretended; say so in `people`.
- List what the story shows or tells as having been done, also when it was done before the story begins.

Do not judge whether an act is good or bad, or the people who do it: that is not asked, and it must not move your answer.

**The people.** List everybody who does such acts, the main ones first (at most five), each with:
- `profession`: `psychiatrist`; `psychiatric_staff` (nurses, attendants, or an institution with nobody in particular); `psychologist`;
  `psychoanalyst`; `counsellor` (school, marriage, grief, addiction counsellors, social workers who counsel); `therapist_only` (called therapist and
  nothing more); `other_scientist` or `other` (who experiments on minds and is none of these); `not_stated`.
- `words`: the words of the dialogue that say the profession, quoted, or `none`.
- `kind`: the kind of act the person's acts are counted in.
- `does`: one or more of `treats`, `assesses`, `confines`, `experiments`.

**Your works (8):**
- tt18292080 — Higher Power (2022), episode 2.4 of That Damn Michael Che — `cache/dialogues/tt18292080.txt`
- tt1144146 — La marque jaune (1997), episode 1.2 of Blake and Mortimer — `cache/dialogues/tt1144146.txt`
- tt0993921 — Six of One (2008), episode 4.2 of Battlestar Galactica — `cache/dialogues/tt0993921.txt`
- tt3667792 — Natural Selection (2016) — `cache/dialogues/tt3667792.txt`
- tt0084464 — Pandemonium (1982) — `cache/dialogues/tt0084464.txt`
- tt1039085 — Episode #1.36 (2005), episode 1.36 of In Therapy — `cache/dialogues/tt1039085.txt`
- tt2289920 — Justice Is Mind (2013) — `cache/dialogues/tt2289920.txt`
- tt0072401 — Where the Lilies Bloom (1974) — `cache/dialogues/tt0072401.txt`

**Write**, in `runs/shared/run_m/reading/reading-r319-c1/` only, one `<imdb_id>.mind.json` per work (valid JSON, no null):
{"imdb_id": "tt…",
 "is_fiction": "yes" | "no",                       // no: documentary, stand-up, concert, talk show, a recorded commentary on the film. A drama on a real life is fiction
 "file": "right" | "wrong" | "partly" | "unreadable", // is it the dialogue of this title? partly: two works joined, or a commentary mixed in
 "story": "two or three sentences",
 "psychiatric": {"relevance": "central" | "relevant" | "mention" | "none", "content": "one line: who does what, and what would change without it; or none"},
 "psychological": {"relevance": "central" | "relevant" | "mention" | "none", "content": "the same, or none"},
 "mind_not_stated": {"relevance": "central" | "relevant" | "mention" | "none", "content": "the same, or none"},
 "people": [{"who": "name or role", "profession": "…", "words": "…", "kind": "psychiatric" | "psychological" | "mind_not_stated", "does": ["…"]}], // [] when none
 "genetic": "central" | "relevant" | "mention" | "none",
 "sure": "yes" | "no",                             // no when a careful reader could move any of the three between relevant and mention, or between mention and none,
                                                   // or could put the acts in another kind
 "doubt": "the question, or none",
 "evidence": ["up to four lines quoted from the dialogue"]}

Helper files only in `runs/shared/run_m/reading/reading-r319-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 80 words: works read, how many have one of the three kinds central or relevant, the hardest call.
