# Feedback of judgements-b21-adj (tt0429422 ReGenesis, 29 units)

Of 345 distinct elements judged, both analysts list 323, and they code 313 of those the same. `adjudication`
has 108 records; many come in pairs, because dropping an element also drops its direction.

## Disagreements that recur, and their cause

1. **Who is a practitioner when the staff read DNA (§9).** The sheet does not cover a germ's genome, a victim's
   genome read to explain a death, or an experimental animal's. I applied one line: reading the genes of a person or
   an altered being to explain or treat an illness makes a practitioner (Prions, Leukemia trial, Korean line);
   reading a germ, a weapon or a father does not (Miranda, Spanish flu). *Change:* add that line.
2. **What §6 "Also judged" admits (22 records).** The analysts add different reveals, arguments and lesser acts.
   *Change:* leave out an argument or reveal when the practice it is about is already judged; one main genetic act
   per unit.
3. **`minimum_set` for added elements (§6, 4 records).** *Change:* supporting and minor participants are always `no`.
4. **Direction of acts against a made thing (§9 D5).** An engineered virus sprayed on engineered bacteria, an implant
   removed with oxygen, and the killing of a clone's descendants got opposite readings. *Change:* a genetic remedy is
   `1`; a non-genetic one that removes the alteration is `-1`; eliminating people by descent is a eugenic policy, `1`.
5. **Hiding (§9 D5).** The rule on `purpose` settles it (`evade` is `0`) but is buried in a long cell. *Change:* its
   own row.
6. **`weighs_people_first` (§10).** *Change:* someone who applies the technique only to themselves is `not_shown`;
   consent to a routine test is not a choice.
7. **Cost kept in view (§5, §6).** *Change:* say whether an act on the endorsed side stays `endorsed` when the
   tension's `remainder` is `yes` (I kept it so for the leukemia therapy).

## Closest calls

- Human cloning in the last arc: `contested`, not `condemned`; the finale shows the harm and defends the clone.
- Eradicating the lineage: `1`; `-1` (ending a cloning's products) is a possible reading.
- Leukemia trial: `mixed` against `positive`.
- Spanish flu, action 73: both analysts gave `1`, so I kept it, though nobody there is a practitioner (in `doubts`).

## Method

- **Descriptions.** 74 practitioner rows had two texts. I chose one for each (30 from analyst 2, 44 from analyst 1),
  preferring more sourced detail; none is joined, and these choices are not in `adjudication`.
- Where the values agree, the wording of reasons and evidence is analyst 1's.
- **Episode dossiers.** I read 15 of the 48 in full. The rest I decided from the facts, the entries, the enrichment
  and what the analysts cite.
- **The check.** `codify.py check` reports no problems, but analyst 1 found that it passes unknown references. My
  script (`scratch/build.py`) checks references, units, entries, directions and descriptions and finds no errors; it
  does not recompute the carried values.

## Minutes

About 6 for the one work, by the clock (from 20:19, the first script), plus the first reading.
