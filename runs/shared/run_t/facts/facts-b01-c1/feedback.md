# Feedback of facts-b01-c1

## (a) Unclear rules
- **Poachers (§2.1, study or practice of nature).** tt0167203 ("asks for his men to guard it at night") and tt0301339 ("conclude that they are poachers"): the sheet leaves guarding from poachers out of `nature_practice` when no knowledge can be named, while the enrichments list these acts as the field's stories. I coded field `none` and kept them on the thread, but no clause of S1 clearly admits them.
- **Feeding a plant on people.** tt0054033 and tt0091419: the feeding is `care` of the plant by §5.2, the killings separate `damage` acts. The sheet does not say whether the bodies should also be patients of the feeding.
- **A practitioner who hurts for pleasure.** tt0091419, Orin: he does treat his patients, but for the pain. §5.2 has "meant to better" and "done to punish, subdue or be rid of"; neither fits. Coded `damage`.
- **Plan or refusal.** tt0091419, "plans to ... leave the plant to starve": "plans never carried out: not coded" against "declining: the act declined, `stopped`".
- **Killing a forest so that it returns.** tt0201517, the well: `damage` (A3), or `use` (changing a place).
- **`halt`.** When the plant or tree that is the whole project is destroyed, I coded the `damage` only, not also a `halt`.

## (b) Values missing from the lists
- `technique`: `crossing` (tt0054033, "a cross between a butterwort and a Venus flytrap"); I used `selection`. Entered in `proposals`.
- `defies`: a parent's or guardian's order (tt0167203, "against his mother's order"; tt0301339, "orders him to stay"); I used `warning`.
- `claim`: an idea about how wild animals behave towards people (tt0301339); I used `practice`.
- `purpose`: giving pain for its own sake (tt0091419); I used `not_stated`.

## (c) Where the sheet did not decide, ranked
1. Whether acts against poachers belong to `nature_practice` or to the thread (tt0167203, tt0301339).
2. The origin of a being that the story explains in two ways (tt0054033: the seeds or the cross); it decides whether the plant is a genetic product.
3. `defends_nature` when the defender destroys part of nature (tt0201517), or when the species is defended by rangers and one animal by a child (tt0301339).
4. `damage` or `care` for a sadistic dentist (both Little Shop films).
5. The agency of a hypnotised person who kills (tt0054033).
6. `regime` of `nature_practice` when a plant is shown openly and fed in secret (both Little Shop films), or when one of several practices is hidden (tt0201517).

## (d) Units too thin to code
None: the five works are films, coded whole.

## (e) Minutes per work (wall clock, rounded; reading of the sheets not included)
| Work | Minutes |
|---|---|
| tt0054033 | 3 |
| tt0091419 | 3 |
| tt0167203 | 1.5 |
| tt0201517 | 1.5 |
| tt0301339 | 1.5 |

Tool problem: merging partial files with `jq` and `cp` needed an approval that was not available, so the files were written with the file tools. `scratch/b2.json` is a leftover copy of the tt0091419 coding and can be ignored.
