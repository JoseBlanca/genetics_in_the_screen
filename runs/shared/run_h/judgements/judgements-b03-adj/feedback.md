# Feedback: judgements-b03-adj

Five works, 21 disagreements settled: 12 in tt0076361, 3 in tt0080966, 2 in tt0083863, 4 in
tt0084673, none in tt0086978. The analysts agreed on every carried value, override, fate,
`intervention_outcome` and `portrayal`.

## Disagreements that recur

1. **Which elements outside the minimum set are listed (7 cases; §6 "Also judged").** Analysts read
   "only when the work clearly endorses or condemns it" differently for repeated operations
   (tt0076361, 6 and 10), routine competent care (tt0080966, 6 and SH) and arguments with no field
   (tt0083863, 10; tt0084673, 12 and 14). I dropped all seven.
2. **Direction toward a second field when the fact coding names only one (6 of 7 direction cases;
   §9 D5, D7).** In a work with `medical` and `medical_research`, a lie, a cage or a protecting order
   serves a project that is both. One analyst extended the direction to both fields; the other
   followed the action's `field`. I followed the fact coding.
3. **A practitioner's abuse of office (tt0083863, 2).** A doctor reports a living child dead. D2c
   (hiding a diagnosis) gives 0, D7 gives 1. I chose 1.
4. **A retribution shown as deserved (tt0076361, 18 and 23; §6, §7).** `fate_just: yes` was agreed, but
   the act itself was `endorsed` for one analyst and `unmarked` for the other. I chose `unmarked`.
5. **A cure obtained by a crime (tt0076361, 20; §6).** "Merely side by side is `unmarked`" pulls against
   the appendix D row on good intentions and an unethical practice.
6. **Whom `weighs_people_first` covers in the `medical` record (tt0076361, CH and KA; §10).** "Those
   they treat" suggests the patient only, but the donors are operated on in acts coded `medical`.
7. **Where a change goes when its cause is not coded (tt0080966; §8).** The rule (last coded act before
   it in story time) is clear; one analyst placed it after a later act.

## Sheet changes that would prevent them

- §6: state whether an action with no field, outside the minimum set and cited by no entry, may be
  listed at all. Suggested: no, unless it is the only element that holds the work's view of a practice
  or person.
- §6: when a work repeats one operation, judge the main one and leave the repetitions out.
- §6: say that routine care that goes well is left out unless a scene praises it.
- §9, D5: "toward a driving field the fact coding does not give the action, `0`, unless the act's coded
  purpose names that field's work".
- §9, D2c: add "a false record or certificate made by a practitioner is an act of the practice: `1`".
- §6: a row for revenge on a wrongdoer: the deserved end goes in the fate; the act is `endorsed` only
  when the work shows the avenger as right to do it.
- §6: a row for a success built on a crime, `unmarked` or `condemned`, with one example.
- §10: say whether a donor or source counts among "those they treat" in the `medical` record.
- §4: a rule for a participant bearing both ways of a `WK` (Dr McCall, tt0084673): both analysts had to
  judge without one.

## Time

Not timed per work: the five were adjudicated together. From the first helper file to the passing
check, about 2 minutes by the file times, so under half a minute per work; the reading of the sheets
and of the first two works' files came partly before that and is not measured.

## Checks

`codify.py check`: 0 files with problems. A script of mine (`scratch/refs.py`) found every cited id,
action order, relation and conflict entry in the fact coding or the conflicts file.
