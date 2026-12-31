# Rulings on the assisted reproduction list (the curator, 2026-12-24)

- The selection is made from scratch: nothing is moved in by hand from the genetics batches.
- The titles found only through our own genetics database (`found_only_in_our_database.json`, 97) are left out, unless an independent search also finds them.
- Coded: all the works driven by the technique from before 1990 (64 before checking), and 150 at random from 1990 on (of 450). A series counts once. Order: `order.json`, seed 20261224; go down the random list, checking that each qualifies, until 150 do.
- Out: surrogacy; clones; aliens and the supernatural, unless a human doctor or laboratory uses the technique. The 150 are reached by going down the random list past the works that do not qualify.
- Chosen by which technique is used, never by its purpose or outcome. Group A: insemination, donation, IVF, embryo transfer or freezing. Group B: artificial wombs and hatcheries without cloning; all are coded, and analysed apart from A.
- Selected 2026-12-24: `selected.json`, after three blind checkers applied these rulings to all the early works and the first 260 of the random list.
- A series is coded by one of its stories on the technique, taken at random; a story that runs over several episodes is taken whole (the curator, 2026-12-24).

## After the evidence (the curator, 2026-12-29: agreed with the session's recommendations on `open_questions.md`)
1. A story that shows only the consequences of the technique (a child looks for the donor) is **in** when it exists because of the technique.
2. Infertility with only tests, drugs or timed intercourse is **out**.
3. The technique planned, refused, faked or claimed, and never done, is **in** when the plot turns on it.
4. A surrogate, with the IVF only implied, is **out**.
5. Rare techniques in people (ovarian tissue frozen, a uterus transplanted to receive an embryo, embryos made for research) are **in**; techniques used on animals are **out**.
6. *Sacrifice* (tt0008825) is **out**: its sources disagree on whether it has any technique.
- All the works of the list are coded, 199 less those that fall out; the eleven with a coding are coded again with the shared rules. The rules go into the shared sheets when `run_u` has ended.

## The draw of the series' stories (the session, 2026-12-29)
- `stories/`: 270 rows of the evidence judged by two blind readers each (`brief.md`), 261 alike; the session settled the other nine and the grouping of three serials (`draw_stories.py`, with the reasons).
- 85 series, 165 stories, one drawn of each with the same chance (`drawn.md`). *Hades Project Zeorymer* (tt0158772) has none: clones. 197 works remain, before the scope check of the films.
- Dates (`stories/make_list.py`, `list.json`): each drawn story has the year of its first episode. 197 works: 20 before 1978, 25 in 1978-1989, 46 in 1990-2009, 106 from 2010 on; only *Law & Order* changes period.
- A story in one episode is coded as that episode; a longer one as one whole work, with only its own evidence. The evidence is of 24 December, before several fields existed: it is to be completed under the final rules.
- Trial: eight works of the list (`stories/trial.json`), one or more for each new ruling. If the rules change after it, they are coded again with the rest.
- 29 Dec, 21:28: the trial (`runs/shared/run_v`) started before the shared rules were released, with its own copy of them (`run_v/rules/`; its builder is `rules/sheets_build/`). New there: `REPRODUCTION_LIMITS` in `rulings.py`; in the facts, a technique planned, refused or faked on which the plot turns is coded, an exception to "plans never carried out: not coded"; three examples; how to write the evidence of one story of a series (`<id>.story.md`). Proposed by the session and **confirmed by the curator on 29 Dec**: treating infertility with no technique is `medical`; a technique called off or refused is coded as an act that was stopped, a faked one as a deception (`conceal`). To merge: the same edits in `runs/shared/sheets_build/`, a rebuild, and a comparison with `run_v/rules/`.
- The trial ended on 29 Dec, 22:11, with no errors. Seven clarifications of the session for the rest (`runs/shared/run_w`, 189 works, `stories/make_run.py`) are in `runs/shared/run_v/doubts.md`, **to be confirmed by the curator**. The rules to merge into the shared ones are those of `run_w/rules/`.
- 29 Dec, 23:00: evidence of the 189 works done (11.2 M tokens). *Picket Fences*: the drawn story is of "Cross Examination" (tt0674678), filed since 24 Dec under "Strangers" (tt0674723) because the two OPUS subtitle files are swapped; corrected in `make_list.py`. It is coded in `runs/shared/run_x`, with *Modern Family* again; `run_w` has the other 188.
- An evidence agent wrote over 17 saved source pages of three series (tt18079692, tt20227130, tt20450344; not in git) and rebuilt them from the page cache; `enrich_4` and `enrich_5` of tt18079692 may be swapped. The old evidence does not cite those two.
