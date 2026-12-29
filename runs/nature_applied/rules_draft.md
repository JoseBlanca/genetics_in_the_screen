# Applied knowledge of living nature: draft of the rules (2026-12-28)

Not in force. It becomes part of the shared sheets only after the curator has seen what the search finds. Coders do not read this file.

**Why.** The comparison has people who seek knowledge of nature, and nobody who applies it (`results/why_they_fear_us/v1/harm_problems/`). This group is the closest one to
genetic technology: people who intervene in living nature without genes.

## Agreed by the curator (2026-12-28)

- In: pest control and pesticides; farming and forestry; introducing or reintroducing species; managing wildlife and ecosystems; conservation.
- Vets apart: they treat patients, as doctors do. Breeding and crossing out: they overlap with genetics. Genetic work of any kind out.
- Chosen by what is done, never by how it turns out.
- The curator expects mostly conservation.
- **What is studied is the application of biological knowledge** (the curator, 2026-12-28). So rescuing a single animal is in only when knowledge about the animal is applied,
  and defending nature by protest without using biological knowledge is out.

## The definition

`nature_practice`: **acting on wild or cultivated living things, or on their environment, to change, control, use, protect or restore them, by applying knowledge of them.**
Profession does not decide; amateurs count.

| Case | Rule |
|---|---|
| ordinary farm, ranch, garden or fishing life | out: the work is only the setting **[proposed]** |
| farming that turns on a method, a problem of the crop or the land, or a plan to make it grow | in **[proposed]** |
| hunting, taming, training, zoos, trade | out, unless done to manage or protect a population **[proposed]** |
| killing one dangerous animal | out; controlling a plague or a population is in **[proposed]** |
| rescuing or returning to the wild one animal | in only when knowledge about the animal is applied (its needs, its behaviour, how to teach it to live wild), marked `one_animal`; freeing it out of affection alone is out [curator, 2026-12-28] |
| defending nature by protest, law or sabotage | out without biological knowledge [curator, 2026-12-28]; in, as `conservation`, when the defence rests on it (what a species needs, what a study found) **[proposed]** |
| a pesticide or a pollutant | in when somebody applies it to living nature; industrial pollution by itself is out **[proposed]** |
| making a dead planet live, growing crops in space | in, marked by its kind **[proposed]** |
| aliens who invade or transform the Earth for themselves | out: they are invaders, not people who apply knowledge of nature (*Man of Steel*, *The Arrival*, *Juvenile*) [curator, 2026-12-28] |
| livestock disease fought in the herd (vaccination, culls, quarantine) | in, as farming or pest control: it protects herds, it does not treat a patient (*Men of Little Faith*, *And Then Come the Nightjars*) [curator, 2026-12-28] |
| the knowledge is thin but named (a tree gives oxygen and houses animals) | in when the readers accept it (*Old Mr. Oak*, *Twin Peaks* 2.17); no work is taken out by hand [curator, 2026-12-28] |
| magic | out **[proposed]** |
| study and practice in one work | in both lists, judged in each by that activity, as in decision 8 of `runs/medical/decisions.md` **[proposed]** |

## Kinds

Each work gets the kinds it shows and one main kind: `pest_control`, `farming_forestry`, `species_introduction`, `wildlife_ecosystem_management`, `conservation`, `making_habitable`,
`one_animal`. The knowledge applied is noted for each work; when nobody can name it, the work is out.

**Why the kind matters.** If most works are conservation, the group shows people *protecting* nature, and a good image would not answer whether *intervening* in nature is what
bothers people. The results would then be read apart: conservation, and the rest (which changes or controls nature). Whether to draw the two in fixed numbers is decided with
the counts of the search, before anything is coded.

## Overlap with what is coded

26 of the 99 naturalists' works have `defends_nature: yes`. By the curator's rule every act of a naturalist's study is research, protecting included; that stays. Those works
can come up in this draw too, and would then be judged a second time, by their practice.

## Steps

1. Word search over the collection (`scan_applied.py`), checked with known films (`check_search.py`).
2. The local model tries the prompt on the known films, then reads a random sample of the draw. Its verdicts are a first reading, not the list.
3. The curator sees the counts by kind and relevance, and decides the open points and whether the batch is made.
4. Only then: second readings, the list, the field in the sheets, a trial and the coding, after the psychiatrists and psychologists.

## The local model as first reader (tested 2026-12-28 on known films, `test_known*.jsonl`)

It kept every known film that belongs, and let in some that do not: people poisoned by pollution (*Erin Brockovich*), sabotage with no knowledge of nature (*Woman at War*,
*The East*). It also calls nearly everything `central`. So its counts are an upper limit: whatever it lets in needs a second, better reader before any count of
relevance or kind is used. Genetic work it marks `genetic: yes` is left out by `is_applied` in `judge_applied.py`; `partly` stays in for the second reader.
