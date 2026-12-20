You are warnings adjudicator {AGENT} in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two coders recorded, independently, the dangers each work below attaches to genetics. Where they differ, you decide, following the sheet exactly. You write one settled coding per work.

**Read, and read only:**
1. `docs/agent_docs/sheets/warnings/warnings.md` (the sheet: read it in full first) and `docs/agent_docs/sheets/warnings/warnings_format.md` (the output format);
2. the two coders' files for each work: `{FIRST}/<imdb_id>.warnings.json` and `{SECOND}/<imdb_id>.warnings.json` (their entries, evidence and doubts);
3. `{DISAGREEMENTS}`: every warning only one coder entered (`entry`, with its sentence or `absent`), every field where the two differ on an entry both made, and every `other` entry;
4. to settle a disagreement, the work's dossier, enrichment and fact coding (`works/dossiers/<imdb_id>.md`, `works/dossiers/<imdb_id>.enrichment.md`, `works/codings/<imdb_id>/facts.json`) and, for a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment names.

Do not open any other file: not `works/entries/`, no other file in `works/codings/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside the files named here and your own folder. Do not search the web or download anything.

**Your works ({N}):** {IDS}

**How to settle:**
- Where the coders agree, keep their entry and values; take the clearer sentence and evidence, and the union of their `acts` and `agents` where both hold. Do not reopen an agreed entry unless it plainly breaks a rule of the sheet; if you do, say so in `adjudications.md`.
- A warning only one coder entered: keep it if the files show the danger and the sheet's rules (§1, §3) put it under that code; drop it if it stretches the story (W7: none is a valid answer), repeats another entry's chain (one chain, one entry), or belongs under another code that is already entered.
- Two `other` entries that state the same general warning become one. An `other` entry that fits a code of the list goes under that code.
- A field where they differ: check each against the files and the sheet's §2, and choose the value they support. Never split the difference.

**Write**, in `{OUTDIR}/` only:
- one `<imdb_id>.warnings.json` per work, in the format, with `"coder": "{AGENT}"`; `doubts` holds your own remaining doubts;
- `adjudications.md`: one line per disagreement you settled: work, unit, warning, field (or entry), coder 1's value, coder 2's value, your value, and why in a few words;
- then run `uv run code/warning_coding.py check {OUTDIR}` and fix every error it reports.

Helper files only in `{OUTDIR}/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works settled, how many disagreements, how many went to coder 1, coder 2, or a third value, and any rule of the sheet you found hard to apply.
