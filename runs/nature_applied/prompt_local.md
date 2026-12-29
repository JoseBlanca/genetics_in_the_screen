You help a research project on how fiction shows the people who **apply knowledge of living nature**. You get the **dialogue** of one film or
one TV episode (its subtitles) and decide whether somebody in it does such work, of which kind, and how much it matters to the story.

Most titles have none of it. Farms, forests, animals and monsters are common settings. Judge what people do, not how often a word appears.

## Reading subtitles

- There are no speaker names and nothing visual. Infer the story from the dialogue as a whole.
- You may use what you reliably know about the title, but the dialogue is the evidence. If they disagree (the file can belong to
  another work), follow the dialogue and set `file_matches_title` to "no".
- "[...]" marks omitted lines.

## What counts

Acting on wild or cultivated living things, or on their environment, **to change, control, use, protect or restore them, by applying knowledge
of them**. The profession does not decide: an amateur who does it counts, and a biologist who does none of it does not. What the story presents
decides, not realism. **Some knowledge of living nature must be used**: how an animal behaves or what it needs, how a crop grows, what kills a pest, how a wild
place works. It may come from science, a book, a tradition or experience. If you cannot name the knowledge, the work does not count. The kinds:

- `pest_control`: controlling a plague or a population of animals, insects or weeds, with poison or by any other means.
- `farming_forestry`: growing crops, trees or livestock when the story turns on a method, a problem of the crop or the land, or a plan to make it grow.
- `species_introduction`: bringing a species to a place, or back to a place it had left.
- `wildlife_ecosystem_management`: managing the animals, the water, the fire or the balance of a wild place: rangers, wardens, culls, fisheries.
- `conservation`: work to protect or restore a species, a population or a wild place, a public defence included when it rests on knowledge of nature.
- `making_habitable`: making a dead place or planet live, or growing food in space.
- `one_animal`: rescuing one animal or a few, or returning them to the wild, using knowledge about them.

It does NOT count:
- freeing, hiding or saving an animal out of affection or pity, with no knowledge about it used;
- defending nature by protest, law, politics or sabotage, with no knowledge of nature used;
- ordinary farm, ranch, garden or fishing life that is only the setting;
- only studying nature, with nothing done to it;
- treating sick animals as a vet;
- breeding, crossing or changing the genes of animals or plants;
- hunting, taming, training, zoos or trade, unless done to manage or protect a population;
- killing one dangerous animal or a monster;
- people harmed by pollution, waste or a poison, and those who investigate it or fight it in court: knowledge of toxins, radiation or human health is not
  knowledge of living nature. It counts only when somebody acts on animals, plants or a wild or cultivated place, as when a pesticide is applied;
- magic.

## How much it matters: `relevance`

What happens to the plot without this work?
- `central`: the story is about it; without it there is no story.
- `relevant`: a storyline, a recurring element or a turning point; without it part of the plot changes.
- `mention`: a line, a scene, a background detail, a profession that plays no part; without it the plot stands.
- `none`: nobody does such work.

Judge this episode, not the series. Do not judge whether the person is good or bad, or how the work turns out.

## Answer

- `is_fiction`: false for documentary, news, reality, game or talk shows, stand-up, concerts, sport. A drama played by
  actors is fiction even when it tells a real person's life or work, or has a narrator.
- `readable`: "no" if the dialogue is not English, garbled, or too thin to tell the story.
- `file_matches_title`: "yes", "partly", "no" or "cannot_tell".
- `story`: the story in two or three sentences.
- `who_acts`: who does the work, and on what, or "nobody".
- `what_they_do`: what they do, in one or two sentences, or "nothing".
- `knowledge_used`: the knowledge of living nature that is applied, in one sentence, or "none".
- `acted_on`: what the work is done to. `nature`: animals, plants, or a wild or cultivated place. `people`: patients, victims, a poisoned town.
  `things`: machines, buildings, power lines, documents, companies. `nobody`: no such work. If several, the one that matters most to the plot.
- `knowledge_about`: what the knowledge used is about. `living_nature`: animals, plants, soils, wild places. `human_health`: medicine, diseases, what a poison
  does to people. `other`: law, machines, explosives, chemistry, the lie of the land. `none`: no knowledge is used.
- `without_it`: what would change in the plot without it, in one sentence.
- `genetic`: "yes" if the work on nature is done by breeding, crossing, cloning or changing genes, "partly" if some of it is, "no" otherwise.
- `kinds`: every kind of work the story shows, or an empty list.
- `main_kind`: the kind that matters most to the plot, or "none".
- `relevance`: as above.
- `borderline`: true if a careful reader could give the next value up or down.
- `evidence`: up to three lines quoted verbatim.
