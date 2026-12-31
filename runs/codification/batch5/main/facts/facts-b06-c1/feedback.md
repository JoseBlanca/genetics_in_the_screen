# Feedback, facts-b06-c1

## (a) Rules that were unclear

- **`trait` of a made germ** (tt0559162, "a scientist who created a lethal plague"; tt0189973, Suzuki's biological weapons). §5.4 says how to code the technique, not the trait. I used `disease`.
- **A product's body used for a designed property, not for its genes** (tt0190273, "held her and used her blood as a drug"). §5.4 makes a `use` genetic when DNA or genetic material is taken for its genes; §5.5 `by_heredity` covers "a designed nature". I coded `by_heredity: yes`, technique `none`, so the act counts as genetic.
- **Eugenic crimes with no reason stated act by act** (tt0178223, "He'd sterilized her, too"; the gassing selections). The film calls the work race hygiene in general. I coded `by_heredity: yes` with a doubt.
- **Killings in a psychiatric clinic of the Nazi period** (tt0178223, Hilde Rohm's two injections). By S1 alone they are barely on the thread; they are coded because they drive the lawyer's story.
- **`experimental` on the making of a being** (tt0703703, Ryan; tt0190273, Lix). The rule speaks of a living patient; a being made by an untried method is only half covered. I used `yes`.
- **`access` when one being is made for a use in one laboratory** (tt0190273, Lix; tt0703703, Ryan). `imposed` ("made or bred for it") and `not_applicable` ("no intervention ordinary people meet") both fit. I used `imposed` for Lix, made for her blood, and `not_applicable` for Ryan.
- **A regime of the past in a film set in the present** (tt0178223). `regime` and `access` describe the camps, not the society of the trial.

## (b) Values needed and not in the lists

- `trait`: what a germ is designed to do (lethality, spread).
- `genetic_status`: a twin or triplet of unstated kind (tt0178223); coded `identical_twin`.
- No formal `proposals` were written: the closest values served.

## (c) Where the sheet did not decide, ranked

1. tt0189973: the double is only "implied to be his clone", by one source. Coded as a clone, with a `create{cloning}` and a doubt.
2. tt0178223: which of Mengele's acts are `by_heredity`, and whether the clinic killings belong to the thread.
3. tt0190273: whether taking the engineered blood is a genetic act.
4. tt0190273: dossier and enrichment disagree on whether the ending is known. I followed the enrichment: `thin`, no `story_end`.
5. tt0559162: whether Othon dies of the plague or of his head wound. Coded as the plague.
6. tt0189973: two men are both called "Suzuki" in the dossier; the acts are shared between them.

## (d) Units too thin to code

None: no work is coded in units. tt0190273 is `thin` as a whole.

## (e) Minutes per work

Whole session about 7 minutes by the clock, from reading the sheets to a clean validation. The JSON of the last four works was built and validated together, so the split is approximate.

| Work | Minutes |
|---|---|
| tt0189973 | 3 (with the sheets, and some refused shell commands) |
| tt0559162 | 1 |
| tt0178223 | 1 |
| tt0703703 | 1 |
| tt0190273 | 1 |

## Notes on procedure

- `central_conflict` was written after reading each work's files and before its coding, and not changed. For tt0178223 its files were read before the coding of tt0559162 was written out.
- The full files were expanded with `jq` from the short versions in `scratch/`. `scratch/expand.jq` and `scratch/build.sh` were not used in the end.
- Two validator warnings left on purpose, both a harm on a `product`: Lix's need for blood (tt0190273, action 1) and Sheila's fatal disease (tt0703703, action 1). Both are shown suffered.
