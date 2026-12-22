# Batch 2 feedback: practitioners and warnings stages

Sources: every coder's `feedback.md` (main b01–b27 and fresh b01–b02). Adjudicators wrote no `feedback.md`; their "hard to apply" notes are in `main/logs/*-adj.json` (field `result`) and in `adjudications.md` and `decisions.json`. Counts are agents (coders plus adjudicators) out of about 87 per stage, and are approximate.

## Practitioners stage

`capacity` is the person's role in the genetic work: scientist, clinician, parent, authority (orders without doing) or other. Eight temperament traits (`fixation`, `warmth`, and so on) are coded only for a scientist or clinician.

### 1. Summary

| Problem | Agents | Examples | Status |
|---|---|---|---|
| A. `organisation`: no value fits | ~60 | Minakami (tt2282917), Adham (tt9288892) | new |
| B. `remorse`/`redemption`: silent sources; what is harm from the work | ~55 | Júlia (tt1321713), Inferno (tt3062096) | new |
| C. `fate_as` for a `mixed` fate; "punishment" mixes consequence and desert | ~45 | Bashir (tt0708634), Kay (tt18412256) | new |
| D. `fate` when the sources stop early, or within a series unit | ~40 | Os Mutantes; Santos (tt29899148) | new |
| E. `capacity`: what counts as doing genetic work | ~35 | First Born surgeons (tt0096584), Charité (tt5337806) | new (the rule is decided) |
| F. `capacity`: someone who both does and orders the work | ~25 | Overlord (tt0084935), Sten (tt6656238) | new |
| G. `overreach`: which warnings and powers count | ~35 | Bashir, Cordon (tt3560430) | new |
| H. `mental_state`: a "mad" label against calculated scenes (P5) | ~35 | Nolter (tt0070423), Zobrist | rule exists, still split |
| I. `attitude_to_own_work` for non-doers | ~22 | Marshall (tt0457239) | new |
| J. `fixation`: "unrelated fixation is `balanced`" | ~20 | 790 (tt0631314) | new |
| K. `works_with`: do assistants make a team? | ~14 | Lucas (tt0075859) | new |
| L. Smaller points: `changes`, `life_outside_work`, `warmth`, unlabelled lines | ~30 | Chapel (tt12327578), Forester | new |
| M. People on the list who neither do nor order genetic work | ~6 | Helen Roylott (tt0218791) | known (pending item 3) |

### 2. New problems, ranked

**E + F. `capacity` (highest impact).** One call switches eight traits. In First Born and in Charité, 18 disagreements each came from a single question: are surgeons who treat what genetics caused `clinician` or `other`? The rule "a scientist who neither does nor orders genetic work is `other`" is clear. Where genetic work begins is not: identifying an engineered strain, guarding a virus, explaining genetics, one member of a team. Rulers who also experiment split the coders too. *Recommendation*, for the `capacity` row of `practitioners.md`: "Genetic work includes analysing or testing genetic material or a made organism. It does not include treating its effects, holding custody of it, explaining it or witnessing it. A team member counts only for tasks shown. A person who both does and orders the work is `scientist`." The "doer wins" part is the curator's call.

**A. `organisation`.** It fails for someone who:
- leads their own group with nobody above them;
- is an officer running a private scheme;
- serves an organisation for a hidden aim (adjudicators b11 and b23 chose `independent`);
- obeys an order or a mind-control chip without any threat;
- exposes an organisation from outside;
- is a spy;
- does no genetic work (`other`).

*Recommendation*:
- "`heads` includes leading one's own group or lab with nobody above."
- "Serving outwardly for a private aim is `independent`."
- "`coerced` includes mind control and conditioning; obeying with no threat is `aligned`."
- "Code the organisation whose goals the work really serves."
- Allow `not_applicable` for `organisation`, `attitude_to_own_work` and `overreach` when the person does no genetic work. This also changes `practitioners_format.md` and the check in `code/practitioners.py`.

**B. `remorse`/`redemption`.** `none` needs someone "unrepentant to the end", but sources are often silent. `not_redeemed` is then filled from that same silence ("no amends"), which gives `remorse: not_shown` beside `redemption: not_redeemed` (b05, b06, b15, b20, b25). Adjudicators also disagreed on foiled harm, killings to protect the work, and harm done by subordinates or a system (b05 and b07 excluded these; b11 included them). *Recommendation*: "`none` and `not_redeemed` need the person shown after the harm, defending, continuing or hiding it. A silent source is `not_shown` for both. Harm done on the person's orders counts." Foiled plans and protective crimes go one way or the other, as the curator decides.

