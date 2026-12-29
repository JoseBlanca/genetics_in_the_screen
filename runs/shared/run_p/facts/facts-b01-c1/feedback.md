# Feedback, facts-b01-c1

## (a) Rules that were unclear
- **Knowledge applied against an animal's keeper** (tt0029602, "Ranchers led by Thad Morgan, who says sheep ruined him once, go to Thorpe's place"). The ranchers act on what they know sheep do to grass, but by threat. §2.1 does not say whether this is `nature_practice` or a feud. Coded as the field.
- **Consent of an animal in a veterinary act** when the owner is the one who acts (tt0029602, the flock examined by Sandra; tt0055793, Red ordered put down by Haggin). "The owner is proxy" and "an agent is never proxy for its own act" meet; I took `no_one`. For wild animals (tt0043682, the suspected rinderpest) there is no owner, and the `not_applicable` rule names only the nature fields.
- **A request refused by the maker** (tt0054033, "He refuses to feed it further"). §5.2 gives `reject` for a maker and its product, and "declined help" gives the act declined, `stopped`.
- **An order nobody carries out** (tt0055793, "Haggin orders him put to sleep"): is the agent whoever orders, or the servant who would have done it?
- **`practice_status` when a lay person ends a practice** (tt0043682, Mannering bribes the guards). The sheet gives `not_applicable` for an attack by someone who is no scientist; the validator asks for a value on a `halt` of the field. I wrote `new`, the status of the park.
- **`practice_kind` on `reveal` and `conceal`**: the sheet does not say; the validator requires the kind.
- **A practitioner's profession for an opponent of the practice** (tt0043682, Mannering): the validator requires one; `other` says little.

## (b) Values needed and not in the lists
- `purpose`: to bring water to land and make it productive (tt0053177; proposal `make_productive`).
- `technique`: crossing two species by hand (tt0054033; `selection` used).
- `expertise`: someone trained in farming who is neither scientist nor lay (tt0029602, Sandra).
- `relation`: maker or grower of a being (tt0054033; `rearing_parent_of` used).
- An act for staying put or refusing to leave (tt0053177, Grygori; `argue` used).
- `practice_kind`: raising one plant (tt0054033; `farming_forestry` used).

## (c) Most important places where the sheet did not decide, ranked
1. tt0043682: Payton keeps the park, but no source says who decided it. A stated ending must have an action, so action 21 is a `rule` with agent `not_stated`.
2. tt0053177: consent of the villagers and `access` (`imposed` against `universal`) for a public work that drowns homes for everybody's good.
3. tt0054033: origin of the plant (`contested`: a cross, or a gardener's seeds), and whether to code the cross when `genetic` is only a mention.
4. tt0055793: whether tracking and feeding lost kennel dogs is `nature_practice` at all; and the lion scene, off the thread but needed for Rene's ending.
5. tt0054033: the dentist who pulls teeth to get even (`damage`, field `medical`), and the false dentist's drilling (`care`).
6. tt0043682: `defends_nature` when the defender works from experience and studies the animals only in passing.

## (d) Units too thin to code
None: no work is in units.

## (e) Minutes per work
Approximate, from the clock between validator runs; reading one work overlapped with coding the one before.

| Work | Minutes |
|---|---|
| tt0029602 | 2 |
| tt0043682 | 2 |
| tt0053177 | 1 |
| tt0054033 | 1 |
| tt0055793 | 1 |

The files were written from short records in `scratch/`. All quotes were compared with the dossiers and enrichments (source tags aside): none differs.
