# What the creators said they meant

A study independent of the coding and of the evaluation pipeline (agreed with the curator, 2026-12-24): what the creators
of a work declared, outside the work, about how it portrays genetics. It is later compared with the codings, as an
external check. A gap between the declared intention and the work is a result, not necessarily a coding error.

**Coders of the main pipeline must not read this folder**, and nothing in it goes into dossiers, entries or codings.

## Design
- **Creators:** writers, directors, showrunners and the novelists of the source works. Producers are recorded, apart.
- **Group A, new works:** not coded, drawn or used as an example when chosen. To be coded later as a labelled, hand-picked
  set, apart from the random draws, and excluded from future draws.
- **Group B, famous examples:** named in the coders' sheets, so never a blind test. Reported separately.
- **Statements:** exact, dated, linked. Specific ones (what goes wrong or right and why, or a reason for a story choice)
  carry the conclusions; generic ones ("a cautionary tale") do not.
- **Steps:** one agent per work collects (`brief_collect.md`); two agents summarise the declared intention from the quotes
  alone, then agree on one summary; the curator reads the 10 pilot summaries before the study grows to about 50 works.

## Pilot
| Group | IMDb | Work |
|---|---|---|
| A | tt0369610 | Jurassic World (2015) |
| A | tt1318514 | Rise of the Planet of the Apes (2011) |
| A | tt1189073 | The Skin I Live In (2011) |
| A | tt1270798 | X-Men: First Class (2011) |
| A | tt20225374 | Vesper (2022) |
| A | tt0119116 | The Fifth Element (1997) |
| B | tt0107290 | Jurassic Park (1993) |
| B | tt0119177 | GATTACA (1997) |
| B | tt1334260 | Never Let Me Go (2010) |
| B | tt1598778 | Contagion (2011) |

## Log
- 2026-12-24: 366 statements collected for the 10 pilot works. Every quote was compared by the main session with the saved page
  (`scratch/`, not in git): all 366 are there.
- *GATTACA* 17-19 left out of the summaries: Niccol speaks of *In Time*. `quotes.json` is what the summarisers read.
- Summaries by `brief_summary.md`: two summaries per work (A, B), written independently; then one agreed summary.
- Agreed summaries by `brief_agree.md` (A drafts, B checks against the quotes), all in `pilot_summaries.md`. Labels added there: harm and benefit in
  the work; a good aim or wonder alone is not a benefit (the main session's rule, confirmed by the curator on 2026-12-24).
- 2026-12-24, the curator: the *Jurassic Park* filmmakers' label goes from mixed to negative (the cures are real-world, the danger is the film's theme).
  The study grows to about 50 works; the curator sees the list before any collection starts.
- 2026-12-24: 40 works proposed in `extension_list.md` (27 new, 13 famous), waiting for the curator.
- 2026-12-24: the curator approved the 40 works; the 27 new ones are reserved. Collectors run as separate headless sessions, so that they do not see
  this session or our ratings: `runs/codification/batch4/run_waves.sh` (this account) with stage `enrich` (the stage that has WebSearch), prompts in `rendered/enrich/`,
  results in `launch.md`. The page limit in the brief goes from 25 to 50, which is what the pilot agents needed.
- 2026-12-24: trial wave of 5 (138 statements); all quotes found on their saved pages (`scratch/check_all.py`). Of *The Twilight of the Golds* only the playwright speaks, in 1993, about the play. The other 35 started.
- 2026-12-24: paused at the curator's request until the next 5-hour window (17:50); 10 of 40 collected. *The Titan* had one general statement and is replaced by
  *The Bourne Legacy* (tt1194173, reserved), still to be launched once the runner has finished.
- 2026-12-24, evening: the 40 collected. Every quote compared by the main session with its saved page (`scratch/check_all.py`; by hand for scans, a Word file
  and pages with broken encoding): all are there. The *Lorenzo's Oil* quotes from Cinema Papers were checked against the Ozmovies transcription.
- Summaries by `brief_summary2.md`: the pilot's brief plus the label rules settled in the pilot, so that harm and benefit are judged twice independently
  (in the pilot they were added only in the agreed version). Fresh blind sessions, groups in `rendered/summary/`.
- Agreement in two steps by new blind sessions, neither of them an earlier summariser: `brief_draft2.md`, `brief_check2.md`. The transcripts of the A and B summarisers were searched: none opened the other summary, our ratings or the web.
- 2026-12-24, night: the 40 agreed and checked: `extension_summaries.md`. All 50 against our site ratings: `comparison.md` (`scratch/make_comparison.py`). Which works declare
  a view, and from which voice, is the main session's reading. 42 rated, 25 comparable, 15 with the same label; in 8 of the 10 others we say negative and the creators mixed.
  Known flaw: "harm in the work" also took in inherited disease (*Still Alice*, *The Time Traveler's Wife*), so it is not used in the comparison.
- 2026-12-25, the curator: works can end as "no evidence of intention". Five moved there by the main session, since their makers do not judge genetics itself:
  *They Cloned Tyrone*, *Mickey 17* (the curator's two), *Crimes of the Future*, *Idiocracy*, *I Origins*. Now 42 rated, 21 comparable, 13 the same,
  8 where we say negative and the creators mixed. The figures of the entry above are the earlier ones.
- 2026-12-25: the coding of the 33 works is planned in `coding_plan.md`, with the comparison fixed in advance; it waits for the curator's approval.
