# The harms the stories show: genetics, treating patients, medical research

Written by `code/analysis/field_harms.py`; do not edit. Input: `../inputs/story_harms.csv`, made by
`code/story_harms.py` from the codings tables, the medical works (`../inputs/medicine.csv`) and the
`facts.json` of the settled codings; its heading gives the exact rule. The runs and the versions of the
rules are in `../inputs/medicine.csv` and `../inputs/codings/works.csv`; the works left out before this
table (not rated, not driven by the activity, not coded) in `../fields/README.md`.

- genetics: 706 storylines in 535 works; left out: 60 where no practitioner does a genetic act.
- treating: 98 works.
- medical_research: 89 works.
- 1 work is in both genetics and treating, 10 works are in both genetics and medical_research, 1 work is in both treating and medical_research.

What is counted:

- A story shows a harm when an act of the field that happened, or something it caused down the chain of
  causes, harms somebody so. It counts once for each kind of harm, whoever suffers it (patients, bystanders,
  the researcher, beings that were made), however many do, and small or deadly alike. So the bars of a
  field add up to more than 100%.
- Dark: the harm is in an act of the field itself, in some act at least. Pale: only in what followed.
- What followed is what the coders linked to those acts, as caused by them or following from them: also
  what others did in response, the harm to a wrongdoer, an illness that goes on after its treatment, and
  acts that were stopped (some outcomes of these are real, as the death of who refuses care; some were
  only threatened).
- Genetics: every rated storyline where a practitioner does a genetic act, in research or not; uses,
  attacks and releases count. Treating and medical research: the works of their bars in `../fields/`, and
  their acts of that field, whoever does them.
- In a series coded by storylines only what happens in the same storyline counts. Following the causes into
  the others would change 40 of the genetics storylines and raise their bars by up to 2.3 points (counted on
  2026-12-27).
- `none` in the counts: the stories where nobody is harmed; not drawn. There, `n_by_own_acts` is the stories
  where the field's own acts harm nobody, whatever followed.
- Stories with an outcome the coders left as not stated, and that do not show that harm otherwise; it is
  read as no harm: genetics 2, treating 0, medical_research 0.
- Plain counts, not weighted by the draws; no tests or intervals. The curator asked for the comparison and
  chose the figure (2026-12-27); the kinds are the coder sheets' domains.
- The medical groups are small: one work is about one point.

What other choices would give, as shares of the stories each keeps (made: by the field's acts, which do not
use them; what nobody does: an illness, an accident):

| choice | field | stories | life | body | mind | liberty | bonds | standing | wealth | genome | reproduction | none |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| as in the figure | genetics | 706 | 70% | 64% | 48% | 60% | 35% | 38% | 27% | 10% | 9% | 4% |
| as in the figure | treating | 98 | 36% | 43% | 39% | 26% | 36% | 21% | 12% | 1% | 2% | 21% |
| as in the figure | medical_research | 89 | 60% | 78% | 36% | 47% | 20% | 36% | 15% | 7% | 0% | 7% |
| without the acts that were stopped | genetics | 706 | 70% | 63% | 48% | 59% | 35% | 38% | 26% | 10% | 9% | 4% |
| without the acts that were stopped | treating | 98 | 36% | 43% | 39% | 26% | 35% | 21% | 12% | 1% | 2% | 22% |
| without the acts that were stopped | medical_research | 89 | 60% | 76% | 36% | 45% | 19% | 35% | 15% | 7% | 0% | 7% |
| without what nobody does | genetics | 706 | 69% | 64% | 48% | 60% | 34% | 38% | 27% | 10% | 9% | 4% |
| without what nobody does | treating | 98 | 29% | 41% | 39% | 26% | 33% | 21% | 12% | 1% | 2% | 22% |
| without what nobody does | medical_research | 89 | 60% | 76% | 36% | 47% | 20% | 36% | 15% | 7% | 0% | 7% |
| without the beings made | genetics | 706 | 66% | 60% | 45% | 58% | 33% | 38% | 27% | 10% | 9% | 5% |
| without the beings made | treating | 98 | 36% | 43% | 39% | 26% | 36% | 21% | 12% | 1% | 2% | 21% |
| without the beings made | medical_research | 89 | 60% | 78% | 36% | 47% | 20% | 36% | 15% | 7% | 0% | 7% |
| acts of research only | genetics | 591 | 72% | 64% | 47% | 59% | 31% | 36% | 28% | 11% | 6% | 5% |
| acts of research only | treating | 0 | not_applicable | not_applicable | not_applicable | not_applicable | not_applicable | not_applicable | not_applicable | not_applicable | not_applicable | not_applicable |
| acts of research only | medical_research | 89 | 60% | 78% | 36% | 47% | 20% | 36% | 15% | 7% | 0% | 7% |
| negative stories | genetics | 539 | 76% | 71% | 51% | 68% | 35% | 40% | 28% | 10% | 9% | 1% |
| negative stories | treating | 17 | 47% | 53% | 35% | 41% | 24% | 35% | 24% | 0% | 6% | 6% |
| negative stories | medical_research | 58 | 67% | 88% | 38% | 53% | 26% | 38% | 12% | 9% | 0% | 2% |
| the other stories | genetics | 167 | 52% | 42% | 38% | 36% | 34% | 30% | 25% | 8% | 8% | 14% |
| the other stories | treating | 81 | 33% | 41% | 40% | 22% | 38% | 19% | 10% | 1% | 1% | 25% |
| the other stories | medical_research | 31 | 45% | 58% | 32% | 35% | 10% | 32% | 19% | 3% | 0% | 16% |

Files: `harms.svg`; `harm_counts.csv` (a row per harm and field).
