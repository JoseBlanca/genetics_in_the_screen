# Sheet: what each treatment does, and to whom

A treatment is anything done to cure, relieve or protect somebody's body or mind, or to mend a bond that the treatment is meant to mend (a couple in therapy). You record what happens in the story, never whether the work approves.

## Step 1. List the treatments

`treatment_acts` in `acts.json` lists the acts found earlier; the other acts tell the story around them.

- **One treatment** is one remedy or course of care given to one recipient, or to several treated alike. All the acts that make it up (preparing it, getting what it needs, giving it) go together. The same remedy given to somebody else with another result is another treatment.
- An act of the list that is no part of any treatment is left out: write it in `left_out`.
- Add a treatment that the summary tells and the list lacks: use the orders of other acts if they fit, or `[]`, and say so in `doubts`.
- At most six; when there are more, those with most weight in the story.

## Step 2. For each treatment

| Slot | Values |
|---|---|
| `id` | `T1`, `T2`… |
| `remedy` | a few words, with no opinion and no result: "talks with the counsellor" |
| `recipients` | whoever it is meant to help, as a list of participant ids of `acts.json` (`"other: …"` for somebody not listed there). **Donors, clones or animals grown for parts, test subjects and bystanders are never recipients**, even if they lie on the same table |
| `orders` | the acts it is made of |
| `given` | `yes` · `stopped` (prevented, refused, abandoned before it could act) · `not_told` |
| `benefit` | `yes` · `no` · `not_told`: does it do a recipient notable good in what it is meant to treat, or save them? It is enough that somebody the story lets us believe says so |
| `harm` | `yes` · `no` · `not_told`: does it do a recipient notable harm in body, mind or life? Not the illness it fails to stop |
| `lasts` | `yes` · `lost_later` · `not_told`: does the benefit last to the end of the story? `not_applicable` without a benefit |
| `stance` | `agreed` · `guardian_agreed` · `against_will` · `deceived_or_not_told` · `cannot_decide` · `not_stated`: the recipient's stand on being treated. When it changes, the one that holds for most of it. Silence is `not_stated`. **Never let it change `benefit` or `harm`** |
| `familiar` | `ordinary` (the story shows or says that it is usual practice, or shows it given as a matter of course) · `new` (known, but new or rare) · `untested` · `not_told` |
| `others_pay` | `nobody` · `given` · `taken` · `unclear`: see below |
| `weight` | `main` (exactly one per work) · `minor` |
| `evidence` | `{"benefit": "…", "harm": "…", "others_pay": "…"}`: one sentence each, with the scene or line, or what is missing |

- **`no` needs a sign in the story:** it is shown or said to change nothing, or to do no damage. Somebody seen well afterwards, with no complaint of the treatment, is a sign of no harm. Without a sign it is `not_told`.
- **With several recipients treated alike,** `yes` when it holds for any of them.
- **When `given` is `stopped`,** `benefit` and `harm` are `no`, unless what was done before it stopped already did some.

**`others_pay`.** Does somebody other than the recipients lose life, health, body parts, years, liberty or the use of their body or cells, to supply, find, test or obtain the treatment, also when it was prepared?
- People, clones, made beings and animals that the story treats as somebody count. A lifeless product does not. Nor do effort, worry, money, or what a recipient does to others once treated.
- `taken`: at least one of them does not agree freely (forced, deceived, not told, unable to agree). `given`: all agree freely. `unclear`: the files point to somebody but do not show whether there is a loss, or whether they agreed. `nobody`: the files point to nobody.

## What to write

One `<imdb_id>.json` per work:

```
{
  "imdb_id": "tt…",
  "treatments": [{"id": "T1", "remedy": "…", "recipients": ["…"], "orders": [2, 5], "given": "…", "benefit": "…", "harm": "…", "lasts": "…", "stance": "…", "familiar": "…", "others_pay": "…", "weight": "main", "evidence": {"benefit": "…", "harm": "…", "others_pay": "…"}}],
  "left_out": [orders],
  "doubts": ["one line each, with the alternative"]
}
```

Every order in `treatment_acts` is in some treatment or in `left_out`. With no treatment at all, `treatments` is `[]` and `doubts` says why. No null; empty lists are `[]`.
