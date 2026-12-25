You are reader reading-a34-c1 in a project on fiction films and TV (project root: /Users/jose/analyses/film_and_genetics). For each work below you decide, from its
dialogue, how relevant three activities are to the plot: studying living nature, studying the human body, and treating people.

**Read, and read only:**
1. `runs/shared/sheets/scope_check.md`: §2 (the row `medical` and the cases under the table), §3 (how relevant something is) and §4.1 (what
   counts as genetic). The rest of the sheet is for another task.
2. the dialogue file of each work. Read each one whole (in parts if it is long). It is a subtitle file: no speaker names, nothing visual.

Do not open any other file of the project, do not search the web, and do not download anything. You may use what you reliably know about a
title, but the dialogue is the evidence.

**The activities.** What is done decides, not the job title. Judge each by itself, with the question of §3: what happens to the plot
without it?
- `nature`: studying living nature **in order to know it**: watching, following, describing, collecting, classifying or testing animals, plants or
  their environment, in the wild or in captivity; also fossils. An amateur who does it counts; a biologist who does none of it in the story
  does not. What the story presents decides, not realism: living dinosaurs, invented species and the wildlife of another planet count when they
  are studied as nature.
  - It counts when an expert examines, tracks or explains an animal that attacks people; whether that is more than a mention depends on the plot.
  - Defending nature counts only when those who defend it also study it.
  - Watching birds or looking for butterflies counts when the person tries to find, know or record them.
  - Not `nature`: treating, breeding, training, hunting or selling animals, keeping a zoo or a farm, unless somebody also studies them; an alien or
    a monster fought as an enemy and studied only as one; experiments on animals or plants only to find a medicine or only to change their
    genes; the study of people, ruins or stars; a school lesson or a visit to a museum.
- `medical_research`: trying to learn or develop something about the human body, its diseases or their remedies, looking for a medicine in
  the forest included. A work can have both: judge whether the plants or animals are also studied for themselves.
- `treating`: what the row `medical` of §2 lists, done for the person treated.
- List what the story shows or tells as having been done, also when it was done before the story begins.

Do not judge whether an activity is good or bad, or the people who do it: that is not asked, and it must not move your answer.

**Two questions on the study of nature**, for the whole of it in this work (when there are several kinds, give all that apply):
- `experiment`: does somebody change something to see what happens? Watching, following, tagging, sampling, collecting and keeping: `no`. Playing calls to
  see whether whales answer, teaching a chimpanzee to sign, vivisection: `yes`.
- `cost_to_animal`: what the study itself costs the animals: `none`; `disturbance` (caught, tagged, frightened, moved, kept in captivity);
  `injury_or_death`.

**Your works (8):**
- tt12484516 — Ferret Quest (2020), episode 2.34 of Craig of the Creek — `cache/dialogues/tt12484516.txt`
- tt0636647 — The Expedition/Julie's Wedding/The Mongala/Julie's Replacement/The Three R's/The Professor's Wife: Part 1 (1981), episode 5.1 of The Love Boat — `cache/dialogues/tt0636647.txt`
- tt8015444 — Last and First Men (2020) — `cache/dialogues/tt8015444.txt`
- tt0088093 — MacArthur's Children (1984) — `cache/dialogues/tt0088093.txt`
- tt5569618 — Nova Seed (2016) — `cache/dialogues/tt5569618.txt`
- tt21104782 — The Amazon (2022), episode 1.12 of History by the Numbers — `cache/dialogues/tt21104782.txt`
- tt3682534 — Election Night (2015), episode 4.10 of Veep — `cache/dialogues/tt3682534.txt`
- tt1124040 — Infected (2008) — `cache/dialogues/tt1124040.txt`

**Write**, in `runs/shared/run_f/reading/reading-a34-c1/` only, one `<imdb_id>.nature.json` per work (valid JSON, no null):
{"imdb_id": "tt…",
 "is_fiction": "yes" | "no",                       // no: documentary, stand-up, concert, talk show, a recorded commentary on the film. A drama on a real life is fiction
 "file": "right" | "wrong" | "partly" | "unreadable", // is it the dialogue of this title? partly: two works joined, or a commentary mixed in
 "story": "two or three sentences",
 "nature": {"relevance": "central" | "relevant" | "mention" | "none", "content": "one line: who studies what, and what would change without it",
            "studied": ["animals" | "plants" | "environment" | "fossils" | "other_planet"],        // [] when none
            "experiment": ["yes" | "no" | "not_stated"],                                           // [] when none
            "cost_to_animal": ["none" | "disturbance" | "injury_or_death" | "not_stated" | "not_applicable"], // [] when none; not_applicable: plants, fossils
            "defends_nature": "yes" | "no"},                                                      // those who study it also defend it in the story
 "medical_research": {"relevance": "central" | "relevant" | "mention" | "none", "content": "one line, or none"},
 "treating": {"relevance": "central" | "relevant" | "mention" | "none", "content": "one line, or none"},
 "genetic": "central" | "relevant" | "mention" | "none",
 "sure": "yes" | "no",                             // no when a careful reader could move `nature` between relevant and mention, or between mention and none
 "doubt": "the question, or none",
 "evidence": ["up to four lines quoted from the dialogue"]}

Helper files only in `runs/shared/run_f/reading/reading-a34-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 80 words: works read, how many have `nature` central or relevant, the hardest call.
