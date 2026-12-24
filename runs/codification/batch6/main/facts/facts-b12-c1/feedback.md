# Feedback, facts-b12-c1

## (a) Rules that were unclear

- **Declining to make something** (tt2679042, "Litvenko refuses to reopen the Agent program"). The rule for declined acts names tests, treatments and help. I coded `create`, `stopped`; the `product` slot then holds beings that were never made.
- **Refusing an order to kill** (tt2679042, "47 drops his phone off the building"). Same rule, further from its cases. Coded `damage`, `stopped`.
- **Access when the only people affected are the made beings** (tt3457486, tt2679042). "Made or bred for it" gives `imposed`, but "no intervention ordinary people meet" gives `not_applicable`, as in the *Jurassic Park* example. I followed the order of the key: `imposed`.
- **`expression` with a `nonvolitional` agent** (tt2299206, "Completely random, completely blind"). The microorganism neither designs nor predicts. Coded `not_applicable`.
- **An accident that also destroys the laboratory** (tt2299206, "accidentally setting himself and the station on fire"). Coded as a `damage` and a separate `halt` with the same evidence; purpose and success are `not_stated`.
- **`expression` when the maker's wish and another character's prediction differ** (tt2500634: the Warden wants a parent, the Doctor predicts violence). Coded from the agent: `contrary`.
- **A clone whose genome was altered so that she is not a copy** (tt3457486, "altered so she would not be an exact copy"). Kept `clone`, with no `shares_genome_with`.
- **Relation `changes`**: the sheet and the format describe the record in words only; the shape the validator accepts is `{"status": "begins", "after": n, "because_of": [n]}`. An example would help.
- **`stance` on every `reveal`**: the validator wants it written even when it is `not_applicable`; the format lists that value as a default that may be left out.

## (b) Values the lists did not have

- `affiliation`: a prison owned by its warden (tt2500634; used `independent`) and a legal-looking agency of hired killers (tt2679042; used `criminal`).
- Relation: a bond that ended before the story begins (tt2299206, Janek and Tanja; used `partner_of` with a doubt).
- Relation: beings made by the same maker, called siblings (tt2679042, "refers to 47 as her 'brother'"; not coded).

No `proposals` entries were written: the closest value served in each case.

## (c) Where the sheet did not decide, ranked

1. Declined making and declined killing (tt2679042, actions 14 and 19).
2. `access` for made beings nobody else resembles (tt3457486, tt2679042).
3. How far to trust a single viewer review for the mechanism (tt2093255: the virus). I coded it, with a doubt.
4. `borne_out` when the ending is not told (tt3457486) or the hero acts both ways (tt2679042).
5. Whether violence by a made or cloned person is `intentional` or `instinctive` (tt2500634 clones, tt3457486 Ethan).

## (d) Units too thin to code

None: no work was coded in units. tt2093255 as a whole is `thin` (no resolution stated).

## (e) Minutes per work

Approximate, from the clock between validation runs; reading the sheet is included in the first.

| Work | Minutes |
|---|---|
| tt2500634 | 2 |
| tt2093255 | 1 |
| tt2299206 | 2 |
| tt3457486 | 1.5 |
| tt2679042 | 2 |

## Validator warnings left as they are

- tt2679042, action 2: Katia's anxiety is shown as suffered, so the outcome keeps valence `harm`.
- tt3457486, action 1: Ethan's misshapen, terminal condition is shown as suffered, so the outcome keeps valence `harm`.
