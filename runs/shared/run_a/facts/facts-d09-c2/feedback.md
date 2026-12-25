# Feedback of facts-d09-c2

Work: tt1143289 *Cupid* (one episode coded, tt1408508 "The Great Right Hope").

## (a) Rules that were unclear

1. **Kinship makes donor tracing genetic, and the settled fields do not have `genetic`** (§5.4, §2.1). "He hacked into the sperm bank's files, got Clint's name": a `discover` with `trait: kinship` is a genetic action by §5.4, but the settled fields are only reproductive and psychiatric. The validator rejects the actions without a `genetic` record, so I added one as `mention`, with a doubt.
2. **`by_heredity` when kinship is the reason for a bond.** The sheet excludes kinship as leverage. It does not say what to do when a son seeks his father, or a matchmaker pairs a woman with her child's donor, because of kinship ("already picked him once, out of a whole binder full of donors"). Coded `no`.
3. **Technique of a `reveal` or `conceal` of kinship.** `none` or `inference`? I wrote `inference` on the `discover` from the bank's records and `none` on the telling and hiding.
4. **`expression` on an ordinary donor conception.** §5.5 allows `not_applicable` when no trait is designed; the validator warns about it (action 2). Left as it is.
5. **How far the thread goes in a romance about a donor** (S1 (b), (c)). The couple's break-ups and reconciliation are ordinary acts, yet they end the story of the donor family. Coded.

## (b) Values needed that the lists did not have

- An act for bringing two other people together (Marshall's blind date, Trevor's matchmaking). Coded as `accept` with the matchmaker as agent. No formal `proposals` entry was made.
- A `known_at_start` value for a secret kept from B and from a third person who matters (Clint and Hallie both ignorant). Coded `secret_to_one`.

## (c) Where the sheet did not decide, ranked

1. The field of kinship facts against the settled fields (a1).
2. Matchmaking as an act (b).
3. The limits of the thread (a5).
4. `by_heredity` and kinship (a2).
5. `narrative_role` of the guests who are the centre of the only coded episode of a series: coded `supporting`.

## (d) Units too thin to code

None: the series is one storyline (`units: []`).

## (e) Minutes per work

- tt1143289: about 3 minutes.
