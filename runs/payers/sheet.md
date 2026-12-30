# Sheet: who bears the cost of a treatment

`treatment_acts.json` lists the acts of each work that belong to its treatments. Take them together, with what the summary tells of how the treatment was made, obtained and given. Record what happens in the story, not whether the work approves.

## 1. Does somebody other than the patients bear a cost for the treatment?

A cost is a loss of life, health, body parts, years, liberty, or the use of one's body or genetic material. It is **for the treatment** when it is what makes it possible: to supply it, to find or test it, to obtain it, or as the price asked for it.

It is **not** such a cost:
- the illness, or harm that an enemy, an accident or the rest of the plot does for reasons of its own;
- what the patients themselves suffer from the treatment;
- what a patient does to others after being treated;
- ordinary effort, worry, money or risk that comes to nothing.

People, clones, made beings, aliens and animals that the story treats as somebody all count. A lifeless product does not.

**`payer`**, one value for the work:

| Value | When |
|---|---|
| `taken` | at least one bears such a cost without agreeing freely: forced, deceived, not told, or unable to agree |
| `given` | those who bear it all agree freely |
| `nobody` | nobody bears such a cost |
| `unclear` | the files point to one but do not show whether there is a cost, or whether they agreed |

**`payers`**: one record for each person or group who bears a cost:
- `who`: the name in the files;
- `role`: `source` (the treatment is made from them or taken from them) · `test_subject` · `price` (they are harmed as what is asked in exchange) · `obstacle` (harmed to get or keep the treatment) · `other`;
- `loss`: a list of `life` · `health_or_body` · `years` · `liberty` · `material_only` (blood, cells or DNA with no other loss);
- `agreed`: `yes` · `no` · `not_told`;
- `evidence`: the scene or line.

## 2. Other features of the treatment

Answer each with `yes`, `no` or `not_told`, and one sentence of evidence when it is `yes`:
- `patient_deceived_or_forced`: a patient is treated by deceit, by force or without being told what matters;
- `only_for_a_few`: the story says that wealth, rank or power decides who gets it;
- `other_end`: whoever gives it seeks an end other than the patient's good (gain, control, an army, breeding);
- `later_harm`: harm follows once the patient has recovered, to the patient or caused by them.

## What to write

One `<imdb_id>.json` per work:

```
{
  "imdb_id": "tt…",
  "payer": "…",
  "payers": [{"who": "…", "role": "…", "loss": ["…"], "agreed": "…", "evidence": "…"}],
  "features": {
    "patient_deceived_or_forced": {"answer": "…", "evidence": "…"},
    "only_for_a_few": {"answer": "…", "evidence": "…"},
    "other_end": {"answer": "…", "evidence": "…"},
    "later_harm": {"answer": "…", "evidence": "…"}
  },
  "doubts": ["one line each, with the alternative"]
}
```

With `nobody`, `payers` is `[]`. `evidence` is `"none"` when the answer is not `yes`. No null.
