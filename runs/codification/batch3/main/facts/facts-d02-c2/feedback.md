# Feedback, facts-d02-c2

## (a) Rules that were unclear
- **Consent when the patient declines for himself** (§5.2 declining, §5.6). tt1263287: "two of the
  three siblings have the operation in the episode and Michael refuses". Michael is agent and patient
  of a `care` that is `stopped`. The consent key gives `overridden` (he did not agree), which says the
  opposite of what happened. Coded `not_applicable`.
- **Surgery done because of a genotype** (§5.4). tt1263287: preventive gastrectomy of CDH1 carriers.
  The surgery is ordinary medicine; `by_heredity: yes` makes it genetic, technique `none`. The sheet
  has no example of this frequent case.
- **A person cloned again and again** (S6, G6). tt0402022: "he has lived and died seven times". One
  participant for all the Trevors, or one for the original and one for the clones? Two coded.
- **A plague that scars its survivors, called "mutants"** (A2 against A3). tt0950753: "You're the only
  successful mutant I've seen". The boundary between `modify` by contagion and `damage` is hard to draw
  when the story says "mutant" but describes scars, madness and infertility.
- **Forgoing children, or declining to father them** (§5.2). tt0950753: "The father of what? Freaks?"
  The row on declining a treatment and the row on forgoing children both fit. Coded `prevent`.
- **Nature restoring what a drug damaged** (A2). tt0402022: "nature has corrected the infertility
  problem". No source says that the genome changes. Coded `modify`, `spontaneous`, with no agent.
- **Stigma by descent** (§5.5 `by_heredity`). tt1002863: "the whole town just thinks of him as the son
  of a murderer". Lineage or mere social shame? Coded `yes`.
- **`stance` on a `reveal` of knowledge**: the format lists `not_applicable` as the default, but the
  validator asks for it to be written.

## (b) Values missing from the lists
- An act for a plea or confession in court (tt1376282, Jono pleads guilty). Coded as `confine` by
  himself. No proposal written: `rule` or `confine` may be enough.

## (c) Where the sheet did not decide, ranked
1. tt1376282, action 11: Jono's guilty plea, `confine` by himself or `rule` by the court.
2. tt0950753, action 5: the plague as `modify` or `damage`; it decides whether the survivors are `altered`.
3. tt0402022: one Trevor or two; the same for Oren.
4. tt0950753, action 12: `prevent`, or a `create` declined.
5. tt1263287, action 9: consent of a patient who declines.
6. tt1002863: genetic status of Nick, Mike and the baby when the inheritance is only feared.

## (d) Units too thin to code
None: no work was coded in units.

## (e) Minutes per work
Estimated: the works overlapped (the next dossier was opened in the same step that wrote the previous
coding), and the validation was one run for the five. From the clock, about 7 minutes to the first
validation: tt0402022 about 2, the other four about 1 to 1.5 each.
