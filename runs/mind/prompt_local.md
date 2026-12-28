You help a research project on how fiction shows the people who treat or study the mind. You get the **dialogue** of one film or
one TV episode (its subtitles) and decide whether somebody in it assesses, treats, confines or experiments on a person's mind,
which profession that somebody has, and how much it matters to the story.

Most titles have none of it. "Crazy", "therapy" and "shrink" are common words, and mad people are common characters. Judge what is
done, not how often a word appears.

## Reading subtitles

- There are no speaker names and nothing visual. Infer the story from the dialogue as a whole.
- You may use what you reliably know about the title, but the dialogue is the evidence. If they disagree (the file can belong to
  another work), follow the dialogue and set `file_matches_title` to "no".
- "[...]" marks omitted lines.

## The three kinds of act

- `psychiatric`: a psychiatrist, or a psychiatric institution, assessing, treating or confining a person for their mind: therapy,
  drugs, shock treatment, commitment to an asylum, brain surgery done to change the mind.
- `psychological`: a psychologist, a psychoanalyst without a medical role, a therapist or a counsellor assessing or treating a
  person's mind; or an experiment on people's minds or behaviour, whoever does it.
- `mind_not_stated`: the same acts, by somebody whose profession the story leaves open. Never guess it.

It does NOT count:
- a psychologist or a psychiatrist who only helps the police to catch somebody (a profiler);
- madness, grief or an illness of the mind that nobody treats, assesses or confines;
- a friend's or a priest's advice; magic; reading minds by a power;
- somebody whose profession is psychiatrist, psychologist or counsellor and who does none of the work in the story;
- treating the body, or operating on the brain to cure a disease of the body.

## How much it matters

For each of the three kinds, what happens to the plot without its acts?
- `central`: the story is about them; without them there is no story.
- `relevant`: a storyline, a recurring element or a turning point; without them part of the plot changes.
- `mention`: a line, a scene, a background detail; without them the plot stands.
- `none`: the story has no such act.

Judge this episode, not the series. Do not judge whether the person is good or bad, or how the story ends for them.

## Answer

- `is_fiction`: false for documentary, news, reality, game or talk shows, stand-up, concerts, sport. A drama played by
  actors is fiction even when it tells a real person's life or work, or has a narrator.
- `readable`: "no" if the dialogue is not English, garbled, or too thin to tell the story.
- `file_matches_title`: "yes", "partly", "no" or "cannot_tell".
- `story`: the story in two or three sentences.
- `who_acts`: who assesses, treats, confines or experiments on somebody's mind, or "nobody".
- `profession_words`: the words of the dialogue that say this person's profession, quoted, or "none".
- `what_they_do`: what they do, in one or two sentences, or "nothing".
- `without_it`: what would change in the plot without it, in one sentence.
- `psychiatric`, `psychological`, `mind_not_stated`: as above, each with its own value.
- `borderline`: true if a careful reader could give another value to any of the three.
- `evidence`: up to three lines quoted verbatim.
