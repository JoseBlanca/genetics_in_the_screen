# Batch 4: problems and notes waiting

Rule problems found while coding batch 4 (not written to `pending_problems.md`, which batch 3's session writes).

## Launching

- **Project memory reached headless coders** (session, 2026-12-23): `claude -p` in this folder loads the account's auto-memory
  index, which on batch 4's account names curator rulings (e.g. creations against natural mutants). Tested, and switched off in
  `batch4/run_waves.sh` with `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` before any coder ran. `batch2/run_waves.sh`, which batch 3 uses,
  does not set it; batch 3's account has its own, shorter memory (3 notes). Not changed: it is the other session's.

## Subtitle files that hold another episode's dialogue (scope checkers, 2026-12-23)

- `tt0779668` (*The Simpsons* "Lisa the Simpson"): another *Simpsons* episode (Moe, Renee and the wrecked car).
- `tt2215186` (*Geneshaft* 1.13): appears to repeat 1.3.
- `tt3661784` (*The Tomorrow People* finale): holds 1.20 (`tt3679474`).

Do not quote them for those episodes.

## From the enrichment (2026-12-23)

- **Z-Mom (`tt31173249`), for the curator.** The dossier's only source was a Wikipedia article deleted on 2026-12-20 as presumably
  written by an AI. The scientists, the experiment and the immunity are in no other source found; the producer's synopsis tells of a
  zombie virus with no stated origin. Its place in the database rests on that article.
- **Other cached Wikipedia articles** may have been deleted in the same clean-up: worth checking `wikipedia_en` sources against the deletion log.
- **More subtitle files that hold another title or episode** (besides those above): Oblivion `tt1483013` (a commentary track); 13 of the 23
  of *Space: Above and Beyond* (map in its enrichment); *Andromeda* 1.13, 1.15, 1.18, 1.22; *24* 3.10, 3.11, 7.12, 7.24; *Z Nation* 3.4 and
  `tt5891628`, `tt5922334`, `tt6006860`; six of *Big Hero 6* season 1 (listed in its enrichment). The enrichers did not quote them.
- **The Fortress (`tt19899752`):** a safety filter stopped its first enricher partway (log kept as `logs/enrich-b33-c1.stopped.json`); the same prompt, run once more, finished.
- **Which episodes count as genetic** (the enrichers' questions on borderline episodes of nine series): left to the splitters and their adjudicators.
- **`codify.py render` does not check that a work's enrichment exists** before rendering its split: *The Fortress* was held back by hand.

- **Storyline label (`tt5515212`)**: the facts coder wrote "Return to Sycorax" for the settled "S3E8 “Return to Sycorax”"; the session corrected the label in its facts file (21 places), nothing else.

## Agreement of the double codings (20 works, 2026-12-23; `main/compare/`)

Facts: genetic acts 0.90, techniques 0.87, traits 0.90, practitioners 0.87, consent 0.85. Lower than in batch 3: outcomes of the main act
0.57 (batch 3: 0.73), access 0.56 (0.91), practitioners' classes 0.75 (0.84). Tags: 908 of 920 cells agree, kappa 0.94.
Works are few, so one or two of them move these figures; look at outcomes and access in the feedback review.

## Conflicts sheet: causes of disagreement the adjudicators name (four of 33 reports read, 2026-12-23)

For the feedback review; no rule changed.
- **How far victims and violators reach** (three reports): a failure to protect, a kept secret, beings only mentioned, the head of an
  organisation, everyone under an attack, an impersonated person.
- **Step or separate entry** (K7; three reports): harms that are only steps, a harm nobody weighs, a step in one storyline serving another's wrong.
- **MT-A1**: whether a catastrophe alone is enough (§3 against §6.2); an invention given up for its consequences, MT-A1 or MT-B2.
- **Vices**: recklessness against ruthlessness; deceit against cover-up. **Claimed good**: "saving the people", `welfare` or `security`.

## Judgements sheet: causes of disagreement the adjudicators name (five of 33 reports read, 2026-12-24)

For the feedback review; no rule changed.
- **Who enters the judged set (§6; all five reports):** a sympathetic victim outside the genetics, a one-scene figure, both maker and user of a
  creature without will, relations and findings that no tension carries, the steps of an investigation the work endorses.
- **What "bears on this ending" covers (§7; four reports)**: read narrowly or widely, so the entries cited for a fate differ.
- **`contested` against `condemned`** for practitioners whose work brings harm, and for violators later redeemed (three reports).
- **`fate_earned`** when someone else brings the ending. **Directions (§9, D5)**: purpose against effect, a disputed diagnosis (D5b or D7).
- **Descriptions of scientists** always differ, and each counts as a disagreement: they inflate the count.
- *The Fortress*, action 31: sheet and appendix seem to conflict on therapy with a natural virus; both analysts gave 0 and the portrayal does not depend on it.

## Batch 5: scope questions left to the curator (2026-12-24)

Their earlier reviews are kept in the entries; the checkers would change three of them.
- **Almost Family (`tt9165444`)**: reviewed as in (nature versus nurture, nature). Both checkers say out: it asks who counts as family. Same question as *Seed*.
- **Roswell, New Mexico (`tt7588054`)**: reviewed as "both". Both checkers say nurture, and would add DNA identification.
- **Designated Survivor (`tt5296406`)**: both checkers would add DNA identification (two subplots).
- One checker each: *Episode #1.12* (`tt26425303`) out; *Anselmi* (`tt3127794`) nurture instead of both. Kept as reviewed.
- **`scope-settle` erases a curator's review** (origin, reviewed, rationale) when a work is settled as `session`, even if only the relevance is new. For batch 5
  the session put the seven records back (`batch5/main/scope/curator_reviews_kept.json`). In batch 3 seven entries lost theirs this way: tt0756509, tt1002863,
  tt0963194, tt0965394, tt1190080, tt8307814, tt14552064 (the old text is in git, before the batch 3 commits). Batch 4 lost none.

## Practitioners and warnings sheets: rules the adjudicators found hard (five reports read, 2026-12-24)

- **`works_with`**: `alone` without positive evidence; assistants against a clinical team. **`organisation`**: a co-creator, a self-employed seller, someone
  whose material is taken by force. **`fate`**: a loss and a gain from the same act; a freed person who loses loved ones.
- **Series**: whether a description of the whole series counts as evidence for one episode.
- **Warnings**: whether `sufferers` includes people only threatened; whether the hurt in a stopped attempt must be the harm the warning names.

## Batch 5: from the enrichers (2026-12-24)

- **Wrong subtitle files**: *Teenage Mutant Ninja Turtles* (`tt0131613`): nearly all of season 5 and four other episodes (map in its enrichment, "Dialogue check").
- **Two series the enrichers doubted:** *The Burning Zone* (`tt0115123`): no dialogue; the only genetics found is one lead's profession. *The Fatal Mission* (`tt7020164`): a wartime germ
  programme in five of its episodes; nobody mentions genes or says the germ was altered. Both kept: the scope rules count weaponised pathogens and a
  character presented as a geneticist, and both checkers agreed.
- Which borderline episodes count: in their `feedback.md`; episodes are left to the splitters.

## Derivation (2026-12-24)

- One reviser fixed four of the five works with errors. ***Z-Mom* (`tt31173249`) keeps one**: with no genetic act in its evidence, the judge gave no portrayal; the sheet (§10)
  allows it and the check does not. If the curator rules it out, the question disappears; if not, sheet and check have to agree.
- **Settling waits for that ruling**: `settle` refuses while any work has an error, and it was not forced. The other 98 works (all but *Z-Mom* and *Seed*, which is out) are ready (checked without writing).

## Batch 5: two series the driver cannot carry on (2026-12-24)

- ***The Clone* (`tt0289800`)**: 250 chapters, no dialogue and no episode dossiers. Both splitters found the same three storylines (the clone; a disputed DNA test; a paternity suit),
  but the check demands episode ids with dossiers and none can be given. Held; both files kept in `split/split-b06-c1` and `-c2`.
- ***Almost Family* (`tt9165444`)**: a series coded only for tags also needs facts (its nature-versus-nurture answer), the facts need a settled split, and the split stage takes only the works coded in full. Held;
  it is also waiting for the curator on whether it stays.

**Settled on 2026-12-24.** The curator ruled *Z-Mom* out, so its derivation error is gone: 98 works settled, 2 out (*Seed*, *Z-Mom*). Whether sheet §10 and the check
should agree on a work without a portrayal stays open for the feedback review.

## Batch 5: agreement of the double codings (20 works, 2026-12-24; `batch5/main/compare/`)

Techniques 0.94, traits 0.91, genetic acts 0.87, practitioners 0.83, their classes 0.82, access 1.00, consent 0.78; tags 98.4% (kappa 0.94). Low again, as in batch 4:
outcomes of the main act 0.58 (batch 4: 0.57), experimental 0.54. The low access figure of batch 4 (0.56) did not come back.

## Conflicts sheet, batch 5 (four of 33 adjudicators' reports read)

The same causes as in batch 4: how far victims reach, a step or an entry of its own (K7), `claimed_good` of a cover-up, vices without clear limits. New: who counts as a bearer of a pole.

## Batch 5, end of the run (2026-12-24)
- The Burning Zone (tt0115123): the only derivation error. No genetic act is coded, so the portrayal is `not_applicable`, which the sheet (judgements §10) and its format allow and the check rejects. Germs used as weapons in two episodes and by The Dawn count as genetic by the ruling of 2026-12-22 but were left out of the settled storylines. For the curator: recode with those stories (recommended) or take it out. If it stays as it is, the check needs changing.
- `settle` refuses the whole batch while one work has an error; `--allow-errors` was not used. 97 works are ready.
- Practitioners: hard to apply were `capacity: other` (may be / may not be not_applicable), `fate` of a foiled plan with a rescue, `organisation` of an owner with a private project, `remorse: none` for someone dead at the start.
- The Burning Zone (tt0115123), recoded in `batch5/fresh` and settled 24 Dec: negative, low confidence, thin sources. "Wild Fire" (a cholera mutated by nuclear testing, not in genetic terms) taken out by the curator the same day, and its `mutants` tag with it; the files as they were are in `batch5/fresh/before_wild_fire/`. Two storylines left, both negative.
- The ruling that a germ used as a weapon counts as genetic was missing from the split rules (`facts.md` §2), the conflicts sheet and the judgements sheet. The curator asked on 24 Dec to fix it: done with `runs/codification/germ_ruling.py` in the first two, and in the shared sheets built from them. `B/judgements.md` was done on 25 Dec, after batch 6 was settled, and the shared sheets were built again (first session).
