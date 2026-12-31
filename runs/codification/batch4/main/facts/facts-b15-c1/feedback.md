# Feedback, facts-b15-c1

## (a) Rules that were unclear

- **Magical or psychic fusion of beings** (tt5884052, "Mewtwo can fuse humans with Pokémon when they are in a crazed state"). A2 asks whether a genome changes; the story never says. Coded `modify` {`unexplained`}.
- **A substance made from a being's DNA** (tt5884052, "Mewtwo's DNA was used to create the R gas"). §5.4 makes an enzyme or vaccine a `create`; a gas is neither a being nor on that list. Coded `create` {`biologic`}.
- **Experiment plus gene change on animals** (tt5884052, "Pokemon evolution test 33"; tt12637626, "I have acquired a primate to conduct the DNA splicing with"). The rule for two actions (`use` and `modify`) speaks of people. Applied to animals too.
- **A declined making** (tt6290584, "Gene editing would fix all." / "I don't want another child."). A declined `create` has no product to list. Not coded, doubt written.
- **Embryo transfer after the embryos are made** (tt6290584, "you've miscarried again"). No act is named for it. Coded `use`, the mother as `carrier`, after the `create`.
- **Theft and sale of a pathogen** (tt11012250, "the stolen bioweapon"; "an exchange between Edon and the jihadist brothers"). §5.2 gives the patients of a theft but not the act. Coded `use`.
- **Ordinary conception that ends a story** (tt5311542, "Ellie becomes pregnant"). A `create` that is not genetic: `expression` coded `not_applicable`, and the validator warns.
- **Technique of a eugenic sterilisation** (tt5311542): the examples allow "`selection` or `none`". Used `selection`, and `none` for the abortion and the killings.

## (b) Values missing from the lists

- `relation`: kin more distant than parent or sibling (Kurt and his aunt Elisabeth, tt5311542). Proposed `genetic_relative_of`.
- `act`: nothing for stealing or selling a sample (tt11012250).

## (c) Where the sheet did not decide, ranked

1. Whether psychic fusion is a genetic `modify` (tt5884052): decides four actions and the `altered` origin of six participants.
2. Whether the girl at the end is coded as Zoe's clone when the dossier says her birth is not explicit (tt6290584).
3. Whether the buyers leaving the live virus is an act on the thread (tt11012250).
4. Whether a man despised for his family line has `genetic_status: lineage` (tt5311542, Kurt).
5. Whether a story ends in `transformation` when the being is changed back (tt12637626, Konga).

## (d) Units too thin to code

None: no work was coded in units.

## (e) Minutes per work

Approximate, from clock readings between works; reading of the next work overlapped with coding.

| Work | Minutes |
|---|---|
| tt5311542 | 2 |
| tt5884052 | 2 |
| tt6290584 | 1.5 |
| tt11012250 | 0.5 |
| tt12637626 | 1 |

`scratch/` holds the helper scripts that wrote the files (`h.py`, `w1.py` to `w5.py`), a check of the quotes (`quotes.py`) and an unused `run.sh`.
