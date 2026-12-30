# Doubts and notes of run_u. Not for coders

The psychologists' list (`runs/mind/psychologists.json`, 90 works), coded from 29 December 2026: the 86 with no coding before. The other four (tt0075923, tt0349995, tt15170164, tt5017936) keep their codings of `run_r` and `run_s`.

## Evidence
- *Nothing to Fear* (tt0519606): the program that fetches subtitles gives the text of another episode ("Two-Face"); the evidence agent saw it and used the right one. The file in `cache/opus/texts/` was
  replaced by the right text (from `cache/dialogues/`); the wrong one is in `logs/superseded/`. The dialogue of every other work matches the one the list was drawn from.
- *Psy-Warriors* (tt0163799): the section on the series was missing and was added by another agent.

## Scope
- 71 of 86 agreed. The session settled the other 15 (`scope/rulings.json`, by `runs/mind/coding/settle_scope.py`); where the two checkers split on psychology, the readers of the list broke the tie.
- **Out, both checkers agreeing, not replaced** (as in the earlier batches): *Scary Movie 2* (tt0257106, the sleep study is only a pretext) and *Perfect Strangers* (tt6101820, the psychologist is only spoken of).
- **Coded, but psychology does not drive them:** *Maxie* (tt0095679, medical), *Exam* (tt1258197, medical and medical research), *Hollander's Woods* (tt4659186, psychiatric), *See You Tomorrow*
  (tt3824950, profession not stated). To be left out of any count about psychologists.

## Result (30 December 2026)
- 84 works coded in full and settled into `runs/shared/codings/`; 2 out. No derivation errors, rules unchanged from start to end. About 38.4 million tokens, cache reads apart. The facts stage stopped for
  50 minutes on 29 December, when its session ended while waiting for the limit; no agent was cut off and nothing was coded twice.
- `psychological` is portrayed in 80 of the 84: 32 negative, 22 positive, 19 mixed, 7 neutral. Counts of the program, without weights: not an analysis. The other 4 are those named under Scope.
- Confidence low in 10 works.
- Feedback of the coders: all 269 files read, by one agent, which compared its claims with the settled codings.

## Codings that may be wrong (nothing changed)
The agent found these in the settled files as the coders say; it does not follow that the coding must change.
- *Case 347* (tt7821116): act 8, Mia examining the sleeping Alex, is coded as done; the dossier says only that she decides to. Her `weighs_people_first: no` rests on it.
- *The Missing Page* (tt7339172): letting Hannah go has `by_omission: no` and no harm in the facts, and `yes` in the main conflict.
- *Psy-Warriors* (tt0163799): the conflict on freedom names two violators whose act is a third person's.
- *Nothing to Fear* (tt0519606): the henchmen are victims in a conflict, and no coded act harms them.
- *The Pit and the Pendulum* (tt1311082): Dimitri's violations end `redeemed`, though he goes on; `medical_research` may be missing.
- *Relative Strangers* (tt0425395) and *Princesse Marie* (tt0363801): Richard and Marie practise, but are `lay` in facts or judgements and `clinician` in the practitioners' sheet. Dr Schur is missing from the second.
- *Unforgivable* (tt0118041): Paul's `weighs_people_first` and `turn_after` rest on his beatings, not on his later practice.
- *The Empty Mirror* (tt0116192), *Afterimage* (tt0708498): a central matter is an act without a conflict entry, or an entry without its act.
- *The Eye* (tt0325655): deaths that no source states. *Exam* (tt1258197): who takes the pill.
- *Trip* (tt10887736): Samantha is among the agents of her own suicide, which is `condemned`. *Enter the Dangerous Mind* (tt2229377): `condemned` with no known agent.
- *Antichrist* (tt0870984): a conflict and warning E1 blame the therapy for the violence; no source does.
- *Hollander's Woods* (tt4659186): the psychiatrist's murders are left out on purpose.
- Acts of therapy with field `none`: *The Unsaid* (tt0258967) 6, *One, Two, Many* (tt0882755) 4 and 7, *Vanilla Sky* (tt0259711) 7.
- In about 23 works somebody killed by a coded act has no `story_end`.
- Not checked: *You'll Die at Midnight* (tt0091553), negative though the killer's crimes are not acts of psychology.

## Thin evidence, by the coders' own account
- Poor translations: *Bhari Taraganam*, *Episode #1.36*, *Episode #2.3*, *Crackdown Mission*.
- Thin, or ending unknown: *A Killer in Every Corner*, *Error in Judgment*, *Control Factor*, *Heir*, *The Red Room*, *God of Dreams*, *10½*, *The Last Client*, *Case 347*, *Camp Dread*,
  *Enter the Dangerous Mind*, *Cry in the Woods*, *One, Two, Many*, *Generic Thriller*, *Forgotten Sins*, *Trip*, *Episode #1.1* (tt3249968).

## Rules the coders found unclear (not changed)
Counts are of batches in one stage and approximate. The main ones are also in `runs/codification/pending_problems.md`.
- **Raised in `run_r` too:** how much of a crime plot belongs to the thread (facts ~14, conflicts ~10); a childhood or trauma as an account of what someone is (~12); treatment that serves the therapist (~10);
  experiments on the mind with drugs or implants (~10); the field of unclear professions (~10); consent "never stated" (~4); harm to those who treat (~5); `dystopia` (overruled 4 of 4).
- **Warnings:** no sentence for controlling minds or psychology as a weapon (~11); what a "serious harm" is, above all deceit without injury (~13).
- **Judgements:** which elements to list beyond the minimum, and what a field's "main act" is (17); which entries to name under a fate (~12); arguing against bad practice scores as if against the field (~8);
  a mocked practice that harms nobody (~8); who "runs" work of the mind (~8); a criminal practitioner (~7).
- **Conflicts:** who is bearer, victim or violator (~15); `prevails`, `unpunished`, `redeemed` and untold endings (~12); K7 (~11); `whose` in MT-D2 (~8); no vice for revenge (~8).
- **Scope:** "only spoken of" against "created the premise" (~11).
- **Practitioners:** `capacity` of lay helpers (~15); `alone` or `team` (~11); `method` does not suit therapists (~9); `balanced` is not defined (~7).
- **Tags:** none for therapy without illness (~8) or mind control (~6); the rules for `nature_nurture` (overruled 6 of 6) and `human_experimentation` (5 of 5) fire wrongly.
- **Sheets and program:** J3 says that `no_ending` carries nothing and §4 carries `condemned`; the adjudication of conflicts has no `issue` for `whose`, `source` or `at_stake`; `practice_status: not_applicable`
  and unnamed agents, as in `run_r`. One agent says `code/webget.py` fails on addresses with letters outside ASCII (not tested).
