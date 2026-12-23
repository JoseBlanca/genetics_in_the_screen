# Feedback, facts-b19-c1

Work: tt0158772 Hades Project Zeorymer (one storyline, 29 actions).

## (a) Unclear rules
- **S6, one participant per will, when a dead person's personality takes over another's body.** "During the battle his persona changes to that of Masaki Kihara" (episode 1 dossier). I coded the persona as Kihara (KI) and the body as Masato (MA), so a man killed in action 5 acts again from action 11. The sheet does not say whether this is one participant or two, nor how to write his `story_end`.
- **§5.4, a non-genetic act done because of a clone's origin.** The personality is installed by a machine ("programmed" on entering the cockpit, episode 3), but only because the boy is the registered clone. I coded `use`, `by_heredity: yes`, technique `none`, which makes it genetic.
- **§4.1 `origin` of an android.** Miku was made by Kihara, but not genetically. `engineered` reads "designed from the start"; the "not technology" clause is written only for `altered`. I used `not_applicable`.
- **G6 for a being that first appears as a zygote.** Masato is stolen as a zygote and is a person for the rest of the series. I coded `unborn`, `non_sentient`, with changes after action 6. The pilots and Yuratei, who are never acted on before adulthood, are coded as adults.
- **A7, when no laboratory or sample is destroyed.** The project ends because the clones that carry it end. I coded a `halt` (action 29).

## (b) Values missing
- None needed enough for a proposal. The closest gap is an act for taking over or overwriting a mind; `use` was the closest value.

## (c) Where the sheet did not decide, ranked
1. Kihara's persona as a participant apart from Masato: it decides the agent of all the killings and revelations of episodes 1 to 4.
2. An ending given only as "presumably dying with it" (Synopsis): coded as death for Masato, Miku and Yuratei, with a doubt.
3. Whether installing the personality is genetic.
4. Whether the end of Kihara's plan is a `halt` of its own.
5. Whether Kihara is the genetic source of the pilots: it rests on "nine clones of the same person".
6. `access`: `imposed` or `not_applicable` for a clandestine project whose only subjects are the beings made for it.

The two validator warnings (harm to a product in actions 1 and 2) were left: the dossiers show the planted flaws suffered (Ritsu's face, Yuratei's pain at her own ambitions).

## (d) Units too thin to code
None; the work is one storyline.

## (e) Minutes
tt0158772: about 5 minutes.
