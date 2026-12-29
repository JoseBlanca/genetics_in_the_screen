You are reader reading-r235-c1 in a project on fiction films and TV (project root: /Users/jose/analyses/film_and_genetics). For each work below you decide, from its
dialogue, whether somebody in it **applies knowledge of living nature**, of which kind, and how relevant that is to the plot.

**Read, and read only:**
1. `runs/shared/sheets/scope_check.md`: §3 (how relevant something is) and §4.1 (what counts as genetic). The rest of the sheet is for another task.
2. the dialogue file of each work. Read each one whole (in parts if it is long). It is a subtitle file: no speaker names, nothing visual.

Do not open any other file of the project, do not search the web, and do not download anything. You may use what you reliably know about a
title to follow the story, but the dialogue is the evidence.

**Most of these works have nothing of the kind.** Farms, forests, animals and monsters are common settings. Expect to answer `none` often.

**The activity, `practice`.** Three things are needed, all of them:
1. somebody **acts on** animals, plants, or a wild or cultivated place, to change, control, use, protect or restore them;
2. they **apply knowledge of living nature** in doing it: how an animal behaves or what it needs, how a crop grows, what kills a pest, how soil, water or
   a wild place works. It may come from science, a book, a tradition or experience. If you cannot name it in one line, the answer is `none`;
3. the story **shows or tells** this work being done, also when it was done before the story begins.

What is done decides, not the job title: amateurs and farmers count, and a biologist who does none of it does not. What the story presents decides, not
realism: invented species and other planets count when they are handled as living nature. Judge its relevance with the question of §3: what happens to the
plot without this work?

**Its kinds:**
- `pest_control`: controlling a plague or a population of animals, insects or weeds.
- `farming_forestry`: growing crops, trees or livestock **when the story turns on how it is done**: a method, a disease, a drought or a soil to overcome, a plan
  to make something grow. A farm, a ranch, a vineyard or a garden where people live, love, quarrel or lose their land is a setting: `none`, or
  `mention` when some of the work is shown.
- `species_introduction`: bringing a species to a place, or back to one it had left.
- `wildlife_ecosystem_management`: managing the animals, the water, the fire or the balance of a wild place: rangers, wardens, culls, fisheries.
- `conservation`: protecting or restoring a species, a population or a wild place. A protest, a lawsuit or a sabotage counts only when the defence rests on knowledge
  of nature that the story gives (what the species needs, what a study found).
- `making_habitable`: making a dead place or planet live, or growing food in space.
- `one_animal`: rescuing or raising one animal or a few, or returning them to the wild, **when knowledge about the animal is applied**. Doing it out of affection
  alone is `none`.

**Not `practice`:**
- only studying nature (it has its own answer, `study`); treating sick animals as a vet; hunting, taming, training, riding, zoos or trade, unless
  done to manage or protect a population;
- breeding or crossing to change animals or plants, cloning, changing genes: that is `genetic`;
- killing one dangerous animal or a monster; fighting monsters or aliens as enemies;
- people harmed by pollution, waste or a poison, and those who investigate it; medicines and poisons for people, also when they come from a plant;
- aliens who invade the Earth or change it for themselves;
- magic; weather, rocks, machines or the lie of the land by themselves; cooking; growing a drug only as a business, unless the story turns on how it is grown.

**`study`:** studying living nature in order to know it: watching, following, describing, collecting, classifying or testing animals, plants or their environment,
amateurs included; also fossils. A work can have both: judge each by itself.

Do not judge whether the work is good or bad, or how it turns out, or the people who do it: that is not asked, and it must not move your answer.

**Your works (8):**
- tt7778372 — The Junk Monster of Planet Crunkle/The Lost Empire (2017), episode 3.9 of Miles from Tomorrowland — `cache/dialogues/tt7778372.txt`
- tt1887473 — Reused Robot! (2011), episode 2.8 of Sid the Science Kid — `cache/dialogues/tt1887473.txt`
- tt11827686 — Endangered (2019), episode 1.10 of Bigfoot — `cache/dialogues/tt11827686.txt`
- tt26475205 — The Harvest Spirit/Speak From The Art (2023), episode 2.2 of Pinecone & Pony — `cache/dialogues/tt26475205.txt`
- tt9670282 — Zoombies 2 (2019) — `cache/dialogues/tt9670282.txt`
- tt11773378 — Akhanda (2021) — `cache/dialogues/tt11773378.txt`
- tt27004283 — Twelve Worried Persons (2023), episode 1.16 of So Help Me Todd — `cache/dialogues/tt27004283.txt`
- tt14778578 — Empathy Bonus (2022), episode 1.2 of The Peripheral — `cache/dialogues/tt14778578.txt`

**Write**, in `runs/shared/run_n/reading/reading-r235-c1/` only, one `<imdb_id>.applied.json` per work (valid JSON, no null):
{"imdb_id": "tt…",
 "is_fiction": "yes" | "no",                       // no: documentary, stand-up, concert, talk show, a recorded commentary on the film. A drama on a real life is fiction
 "file": "right" | "wrong" | "partly" | "unreadable", // is it the dialogue of this title? partly: two works joined, or a commentary mixed in
 "story": "two or three sentences",
 "practice": {"relevance": "central" | "relevant" | "mention" | "none", "content": "one line: who does what to what, and what would change without it; or none",
              "knowledge": "one line: the knowledge of living nature applied, or none",
              "kinds": ["…"],                      // every kind of the list above, [] when none
              "main_kind": "one of them, or none"},
 "study": {"relevance": "central" | "relevant" | "mention" | "none", "content": "one line, or none"},
 "genetic": "central" | "relevant" | "mention" | "none",
 "sure": "yes" | "no",                             // no when a careful reader could move `practice` between relevant and mention, or between mention and none
 "doubt": "the question, or none",
 "evidence": ["up to four lines quoted from the dialogue"]}

Helper files only in `runs/shared/run_n/reading/reading-r235-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 80 words: works read, how many have `practice` central or relevant, the hardest call.