**C + D. Endings.** *Recommendation*, for `practitioners.md` §4:
- "For a `mixed` fate, `punishment` if the loss is presented as following from their deeds, `reward` if only the gain is, else `neither`."
- "`punishment` needs the end framed as a reckoning; a blameless accident is `neither`."
- "A death chosen to achieve one's aim is `mixed`."
- "`fate` is where the storyline (the unit) leaves them. `unchanged` needs them shown at its end. If the sources stop before their end, `not_shown`; the foiled-plan rule applies only when the defeat reaches them."
- "A work in parts follows the fact coding's storylines."

**G. `overreach`.** *Recommendation*: "The power must be sought through the genetic work. Warnings about danger to others count, spoken or as a broken safety rule. Danger to oneself, moral protest and overconfidence do not."

**H. `mental_state`.** Agents ask whether calculated scenes contradict a sourced "mad" label. *Recommendation* (P5, needs the curator): "Calculated conduct contradicts the label. `unstable` needs scenes of delusion, breakdown or uncontrolled outbursts."

**I. `attitude_to_own_work`.** *Recommendation*: "Own work is the genetic work the person does, orders or takes part in, forced or not; for a parent, the genetic act. Hiding the work is not `committed`."

**J. `fixation`.** *Recommendation*: change "unrelated fixation is `balanced`" to `not_shown`, as P3 asks. One unethical act done for a career is not `obsessive`.

**K. `works_with`.** *Recommendation*: "`team` needs fellow scientists or clinicians, a clinical team included. Assistants or controlled helpers alone mean `alone`."

**L. Smaller points.**
- A temporary change that is undone: give the usual value and record both changes. `not_shown` may come before a change (P4).
- Define `life_outside_work: balanced`.
- Using subjects as means is `cold` even with warmth at home.
- An unlabelled line is evidence for what is said, not who said it (P2).

### Settled by the rules already
- A scientist acting as a parent is `parent` (Mary-Clare, tt0066349).
- A lay person who makes beings or clones himself is `scientist` (tt0097368, tt12837488, tt6656238, tt0270688).
- Scientists with no genetic work lose the eight traits, as intended.
- Advocates, clients and suppliers are `other` with a doubt.
- Someone already repentant when first seen: code what is on screen (P8).
- A betrayal revealed late is not a change (P4).
- A comic foiled plan is `downfall`.
- An ambiguous regret line: P9 doubt.
- Degelin (Cordon): already checked.

## Warnings stage

Each entry is a danger, coded as one of 28 warnings.
- A1 creatures; A2 a germ escapes; A3 germ weapons; A5 people made monsters; A6 flawed made beings; A7 made beings turn on makers; A8 a superior kind replaces humans; A9 dangerous powers.
- B1 breeding to control society; B2 who is fit; B3 beings as weapons; B4 beings as property; B5 experiments without consent; B6 genes or bodies taken; B8 cover-up; B10 forced "normalising".
- C1 labelled born bad; C2 copies with no self; C4 broken family ties; C5 defying death.
- D1 hostility by others; D2 rejection by family.

### 1. Summary

| Problem | Agents | Examples | Status |
|---|---|---|---|
| A. W7 pairs: one harm or two entries | ~70 | Crossbreed (tt5258074, A1/B3), Blade II (tt0187738, A2/A5), Speed Grapher (tt0805960, A5/A9) | principle decided 2026-12-21; pairs new |
| B. `how` for attempts stopped part-way, and backstory | ~45 | Inferno, Sardar 2 (tt28541577) | new |
| C. `sufferers`: those changed or their victims; animals | ~45 | The Rain (tt6656238), Murdoch (tt1622894) | partly decided (altered people are `made_beings`) |
| D. `framing`: one stray word; dialogue or summaries | ~35 | Infinity Pool (tt10365998), Madam Secretary (tt6704606) | new |
| E. A7: who is a "maker"; revolts the work approves of | ~25 | Star Trek Into Darkness (tt1408101), Piranha (tt0078087) | new |
| F. A2/A3 for a release on purpose that is not a weapon | ~20 | The Rain, Origin (tt3974320) | new |
| G. Harm to villains, and harm played for comedy | ~18 | Daleks (tt0562872), Os Mutantes | new |
| H. Long serials: 8–11 entries, nearly all `central` | ~15 | Os Mutantes, Cagaster | new |
| I. Small gaps: "perfect people" plans, C1/D2, two-part warnings, B10, A6 | ~45 | The Fugitives (tt0457239), Charité | new |
| J. Candidate new warnings from `other` | ~16 | tt29899148, tt15662488 | decided procedure (pending item 4) |

