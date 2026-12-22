# Feedback, facts-b13-c1

Works: tt6704606, tt5981944, tt5258074, tt6034774, tt11580602.

## (a) Rules that were unclear

- **Self-experiment that edits a genome: `use` or `modify`** (tt11580602, "have been injecting each
  other with the experimental treatment through the brain stem"). Key A2 gives `modify`; the hard case
  "a trial or self-test of a treatment" gives `use`. I followed the hard case. In tt5981944 the machine
  that rewrites Yelena's DNA is also untested, but it is presented as the cure and not as a trial: I
  coded `modify`, `experimental: yes`. The line between the two is thin.
- **Transfusion that works because of whose blood it is** (tt5981944, "she requires blood transfusions
  from Michele and Natasha"). §5.4 makes transfusions ordinary medicine unless the story makes them
  genetic. I coded `care`, technique `none`, `by_heredity: yes`.
- **A genetic claim that proves false** (tt6034774, "The Hamanaro strand was a lie"). `reveal` is for
  telling, `conceal` for falsifying; the sheet does not say what to do when the speaker's knowledge is
  not stated. I coded `reveal` with stance `for`.
- **Backstory in a story told from a later frame** (tt6034774, Lexi tells Eva how it began). "Before the
  first scene as told" would make the whole film backstory. I marked only what precedes the inner story.
- **A villain left to die and also used as cover** (tt5258074, "the team abandons him to the creature").
  `care` stopped or `damage`: I coded `care` stopped.
- **`substitute`**: §5.6 does not say whether it takes a `topic` (tt11580602, Ambrosia posing as Sue).
- **Consent of a dead person whose DNA is tested** (tt11580602, the test on Brad): I wrote `no_one`.

## (b) Values needed and not in the lists

- Relation `ancestor_of`: Judas and the last descendant (tt6034774); in `proposals`. I used
  `genetic_parent_of`.
- A purpose for freeing or raising a being (tt6034774, the sacrifice that frees Samyaza): I used
  `material`.

## (c) Where the sheet did not decide, most important first

1. `use` or `modify` for untested gene editing on oneself (tt11580602, action 6; tt5981944, action 9).
2. `access` when only a few captives or one coerced person are used and ordinary people never meet the
   intervention: `imposed` or `not_applicable` (tt6704606, tt5981944, tt11580602). I coded `imposed`.
3. Reveal or falsify, for a genetic claim that is a lie (tt6034774, action 2).
4. Who made a pathogen when the files name a laboratory and an expert but never join them (tt6704606,
   action 1).
5. A DNA test done by a device in ordinary use, the DNA-coded weapons (tt5258074, action 4).

## (d) Units of series too thin to code

None: no work here is coded in units. The two episodes, tt6704606 and tt11580602, are single works.

## (e) Minutes per work

Read from the clock between validator runs, 22:08 to 22:15 on 2026-12-21; the first includes reading
the sheet, and the split between the second and the third is an estimate.

| Work | Minutes |
|---|---|
| tt6704606 | 1.5 |
| tt5981944 | 1.2 |
| tt5258074 | 1.1 |
| tt6034774 | 1 |
| tt11580602 | 1 |
