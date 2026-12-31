# Feedback, facts-b01-c1

## (a) Rules that were unclear

- **Role of a woman inseminated or given an embryo** (tt0053200, "Artificial insemination of Mary by Dr. Cameron"). The key, "first that fits", gives `affected`; the examples give `source`. I followed the examples. With a donor's egg I used `carrier` (tt5536610, transfer to Rachel).
- **A partner's signed consent** (tt0053200, "with Mark's signed consent"). His body is not used, so the consent rule leaves him out, although the trial turns on his consent. It is only in the evidence.
- **`by_heredity` when a child is rejected or wanted for its parentage** (tt0053200, "the child will never be his"; tt2209159, "half Tucker and half Pritchett"). "Origin" and "lineage" suggest `yes`, which makes the act genetic; the settled fields have genetics only as a mention. I coded `no` in both.
- **A foetus moved to an artificial womb** (tt0074475). It exists already, but the hatchery example makes it a `create`.
- **A plan called off** (tt2209159). §5.2 gives a stopped act, A7 a `halt` of its own. I coded both, which may count one event twice.
- **The surgery that serves an IVF** (tt5536610, testicular sperm extraction). S5 merges it into the IVF; S1 (c) would admit it as `medical`.
- **`practice_status` with agent `not_stated`** (tt5536610 action 1, tt1621426 action 1). The validator warns that there is no human agent; the sheet says that an unnamed person is one. I kept the values.
- **`halt` by someone who is no scientist** (tt0074475, Victoria destroys the records). The sheet suggests `not_applicable`; the validator refuses it. I wrote `unheard_of`, the status of the practice ended.
- **`medical_research` beside `reproductive`** (tt0074475 actions 6, 7, 12, 18). The validator warns; I kept both, because the foetus is grown outside the womb as an experiment.

## (b) Values needed and not in the lists

- `social_axis`: sexual orientation (tt2209159; in `proposals`).
- `argue` has no topic for urging a personal course that is neither an idea nor a practice (tt1621426, Clyde asks Linda to run away with him). Left out.

## (c) Where the sheet did not decide, ranked

1. `by_heredity` for a child rejected or wanted for its parentage.
2. `create` or `care`/`use` for a foetus that already exists.
3. A called-off plan: one action or two.
4. Role and consent of the partner and of the woman treated.
5. How far a road story or a trial follows from an act of a field (S1 c): in tt1621426 the robbery, the beating and the shot are left out; in tt0053200 the trial is coded.
6. Accidents with no act of a field: the slap and the crash (tt0053200) coded as Mary's `damage`; the run-over dog (tt0074475) not coded.

## (d) Units too thin to code

None: no work was coded in units.

## (e) Minutes per work

Approximate, from the clock (about 9 minutes in all):

| Work | Minutes |
|---|---|
| tt0053200 | 2 |
| tt0074475 | 2.5 |
| tt5536610 | 1.5 |
| tt1621426 | 1.5 |
| tt2209159 | 1.5 |
