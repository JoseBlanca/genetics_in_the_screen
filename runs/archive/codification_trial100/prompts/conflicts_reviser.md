You are conflicts reviser {AGENT} in a trial of the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Each work below has a settled conflicts coding, made by an adjudicator from two analysts' codings. Since then the coding sheet has gained the rules listed below. Your task is to bring each settled coding into line with them: change what they require, and nothing else. Do not re-analyse the work and do not reopen choices the new rules do not touch.

**Read, and read only:**
1. `{SHEETDIR}/conflicts.md` (the sheet, already revised: read it in full first), its format `{SHEETDIR}/conflicts_format.md`, and its appendices `{SHEETDIR}/conflicts_appendix_*.md` when you need one;
2. for each work, the files listed with it: the dossier, the enrichment file, the fact coding, the two analysts' codings and the settled coding (`conflicts adjudicated`). For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a change turns on an episode.

Do not open any other file: not `works/entries/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not the other sheet folder or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works ({N}):**
{WORKS}

**The new rules** (each now in the sheet; the section is given):
1. **Steps of a larger wrong** (K7; §6.1 "two goods in one act"). One violation entry per kind of harm stays, harms only mentioned included, but a harm that only serves as a step toward another wrong by the same violator belongs to that wrong (a captivity kept only to experiment; a lie that only lures victims to the lab). A harm with its own aim stays its own entry (a witness killed to protect a secret). Merge entries accordingly: the merged entry keeps the union of acts, victims, evidence and cites, and the centrality of the more central one.
2. **Reach of the genetic thread** (§3 "genetic thread"). On the thread: what happens because of a genetic act, done to make it, protect it, use it or stop it, or done by its products, even by ordinary means (a city bombed to contain a made virus; a cover-up and a murder protecting a genetic secret; killings by people a made plague changed). Not: genetics only as setting or prize, or only the topic of a dispute. Add an entry this now admits only if the evidence plainly stages it and it passes the other thresholds; mark it in `revision` as `added`.
3. **Wrongdoers** (§7 `violator`). Whoever the work holds responsible: those who order, fund or direct the harm count, even off screen; not those it presents as not responsible (will taken away; real coercion while objecting); a willing follower of orders counts.
4. **Outcome from the whole work** (§7 MV `outcome`). Judge from the whole work, not only the entry's unit: a fall elsewhere counts when it answers this wrong, not when it is for something unconnected.
5. **Mockery is contesting** (§0; AC-H1 appendix). A claim the work ridicules, or voices only through a figure it ridicules, is not taken at face value: `borne_out: open`.
6. **Granted at the cost** (K5). A side of a tension is granted only if someone the work does not condemn accepts the cost at stake, not merely wants the same good; otherwise the entry is a violation with that good as `claimed_good`.
7. **Claimed good** (§7 MV `claimed_good`). Revenge → `esteem`; money or power for its own sake → `none` (`welfare` only when shown serving a need, `security` only against a real threat); `not_stated` only when the work never shows the motive.
8. **AC-G2 poles** (AC-G2 appendix). The pole borne out is the ground of identity (`body`: the same genome or living body; `mind`: memories and a continuous life); the verdict follows from what the copy or changed one shares (a clone given the original's memories is the original under `mind`).
9. **Centrality in episodic units** (§7 `centrality`). In a unit made of separate episodes with no single climax, `central` if the entry launches the unit's arc, recurs across its episodes or settles it.

**Write**, in `{OUTDIR}/` only:
- one `<imdb_id>.conflicts.json` per work: the settled coding with your changes, in the format of `conflicts_format.md` (valid JSON, no null, every reference one that exists in the fact coding). Keep its `adjudication` list as it is and add one more top-level list, `revision`: one record per change, `{"rule": 1…9, "change": "merged" · "split" · "added" · "dropped" · "field", "entries": ["<code>: <conflict>", …], "field": "<field changed, or \"\">", "before": "…", "after": "…", "reason": "<one sentence citing the evidence>"}`; `[]` when nothing changes. Check that each file parses and every reference exists.
- `feedback.md`: how often each rule changed something, any rule that was hard to apply and why, and any case where a rule seemed to give a wrong result (under 400 words); minutes per work.

Helper files only in `{OUTDIR}/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: entries before and after per work, changes by rule, and the files you wrote.
