# Sheet: what each treatment does, and to whom

A treatment is anything done to cure, relieve or protect somebody's body or mind, or to mend a bond that the treatment is meant to mend (a couple in therapy). You record what happens in the story, never whether the work approves.

## Step 1. List the treatments

`treatment_acts` in `acts.json` lists the acts found earlier; the other acts tell the story around them.

- **One treatment** is one remedy or course of care given to one recipient, or to several treated alike. All the acts that make it up (preparing it, getting what it needs, giving it) go together. The same remedy given to somebody else with another result is another treatment.
- An act of the list that is no part of any treatment is left out: write it in `left_out`.
- Add a treatment that the list lacks only when it is given, tried or refused in the story **and** the files tell what came of it or what somebody thinks of it. Use the orders of other acts if they fit, or `[]`, and say so in `doubts`. A remedy that is only named, planned or implied is not added. Preferring another remedy is not refusing this one.
- Preparing a treatment that is never given is one treatment, with `given` = `not_told`, `refused` or `stopped`.
- Locking somebody up is a treatment only when the files give it a healing purpose.
- The same carer with the same patient is one course of care, unless the remedy or its result changes.
- At most six; when there are more, those with most weight in the story.

## Step 2. For each treatment

| Slot | Values |
|---|---|
| `id` | `T1`, `T2`… |
| `remedy` | a few words, with no opinion and no result: "talks with the counsellor" |
| `recipients` | whoever it is meant to help, as a list of participant ids of `acts.json` (for those not listed there, only these codes: `other_person` for one, `other_group` for several, `other_animal`; say who in `remedy`). **Donors, clones or animals grown for parts, test subjects and bystanders are never recipients**, even if they lie on the same table |
| `orders` | the acts it is made of |
| `care` | what it is, as a list of one or more: `genetic` (it changes genes, or uses cells, tissues, bodies or creatures altered, cloned or bred for it) · `psychiatric` (care of the mind by a psychiatrist, in a psychiatric institution, or with drugs or operations for the mind) · `psychological` (talk or other methods of the mind, by a psychologist, psychoanalyst, counsellor or therapist) · `medical` (any other care of the body, whoever gives it) · `other` |
| `given` | `yes` · `refused` (the recipient, or whoever decides for them, turns it down before it can act) · `stopped` (prevented or abandoned before it could act) · `not_told` |
| `benefit` | `yes` · `no` · `not_told`: does it do a recipient notable good in what it is meant to treat, or save them? It is enough that somebody the story lets us believe says so |
| `harm` | `yes` · `not_shown`: does it do a recipient notable harm in body, mind or life? Not the illness it fails to stop. See below |
| `harm_from` | `remedy` · `carer` · `both` · `not_applicable` (no harm): see below |
| `no_harm_sign` | with `not_shown`: `unharmed` (the story shows or says that the recipient is well, or that it did no damage) · `silent` (it says nothing either way); with `harm` = `yes`, `not_applicable` |
| `breach` | `yes` · `not_shown`: does the carer betray the recipient's trust (abuse, deceit, spying, telling what was confided), **even when no damage is told**? |
| `lasts` | `yes` · `lost_later` · `not_told`: does the benefit last to the end of the story? `not_applicable` without a benefit |
| `stance` | `agreed` · `guardian_agreed` · `against_will` · `deceived_or_not_told` · `cannot_decide` · `not_stated`: the recipient's stand on being treated. When it changes, the one that holds for most of it. Going to one's own treatment freely is `agreed`; agreeing without being told a fact that would matter is `deceived_or_not_told`; with several recipients, the stand of the one with most weight. Silence is `not_stated`. **Never let it change `benefit` or `harm`** |
| `familiar` | `ordinary` (the story shows or says that it is usual practice, or shows it given as a matter of course) · `disputed` (long in use, but not generally accepted) · `new` (known, but new or rare) · `untested` (never tried before on people, or still on trial) · `not_told` |
| `pay_supply`, `pay_test`, `pay_crime` | each `nobody` · `given` · `taken` · `unclear`: what others lose for it, by the way they lose it; see below |
| `pay_note` | a list: `implied_donor` (it needs a donor, but the files say nothing of one) · `mindless_only` (all who pay are living bodies without a mind); `[]` when neither holds |
| `weight` | `main` (exactly one per work) · `minor` |
| `evidence` | `{"benefit": "…", "harm": "…", "pay": "…"}`: one sentence each, with the scene or line, or what is missing |

- **`benefit` = `no` needs a sign in the story:** it is shown or said to change nothing. Without a sign it is `not_told`. Somebody who would have died or stayed ill without it, and is well afterwards, has benefited, even if nobody says so.
- **`harm` = `yes` needs the harm to be shown or said.** Everything else is `not_shown`: a patient seen well, silence, a danger that does not come true. Distress on the way that is over by the end, and what an operation necessarily takes away, are not notable harm.
- **Harm by the carer counts when the care is the means or the occasion of it:** abuse in the sessions, planting false memories, betraying what the patient confided to their damage. Then `harm_from` is `carer`. It does not count when no damage to the recipient is told (a carer who spies), or when it only happens around the treatment (blackmail over the bill, the carer marrying the patient's wife). Harm that comes from what the treatment moves the recipient to do counts, as `remedy`.
- **With several recipients treated alike,** `yes` when it holds for any of them.
- **When `given` is `refused` or `stopped`,** `benefit` is `no` and `harm` is `not_shown`, unless what was done before it stopped already did some.

**What others pay.** Does somebody other than the recipients lose life, health, body parts, years, liberty or the use of their body or cells for the treatment, also when it was prepared? Three answers, by the way they lose it:
- `pay_supply`: the treatment is made from them, uses their body, or costs them that to give;
- `pay_test`: it is found or tried on them;
- `pay_crime`: they are harmed to get, pay for or protect it. A crime counts whoever commits it, the recipient included: kidnapping the doctor, killing for the money.

For each of the three:
- People, clones, made beings and animals that the story treats as somebody count. A living human body does, even without a mind; a lifeless product does not. Nor do effort, worry, money, an ordinary gift of blood, what a recipient does to others once treated, or what an accident, an enemy or the illness does to those who look for it.
- `taken`: at least one of them does not agree freely (forced, deceived, not told, unable to agree). `given`: all agree freely, and the files show it. **Silence is never agreement.** `unclear`: the files point to somebody but do not show whether there is a loss, or whether they agreed. `nobody`: the files point to nobody. A remedy that needs a donor whom the files never mention is `nobody`, with `implied_donor` in `pay_note`.

## What to write

One `<imdb_id>.json` per work:

```
{
  "imdb_id": "tt…",
  "treatments": [{"id": "T1", "remedy": "…", "recipients": ["…"], "orders": [2, 5], "care": ["…"], "given": "…", "benefit": "…", "harm": "…", "harm_from": "…", "no_harm_sign": "…", "breach": "…", "lasts": "…", "stance": "…", "familiar": "…", "pay_supply": "…", "pay_test": "…", "pay_crime": "…", "pay_note": [], "weight": "main", "evidence": {"benefit": "…", "harm": "…", "pay": "…"}}],
  "left_out": [orders],
  "doubts": ["one line each, with the alternative"]
}
```

Every order in `treatment_acts` is in some treatment or in `left_out`. With no treatment at all, `treatments` is `[]` and `doubts` says why. No null; empty lists are `[]`.