### 2. New problems, ranked

**A. W7 pairs.** *Recommendation*, new lines for §3 of `warnings.md`:
- "A creature made as a weapon and set on people: B3; add A1 only if it escapes and kills. A weapon purpose never carried out: B3 `voiced`."
- "A germ that turns people into monsters: A5, plus A2 or A3 for its spread."
- "A5 if the person becomes a monster or no longer themselves; A9 if they stay themselves and harm others with powers; not both."
- "B5 for testing, B6 for taking genes or body; both if both happen."
- "B8 only when someone suffers from the hiding; a family secret is C4."

**B. `how`.** *Recommendation*: "`shown` includes harm told as the story's past. An attempt stopped before it harms its targets is `voiced`, or `both` if someone is hurt. `both` also covers a harm that happens while a larger one is planned." This matches adjudicators b13, b22 and b25.

**C. `sufferers`.** *Recommendation*: "Who suffers the harm the warning names: for A5 the people changed; for A1, A7, A9 and B3 those attacked. 'Largest' orders only humanity, then population, then individuals." The curator should choose between a value `animals` and a rule that harm to animals alone is not entered. Also say that people bred by selection, and descendants who inherit a change, are `made_beings`.

**D. `framing`.** *Recommendation*: "Judge the danger as the work tells it, not as its makers describe it off screen. A germ called engineered or lab-made is `genetic`. One word naming something else is not enough. In a mixed chain, follow the part that does the harm."

**E. A7.** *Recommendation*: "Makers include whoever owns, keeps or controls the being. A7 needs the being to turn on them as a danger. A just revolt is not entered; a maker who dies as one more victim stays under A1." The fresh adjudicator settled Piranha this way.

**F. A2/A3.** *Recommendation*: "A release on purpose for another aim (a cure, profit), or of unstated origin, is A2. A3 needs a release meant to harm people or their food."

**G. Villains and comedy.** Comic harm counts when the story turns on it. Satire is `endorsed` when it mocks those who cause the danger. Whether a harm the work presents as a rescue is entered at all (the heroes' bacterium, the anti-Dalek virus) is the curator's call.

**H. Long serials.** Change W7's "Most works give none to four" to "A film usually gives none to four; a long series coded as one storyline may give more". Consider tightening `central` for long storylines.

**I. One-line fixes:**
- A "perfect people" plan is B2 when the imperfect are removed, A8 when the new kind replaces people, B1 when a power controls society; with only a slogan, B2.
- C1: "born bad, defective or doomed"; a visible disability that drives a family is D2.
- `stance` for a warning with two claims joined by "or" (C2, A5): judge the claim the entry's chain is a case of.
- B10 covers surgery and pressure without force.
- A6: "untested genetic or biotech treatments".
- B4: "people or beings".
- D2 covers in-laws.
- C5 needs a harm.
- W4: a person hunted for their own genes is B6, not a prize.

**J. `other` entries, for the tally:**
- forging genetic identity (tt15662488, tt0218791; two works, the strongest candidate);
- attacks on the food supply (tt29899148; could widen A10);
- pollution damaging genes (tt0768212);
- killing to secure a genetic treatment (tt3695904);
- bred antibiotic resistance (tt28541577);
- "God's domain" (tt0260136);
- inherited changes, and beings who belong nowhere (tt0096584);
- knowingly passing on a defect (tt0066349).

### Settled by the rules already
- A8 needs only replacement, not the word "superior".
- Killers following a programme are B (motive rule).
- Persecution with no hereditary reason in the files is not entered (W1, W8).
- World War Z: no maker, so no entry (W2).
- Hostility to natural aliens is not genetic.
- Fear of contagion is excluded (W5).

## Operational notes
- **`code/practitioners.py` `list_disagreements` compares only trait values, not `changes`.** Seven adjudicators (b06, b08, b09, b12, b13, b15, b20) found and settled change differences by hand; others may have missed some. The agreement statistics also leave changes out. Fix this before the next run.
- warnings-b19-adj had no cases.
- Coders read the fact codings through their own extracts (`show.py`, `jq`), which drop some fields. b03-c1 and b14-c1 ran the check only once, at the end. Hardly anyone timed works one by one.
- Data for the facts and split stages:
  - B8 silencings with no coded action (tt29899148);
  - Strange New Worlds S1E1, S3E7 and S4E1 are in no settled unit;
  - no dialogue for tt0218080;
  - the two parts of Lewis (tt3695904) are coded as one story.
