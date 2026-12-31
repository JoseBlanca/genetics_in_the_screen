# Proposal: a pilot to judge genetic research and its application apart

**Approved by the curator on 2026-12-28, with the recommended answer (a) to the four decisions below.** Run in `runs/activity_pilot/`. This file names the works and what is expected of them, so **no coder may read it**.

**Question.** Can coders judge the two activities separately from the summaries we already have, and how often do the two judgements differ?

## What the coder is asked

For each work, two answers, each with two or three sentences of reason that cite the scenes:

> How does the work, from its makers' point of view, portray (1) genetic **research**: seeking to find something out about heredity or genes, by study or experiment; and
> (2) the **application** of genetics: using genetic knowledge or technique, or beliefs about heredity, to get something done?
>
> `positive` · `mixed` · `neutral` · `negative` · `not_shown` (the work does not have this activity) · `cannot_tell` (it has it, but the summaries do not show how it is presented)

- Judge the activity, not whether its people are likeable, what they intend, or only how it ends.
- `neutral`: shown, and the work takes no side. It is not for missing evidence.
- An act that does both (testing a therapy on a patient) counts in both. Name such acts.
- The two answers may be equal or different; neither is expected.
- A series gets one pair for the whole. When its storylines disagree, say which and weigh them by their place in the series.

The coder reads the summary, its enrichment (both quote the dialogue), the dossiers of episodes and the coded facts. Not the entries, the earlier judgements, the warnings, the `results/` or this folder.

## Works: 30 (`pilot_works.csv`)

**10 chosen** to test whether the question works. They never enter a frequency.

| Tests | Works |
|---|---|
| research favourable, application troubling | *A Discovery of Witches*, *The Fast White Mouse*, *Skin*, *The Lottery* |
| application favourable, research troubling | *Light Years*, *Blade: Trinity*, *Mutant Ghost Wargirl* |
| which activity is it? | *Tekken* (an experimental therapy), *Jar City* (a database of a whole people's genes), *Children of the Damned* (tests that feed a decision to kill) |

**20 drawn at random** from the 311 other works with both activities (seed 20261228). They give a first idea of how often the two differ, and only a rough one: 5 of 20 would mean
anything from about 1 in 10 to 1 in 2.

## Steps

1. Two coders judge each work without seeing each other's answers; a third settles the differences.
2. The curator reads the chosen works and some of the random ones, in plain words, before any count.
3. Report for each activity positive, mixed, neutral, negative, `not_shown` and `cannot_tell`; the cross-table of the 20 random works; and how often the coders agree.

**Go on to all 320 works** if the coders give the same pair in at least three works of four (in medicine they did in 85% of 89 codings; the bar is a guess), few
answers are `cannot_tell`, and the curator agrees with the readings. If the two almost never differ in the random works, that is a finding too, and the full
recoding may not be worth it. The coders are the same model, so their agreement shows that the question is clear, not that the answers are right.

## Decisions of the curator (2026-12-28: (a) in all four)

1. **Where research ends.** (a) An act can count in both; (b) v1's rule, where every experiment is research only. *Recommended: a*, as decided for medicine (2026-12-26). Telling, hiding or stopping something
   would by itself be neither. Counts by activity would then not match those of `harm_problems/`.
2. **Harm from using a discovery.** Does it count against the research that made it possible? (a) Only when the work blames the research; (b) always. *Recommended: a*; with (b) the two
   answers could hardly differ. Example: in *Skin* the State misuses heredity and the film does not blame the geneticist.
3. **Application without a laboratory** (eugenic matchmaking, sorting people by descent). (a) It is application; (b) it is left out. *Recommended: a*, as the genetics sheet already counts
   eugenics without technology.
4. **The earlier judgement of genetics as a whole.** (a) It stays as it is, beside the new pair; (b) it is replaced. *Recommended: a*.

## After the pilot (the curator, 2026-12-28)

The curator agrees with the readings of the ten chosen works and of *Closer to God*, and adds two rules, now in `runs/activity_pilot/sheet_v2.md`:

5. **Trials on the way to a product** are research too when something is tried on people or animals to see what happens; the word "experiment" is not enough.
6. **When the ending reverses the rest of the story**, the ending prevails, unless the work still values what came before.

7. **A product being developed with no trial shown** is application only (*Blade: Trinity*).

The curator approved coding the other 291 works (2026-12-28), in `runs/activity/`.
