# Feedback of facts-b06-c1

## (a) Rules that were unclear
- **Sperm tests: `medical` or `reproductive`** (tt3121332). "Your sperm count is lower than we thought." The sheet says that ordinary assisted reproduction is never also `medical`; the enrichment lists the test and the doctor's report as medical. Coded `reproductive` only.
- **A failed or abandoned insemination** (tt3121332). "Attempts to conceive with Freddy's sperm over about five or six months fail". Coded `create`, `failed` or `stopped`, with no product; the validator warns, and the sheet does not say how to write it.
- **An unnamed "serum strain" that gives powers** (tt4118626). §5.4 makes biological words (strain) genetic and §4.1 makes a being changed by a serum `altered`; the settled fields have no `genetic`. The people were coded `altered` and the acts `medical`, so the file has altered beings and no `modify`.
- **Help declined when someone else gave the fatal wound** (tt3121332, "Mo says they cannot call"). §5.2 puts the death on the declined care, §5.1 makes a killing a `damage`. The death was put on the `damage` only.
- **A doctor's act that serves another's end** (tt6194850). "Gintaras orders him to bring Eimantas round with drugs so that he can be filmed". Between `care` and `use`; coded `use`.
- **A quack remedy sold by someone who knows it is useless** (tt7016284, "Sutton's Infallible Liniment"). §2.1 counts it as medicine; the act could be `care`, `use` or `damage`. Coded `care`, purpose `acquire`, the buyer `deceived`.
- **Exclusion from the profession or its teaching** (tt7016284, "Caroline is refused entry to a lecture on uterine disease"). It is not said whether this `reject` belongs to the field. Coded `medical`, technique `none`; the validator then asks for a `practice_status`, which has little meaning here (`not_stated`).
- **A frame session** (tt4118626, "the case is told partly through the session"). Its place in story order is not told.

## (b) Values the lists did not have
- `social_axis`: `sexual_orientation` (tt3121332; `sex_gender` used).
- `affiliation`: `political_party` (tt6194850; `community` used).
- `profession`: `dentist` (tt7016284; `other` used).

## (c) Where the sheet did not decide, most important first
1. The serum of tt4118626: genetic or ordinary medicine.
2. Whether a non-medical killing that leads to a declined treatment is on the thread, and which act carries the death (tt3121332).
3. `care` or `use` for a treatment given for someone else's purpose (tt6194850).
4. The act for a knowingly useless remedy (tt7016284).
5. The field of an exclusion from medicine (tt7016284).
6. `access` when a treatment is tried on one person only (tt7016284) or done at home by friends (tt3121332).

## (d) Units too thin to code
None: no work was coded in units.

## (e) Minutes per work
From the clock, reading of the sheets apart; works overlapped, so these are approximate.
- tt3121332: 1.5
- tt4118626: 1.5
- tt6194850: 1
- tt7016284: 1
