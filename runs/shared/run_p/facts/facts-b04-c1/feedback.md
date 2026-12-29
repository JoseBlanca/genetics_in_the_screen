# Feedback: facts-b04-c1

Works: tt0083001 Roar, tt0083801 Deadly Eyes, tt0086036 Of Unknown Origin, tt0087775 Nairobi Affair,
tt0091419 Little Shop of Horrors.

## (a) Rules that were unclear

- **Protecting animals from people (Nairobi Affair).** "Rick is sent to stop the killing of elephants and
  rhinos, follows carcasses and fresh trails": the sheet makes protecting a `care` of the population, but every
  step is done to the poachers (pursuit, gunfight). Coded `care` for the pursuit and `damage`, field `none`, for
  the shooting.
- **An unauthorised cull (Roar).** "Prentiss fails to get the committee to cull the lions but shoots many cats
  anyway": wildlife management, or shooting with no knowledge applied? Coded field `none`.
- **The end of a pest campaign by force (Of Unknown Origin).** "arms a baseball bat with nails and trap jaws":
  killing one dangerous animal is not of the field, yet it ends a campaign that is. Coded field `none`.
- **Forbidding a practice (Roar).** "there'll be no culling": `rule`, or a declined `damage`? The rule for
  declined acts names only tests, treatments and help. Coded `rule`; but the exterminator who leaves unpaid
  (Of Unknown Origin) is coded as a declined `damage`.
- **An animal grown by a feed (Deadly Eyes).** "the steroid feed had spawned the new breed" (Wikipedia), against
  "super rats are only stories" (dialogue). A drug does not make a being `altered`; a new breed does.
- **Refusing to help someone one had come to kill (Little Shop of Horrors).** Orin "suffocates while Seymour does
  not help". A declined help keeps the purpose of the help, so the `purpose` (`protect`) says the opposite of what
  he wants.
- **`cost_to_animal` of an animal used as the means (Of Unknown Origin).** "He takes in a stray cat, which the
  rat kills": the cat is neither the pest nor harmed by the person.
- **`practice_kind` on `reveal` and `discover`.** The sheet does not say that telling about a practice needs it;
  the validator asks for it.

## (b) Values needed that the lists did not have

- `practice_kind`: one plant or a few, the counterpart of `one_animal` (Little Shop of Horrors; in `proposals`).
- `act`: a threat or a blackmail (Mushnik in Little Shop of Horrors); coded `reject`.
- `profession`: public health inspector (Kelly in Deadly Eyes); coded `pest_controller`.

## (c) Places where the sheet did not decide, ranked

1. When force against animals or poachers is still `nature_practice` (Roar, Nairobi Affair, Of Unknown Origin).
2. The `origin` of animals changed by a feed, when the sources disagree (Deadly Eyes).
3. A sadistic treatment: `damage` or `care` with harm (Orin in Little Shop of Horrors).
4. The purpose of a deliberate refusal to help that is meant to kill (Little Shop of Horrors).
5. Which acts of a field that is only a mention are admitted by S1 (c): the library reading in Of Unknown Origin
   is coded, the search in books in Little Shop of Horrors is not.

## (d) Units too thin to code

No series among these works. Nairobi Affair is `coding_basis: thin`: no source tells the fate of Lee, of Simon
or of the poachers.

## (e) Minutes per work

By the clock, reading included; the reading of the sheets is counted in the first.

| Work | Minutes | Actions |
|---|---|---|
| tt0083001 Roar | 1.5 | 18 |
| tt0083801 Deadly Eyes | 1.6 | 20 |
| tt0086036 Of Unknown Origin | 1.0 | 13 |
| tt0087775 Nairobi Affair | 1.2 | 14 |
| tt0091419 Little Shop of Horrors | 1.4 | 19 |
