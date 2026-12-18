# Feedback, fact-p2-b10-c1

Disclosure: before coding I opened the first 80 lines of `code/validate_coding.py` (its docstring and value lists), which is not on the read list. Nothing else outside the listed files was opened.

## (a) Unclear rules

1. **Sperm donation: transmit or create** (Spermicide, tt3512956): "Glen donated sperm for about three years in the 1980s and has many anonymous donor children". A1 says `transmit` is for "ordinary descent with an inherited variant the story cares about" and `create` for IVF and the like. The §5.2 donor rule ("the `create`, donor `source`... a donor paid is also an agent, with his motive") points to `create`. S10 (`transmit`, nonvolitional when the risk was unknown) points the other way. I coded `transmit` {assisted_reproduction}, nonvolitional. As a result Glen's money motive is lost.
2. **What `backstory` means for events after the opening flashback** (Maximum Ride, tt0825283): the film opens on the rescue flashback, and Ari's conversion into an Eraser happens after that in story time but is never shown. "before the first scene as told" leaves open whether the first scene is counted in telling order or in story-world order.
3. **A transforming pathogen given on purpose** (Potato Salad, tt4404474): "Leo himself infected his schoolmates at the school ball with a comparatively harmless zombie virus, hidden in the minced-pork hedgehog". Should this be `modify` {contagion} by Leo, or `free` with the students as the exposed population? A2 and the near-miss table point to `modify`; the "released pathogen" row points to `free`. I coded `modify`.
4. **A product's ID-like genetic content that is not its heredity** (Man of Steel, tt0770828): "the DNA of a billion people... bonded within his son's individual cells". I was unsure whether the infusion makes Kal-El a genetic product with some `genetic_status`.

## (b) Values needed and not in the lists

- `genetic_status`: a being that carries other beings' genetic material stored in its cells (Kal-El and the Codex). I coded `none` and wrote a proposal (`genetic_archive`).
- `kind`: none of the values says "presented as partly animal without a stated genome mix" (the Flock's wings, the Erasers). I used `contested` + human, animal, with hybrid `not_stated`.

## (c) Where the sheet did not decide, ranked

1. Pathogen works with no heredity (Arrow, Potato Salad): how far S1(e) reaches. The framing of Kraemer and the police arrest (Potato Salad) and the duel that kills Ra's (Arrow) are on the thread only through (c) and (d).
2. Man of Steel: whether the xenoforming World Engine and the final fight are on the thread. They follow directly from the discovery that the Codex is in Clark's cells, but they are superhero action.
3. Nature-nurture ideas where the work leaves heredity open (Spermicide: Polly's paternity, "I learned it from you!", kind Annie): `borne_out` `mixed` versus the dossier's "the film favours heredity".
4. Expertise of a lay maker of a virus (Leo): `lay` or `scientist`.
5. Whose `consent` counts when only one character claims it (Ari's "choice" to become an Eraser).

## (d) Units of series too thin to code

None: all five works are single films or episodes, coded whole.

## (e) Minutes per work (wall clock, including reading)

- tt0770828 Man of Steel: about 10
- tt3512956 Spermicide: about 6
- tt4006604 Arrow "My Name Is Oliver Queen": about 4
- tt4404474 Potato Salad: about 3
- tt0825283 Maximum Ride: about 5
