# Sheet: what each treatment does, and to whom (draft, not used yet)

A treatment is anything done to cure, relieve or protect somebody's body or mind, or to mend a bond that the treatment is meant to mend (a couple in therapy). You record what happens in the story, never whether the work approves.

**Step 1. List the treatments.** `treatment_acts` in `acts.json` lists the acts found earlier. Group them: one treatment is one remedy or course of care given to one recipient, or to several treated alike. The same remedy given to another person with another result is another treatment. Add a treatment that the summary tells and the list lacks, and say so in `doubts`. At most six; in a series, those with most weight in the story.

**Step 2. For each treatment:**

| Slot | Values |
|---|---|
| `recipient` | whoever it is meant to help. **Donors, clones grown for parts, test subjects and bystanders are never recipients**, even if they lie on the same table |
| `given` | `yes` · `stopped` (prevented, refused, abandoned before it could act) · `not_told` |
| `benefit` | `yes` · `no` · `not_told`: does it do the recipient notable good in what it is meant to treat, or save them? Told by anybody the story lets us believe is enough |
| `harm` | `yes` · `no` · `not_told`: does it do the recipient notable harm in body, mind or life? Not the illness it fails to stop |
| `lasts` | `yes` · `lost_later` · `not_told` · `not_applicable`: does the benefit last to the end of the story? |
| `stance` | `agreed` · `guardian_agreed` · `against_will` · `deceived_or_not_told` · `cannot_decide` · `not_stated`. Silence is `not_stated`. **Never let it change `benefit` or `harm`** |
| `familiar` | `ordinary` (the story shows or says that it is usual practice) · `new` · `untested` · `not_told`. Not flagged as untested is not enough for `ordinary` |
| `others_pay` | `nobody` · `given` · `taken` · `unclear`: does somebody other than recipients lose life, health, body parts, years, liberty or the use of their body to supply, find or obtain it, including when it was prepared? `taken` if one of them does not agree freely |
| `weight` | `main` (one per work) · `minor` |
| `evidence` | one sentence for `benefit`, one for `harm`, one for `others_pay` |

`no` needs a sign in the story; without one it is `not_told`.

Output: `<imdb_id>.json` with `treatments` (a list of these slots with `orders`, the acts of each) and `doubts`. No null.
