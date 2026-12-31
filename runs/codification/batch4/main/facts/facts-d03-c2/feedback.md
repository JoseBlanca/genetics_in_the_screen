# Feedback, facts-d03-c2

## (a) Rules that were unclear

- **`regime`, makers who are not human** (tt1663662, "the Kaiju are bioweapons created by an alien race"): "none by humans → `natural_only`" puts engineered weapons under `natural_only`. Coded so, with a doubt.
- **`regime`, one secret act in a world where the technique is ordinary** (tt2000353, "clones were primarily created for harboring body parts for their hosts"): `clandestine` wins for Callie's clone, and the ordinary use of clones is lost.
- **`regime`, a programme run openly by one state and hidden from its subjects** (tt3410834, the Bureau and Chicago): coded `clandestine`; the key does not say from whom the secret must be kept.
- **`halt` when the project ended is not a laboratory** (tt1663662, "detonates the Jaeger's reactor, sealing it"): coded `halt` with the technique of the Kaiju's making.
- **`discover` of a genetic fact by a non-genetic means** (tt1663662, the drifts): technique `none` or `unexplained`? Coded `none`. The same question arises for every `reveal` or `conceal` of a genetic fact; `none` was used throughout.
- **Origin of a being whose altered genome healed over generations** (tt3410834, Tris): neither "changed back to normal stays `altered`" nor "a being that inherits the change" covers the descendant. Coded `natural`.
- **`expression` when the parents predicted nothing** (tt2326574, the twins): `as_predicted` was used after the *Bad Seed* example, though the rule speaks of what the agent designed or predicted.
- **Fusion of beings** (tt5884052, "fusing humans with Pokémon"; Harry's mind in Pikachu): bodies change and no genome is named. Coded `modify` for the bodies, `care` for the mind.
- **Whose act it is when one mind occupies another's body** (tt5884052, Howard in Mewtwo): coded as Howard's alone.
- **Talk of God's making in a film that tests heredity** (tt2326574, "I'm just trying to be what He made me to be"): coded as `argue` on the heredity idea.

## (b) Values needed and not listed

- `purpose`: leading someone to a way of life or profession (tt2326574, raising Ryan to be a preacher). Proposed `vocation`; `reform` was used.
- `purpose`: winning a contest (tt2000353, the bowling tournament). `labour` and `replicate` were used; no proposal written.
- `act`: merging or separating two beings (tt5884052). `modify` was used; no proposal written.

## (c) Where the sheet did not decide, most important first

1. `regime` in the three cases above.
2. Fusion as `modify` or `damage`/`care` (tt5884052), which decides whether the climax counts as genetic.
3. `engineered` or `cloned` for beings that are both (Mewtwo, the Kaiju). `engineered` was used, with `clone` in `genetic_status`.
4. Origin of the "Pure" descendant of altered people (tt3410834).
5. `by_heredity` for a man who sings from what he was born with but does not know he is a twin (tt2326574, action 8): coded `yes`.

## (d) Units too thin to code

None: no work was coded in units.

## (e) Minutes per work

Approximate, from the clock at each validation; reading of the sheets not included.

| Work | Minutes | Actions |
|---|---|---|
| tt2000353 | 2 | 16 |
| tt1663662 | 2 | 12 |
| tt2326574 | 1 | 14 |
| tt3410834 | 1 | 18 |
| tt5884052 | 1.5 | 22 |

## Notes on the procedure

- The files were written with small scripts in `scratch/` (`h.py`, `w1.py` to `w5.py`); `quotes.py` checks that the quotes are verbatim in the dossiers. Four relation quotes in tt2326574 join two passages.
- The conflict sentence of each work was written after reading its dossier and before coding it. That of tt1663662 was saved only after the dossier of tt2326574 had also been read, because the first attempt to save it was refused. Its coding had already been drafted by then; the sentence is the one in that first attempt.
