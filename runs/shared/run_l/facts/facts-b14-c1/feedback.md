# Feedback, facts-b14-c1

## (a) Rules that were unclear

- **A refusal later reversed (§5.2)**, tt5076150: "So, I don't need a test. I know he's ours." Tom refuses the test, it is done behind his back, and later he asks for it. The rule covers a refusal reversed by the refuser before the act, not an act done despite it. I coded the refusal (`discover`, `stopped`) and `defies: refusal` on the test.
- **Raising the dead (§2.1, `reanimation` in §5.4)**, tt5776208: "I succeeded in reanimating them, but I haven't figured out how to keep the bodies from rotting away...yet." The sheet leaves raising the dead out of the fields; the enrichment lists it under `medical_research`. Is it research when the person is still perfecting it?
- **A being made by the fusion of two bodies**, tt5776208: "merges with Arias's body to form a new Tyrant monster." It could be a `create` (assembled) or a `modify` of the survivor, and it is unclear whether a bioweapon setting alone puts it in genetic terms.
- **Subordinates who only execute (§5.3)**, tt5776208: "Arias's associates release virus-laden gas in New York City via tankers." A named associate who leads an attack is hard to tell from an executor; the two releases ended with different agents.
- **A message about genes (§5.4)**, tt5950044: "Take as many wives as you can, so your genes and Krypton's might and legacy will live on". Telling a parental instruction about heredity is not clearly the telling of a genetic fact. I used field `none`.
- **A medical act on an alien (§2.1, "living human patient")**, tt5950044: the robots' solar treatment. The settled fields count it as a `medical` mention; the definition does not.
- **`practice_status`**: the sheet says an inquiry by someone who is no scientist takes `not_applicable`; for a group that includes a scientist or a clinician the validator asks for a value (tt5564824, the team guessing that the ligers are clones).
- **`stance` on `reveal`**: the format lists it as a default that may be left out, but the validator reports it as missing.

## (b) Values needed that the lists did not have

- `claim`: none for what makes a parent or a family (blood or upbringing); I used `identity` (tt5076150, tt5950044).
- `technique`: none for DNA used as a key to enter a place (tt5950044); I used `molecular_test`.
- No term was formally proposed: the closest values were usable.

## (c) Where the sheet did not decide, ranked

1. Raising the dead as research, and fused bodies as genetic (tt5776208).
2. Whether a serum explained by "DNA synthesis" but called an anti-serum is `biologic` (tt5108168); five actions depend on it.
3. An act carried out despite an earlier refusal, and later wished for (tt5076150).
4. Whether a message about genes and descendants is genetic (tt5950044).
5. Device control of a cloned animal: `use` or `confine`, and whether it belongs with the making (tt5564824).
6. Contested agents of an escape by negligence: `agency: contested` draws a warning together with `by_omission: yes`; I used `intentional` (tt5108168).

## (d) Units too thin to code

None: no work was coded in units. tt5108168 is `thin` as a whole: the files do not state how it ends.

## (e) Minutes per work

Clock time, from the start of each reading to the first validation, rounded.

| Work | Minutes | Actions |
|---|---|---|
| tt5076150 | 2 | 16 |
| tt5108168 | 2 | 21 |
| tt5564824 | 1 | 12 |
| tt5776208 | 2 | 24 |
| tt5950044 | 2 | 20 |
