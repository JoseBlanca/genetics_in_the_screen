# Feedback, facts-b01-c1

Five nature-and-nurture works: tt0064285, tt0087365, tt0096386, tt0708779, tt2073016.

## (a) Rules that were unclear

1. **A baby swap** (tt0096386: "In a fit of rage, Josette swapped the newborn Groseille girl for the
   newborn Le Quesnoy boy"; tt2073016: "the two babies are switched by mistake"). The technique `swap`
   is defined as "nurture done `by_heredity`". A swap done from anger or by accident is not, so it is
   coded `by_heredity: no`, technique `not_applicable`: the act the whole story rests on is not marked
   as genetic. The act (`substitute` or `raise`) is not named by the sheet either; I used `substitute`.
2. **Upbringing by people who do not know, or do not care, about the child's birth** (Kala the ape in
   tt0087365, both families in tt0096386 and tt2073016, Endar in tt0708779). It is the nurture the
   work tests, but not done "because of" or "to test" heredity. I coded `raise`, `by_heredity: no`.
   "Or to test" could be read as the work's test, not the agent's.
3. **Works with no genetics named** (tt0064285, tt0087365). S1 (a) is met only through
   `by_heredity: yes`. The sheet does not say whether "a born idiot" or "he is human" counts as
   "what the patient inherits". I took it that it does, and `coding_basis: complete`, not `minor`.
4. **Taking in a child because he is one's own by blood** (tt0087365 the Earl; tt0096386 the
   Le Quesnoys; tt2073016 the mothers). I coded `accept`, `by_heredity: yes`, technique `none`, trait
   `kinship`. The exclusion "kinship as mere leverage" suggests this, but does not say it.
5. **`lineage`** for an ordinary noble heir (tt0087365): "royal blood" is an example, yet the story
   does not say that the line is biologically distinct.
6. **`regime` when the only intervention is a DNA identification** (tt0708779, tt2073016): "tests
   included" gives `normalised` and `universal`, although the story turns on descent, not on the test.
7. **Consent of the tested person** when the dossier says only that a DNA match was made: `not_stated`.

## (b) Values needed that the lists did not have

None proposed. The closest to a gap: keeping a child from the parent who claims him (tt0708779,
Picard not giving Jono back) is neither prison nor quarantine; coded `confine`.

## (c) Where the sheet did not decide, ranked

1. Technique and `by_heredity` of a swap that is not an experiment (tt0096386, tt2073016).
2. `by_heredity` of the upbringing the work tests when the rearers act for other reasons (all but tt0064285).
3. `borne_out` when the sources leave nature or nurture open: `mixed` or `open` (tt0096386), `mixed` or `no` (tt0087365, tt2073016).
4. How far to follow the story of a child between two families (S1 c and d): the shooting of the ape
   father, the river outing, the doctor's stroke were kept as ends of stories or direct consequences.
5. A religious ruling on who belongs to a people by descent: `rule` or `reject` (tt2073016).

## (d) Units too thin to code

None: no work is in units. tt2073016 states its resolution only in general terms.

## (e) Minutes per work

About one minute each, five in all (clock from 18:27 to 18:33). Only the start and end of tt0064285
were timed on their own; the other four are an average.

## Procedure

- The central conflict of each work was written after reading its dossier and before coding it.
- The validator was run after tt0064285 (two format errors, fixed) and then once for all five, not
  after each work.
- `scratch/` holds the scripts that wrote the files and a check that the quotes are in the dossiers.
  Two are not word for word: the two relations of John's parents (tt0087365) add "(JO does not know)",
  as the sheet asks for `secret_to_one`.
