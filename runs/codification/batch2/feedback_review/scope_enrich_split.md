# Batch 2 feedback: scope check, enrichment, split

116 `feedback.md` files read (60 scope, 31 enrichment, 26 split; the split adjudicators wrote none), checked against the stage rules, `pending_problems.md` and the scope rulings (`main/scope/rulings.json`).

## 1. Summary

| Problem | Stage | Agents | Examples | Status |
|---|---|---|---|---|
| When genetics that sets up the premise makes a work "central" rather than "relevant" | scope | ~38 | District 9 (tt1136608), Cordon (tt3560430) | **new** (rule). The 8 disputes it caused are settled |
| What counts as eugenics beyond "controlling who reproduces" | scope | ~27 | Loophole (tt6034774), Discovery of Witches (tt2177461) | **new** (rule). The disputed works are settled |
| An episode that belongs to two storylines | split | 8 | Strange New Worlds (tt12327578), Discovery of Witches | **new** |
| Same threat across seasons: one storyline or one per season? | split | 7 | The Rain (tt6656238), Chaos Theory, Cordon | **new** |
| What the split records: an arc's episodes with no dossier, a lone genetic season, "left out" | split | ~14 | Charité (tt5337806), Chaos Theory (tt29899148) | **new** |
| Nature vs nurture: free will, and identity, ethnicity or species as the inherited thing | scope | ~16 | Platinum Data (tt2282917), The Other Son (tt2073016) | **new** (wording). Decided in practice |
| A double never described in genetic terms, though the whole plot runs on it | scope | 6 | Infinity Pool (tt10365998), Clones of Bruce Lee (tt0075859) | **new** (wording). Infinity Pool settled |
| Episode lists for the scope check's storylines, which it writes before enrichment | scope | 10 | Get Ed (tt0756486), The Fugitives (tt0457239) | **new** |
| Two-part stories: Part 1's sources cover Part 2 | scope, enrich | 4 | Lewis (tt3695904), Resurrection of the Daleks (tt0562872) | **new** (small) |
| Anthology film or season: what the relevance is judged against | scope | 4 | Secrets of Sex (tt0066349), Charité | **new** (small) |
| Fan transcripts and fan quote pages as dialogue | enrich | 3 | Chaos Theory, DS9 "The Quickening" (tt0708634) | **new** (small) |
| Routine DNA scans in episodes, and whether they get an episode dossier | enrich, scope | 3 | Sherlock Holmes in the 22nd Century (tt0218791) | **new** (small) |
| How to count the cap of ~25 quoted lines | enrich | ~11 | Inferno, Speed Grapher ep. 13 | **new** (minor) |
| "How each scientist is presented" when nobody on screen does genetic work | enrich | ~10 | Agent Red, Sardar 2, Strange New Worlds | **new** (minor) |
| Weaponised pathogen with no genetic framing | scope | ~14 | The Quickening | decided |
| An episode dossier for every episode when the premise is genetic | enrich | 11 | Cordon, Chaos Theory | decided |
| `enrich_context.py` does not print episode dialogue paths | scope | 8 | Speed Grapher, Cordon | known |

## 2. New problems, ranked by how much they affect the coding

**1. Central or relevant when the genetics sets up the premise.** This was the commonest doubt and caused 8 of the 23 scope disputes. The sheet gives only a floor: genetics that creates the premise is "at least relevant". It also says "a series whose premise is genetic is central". Agents could not tell whether "the story is about it" means the plot's mechanism or its theme. Typical cases: a weapon chased as a prize (G.I. Joe), an outbreak story about the quarantine (Cordon), a franchise spin-off (Chaos Theory). Your rulings already show a line: central for District 9 ("the plot runs on Wikus's hybrid DNA"), Darians (the mystery, reveal and climax) and the series premises (clone Moriarty, the Os Mutantes); relevant for The Quickening, The Last Mimzy and Cordon. **Recommendation:** add to "Relevance" in `evaluate_titles.md`, with a pointer from step 3 of `scope_check.md`: "Premise genetics is `central` when the plot keeps running on it: the making, spread, testing or made nature of the genetic thing drives the main conflict, or uncovering it is the story's mystery and climax. It is `relevant` when it only creates the threat and the plot is about something else (escape, quarantine, a chase for a weapon). A series is `central` when its genetic being or project is present throughout, `relevant` when it is one season's or one villain's."

**2. Eugenics beyond "controlling who reproduces".** The definition does not cover cases the agents met, and your rulings went beyond it. Counted as eugenics: culling or excluding carriers (the Darians' purge, Loophole's "invalids", the cull of the blood-rage line in Discovery of Witches, Cagaster), breeding and culling to get one heir (Ego), and engineering a superior race (Khan, Blade II, The Fugitives). Both checkers left out the enhancement of individuals (Alien: Romulus, The Mutations) and a cull with no selection (Inferno). **Recommendation:** reword the eugenics row of `evaluate_titles.md` as "Improving a people's or a line's heredity, or ridding it of a heritable trait, by controlling who is born or who survives: breeding programmes (also for a single heir), forced sterilisation, culling or excluding carriers, hereditarian policy, programmes to make a superior race. Enhancing individuals with no aim for a people or line is genetics only." Your call: it changes the rubric.

**3. An episode in two storylines.** The rule "every episode is in at most one storyline", which `code/storylines.py` enforces, cut stories short. In Strange New Worlds, S1E3 and S2E2 carry both Una's and La'An's arcs, so La'An's arc lost its start. In Discovery of Witches, two arcs share season 3 and end in one finding, so both splitters fell back on "whole" (the series coded as one story). In Sherlock, two episodes with their own genetic plot had to be put in the clone's arc. **Recommendation:** in the "storylines" row of `facts.md` §2 and in `split.md`, write: "An episode that carries scenes of two storylines is listed in both; each action is coded in the unit whose story it moves. An episode whose genetic plot is a move in an arc's struggle belongs to the arc, not to a stand-alone storyline." Allow it in `storylines.py` too.

**4. The same threat across seasons.** Agents read the example "(one threat per season: one storyline per season)" as a default split by season. They hesitated over The Rain (the same virus, but its aim turns from cure to spread), Cordon (season 2 adds profiteering on the cure) and Chaos Theory (one villain hands over to another). The two splitters of Chaos Theory differed, and the adjudicator joined seasons 3 and 4. **Recommendation:** in `facts.md` §2, replace the parenthesis with: "(*Heroes*, a new threat each season: one storyline per season). A season break, a new villain, a change of sides or of aim does not start a storyline while the same threat or project is unsettled."

**5. What the split records.** (a) In Charité only season 2 is genetic. The split had to be "whole" (the check rejects "units", one storyline per story, with a single storyline), and "whole" carries no list of episodes, so later coders are not told which six episodes are the story. (b) Under the new dossier rule, arc episodes without a dossier are not listed. In Chaos Theory, Santos's arrest (S3E10) and Dodgson's death (S4E8) are known only from the enrichment. (c) It is unclear what goes under "left out" (the list of stories the split leaves out, with the reason) when the series is "whole". **Recommendation:** in `split.md`: give "whole" an episode list when the genetic story is confined to some episodes (or allow "units" with one storyline; `storylines.py` line 125); list every episode of an arc from the enrichment table, marking those without a dossier; use "left out" only for genetic stories set aside.

**6. Nature vs nurture boundaries.** Your rulings mapped "choice, not blood" to nurture (Platinum Data, Loophole, The Other Son). You also counted inherited ethnic or religious identity as "what makes the person" (The Other Son). **Recommendation:** add both to the biological-versus-social-parenthood ruling in `evaluate_titles.md`, with Suddenly Human (human by birth, Talarian by upbringing) as a second example of identity.

**7. Doubles never described as genetic.** The rule that clones "the story barely frames in genetic terms" are a mention clashes with the premise floor. You ruled Infinity Pool a mention. **Recommendation:** one sentence in "Prominence": "a copy made by a machine, never described in genetic terms, is at most `mention`, however much of the plot it carries."

**8. Scope storylines before enrichment.** The scope check runs before any episode dossier exists, yet its storylines ask for episode ids. Agents left them empty, listed whole seasons or guessed. The split step now decides storylines. **Recommendation:** in `scope_check.md`, make `episodes` optional ("[] when the sources do not place it") and say the split step fixes the units.

**9–14. Smaller gaps, one line each (recommended wording):**
- Two-part stories (Lewis Part 1's sources hold Part 2's reveals), in `scope_check.md` and `enrich_dossiers.md`: "judge and describe only this part; mark material from the other part."
- Anthology film segments or seasons (Secrets of Sex, Charité), in `scope_check.md`: "judge the work's relevance by the share its genetic segment or season holds; give the segment's own in a doubt."
- Fan transcripts and quote pages, in `enrich_dossiers.md`: "a fetched page (`enrich_N`), checked against the episode like a subtitle file, with a dialogue check line."
- Routine DNA scans (Sherlock), in `enrich_dossiers.md`: "an episode whose only genetics is DNA identification gets no dossier; list it as 'DNA forensics only'."
- Quote cap, in `enrich_dossiers.md`: "count each quoted passage once; a few words inside a paraphrase do not count."
- No scientist on screen, in `enrich_dossiers.md`: "describe those who make, hold, order or study the genetic thing; for a pathogen, the lines on its making and nature."

## 3. Operational notes

- **Wrong dialogue files, still marked "verified: pending":** The Quickening has DS9 "To the Death" (3 agents). Resident Evil: Afterlife has *Degeneration* (3). Dune (1984) has the 2000 miniseries (1). Mislabelled series files: Charité's file is S3E1, The Rain's is 1.2, Sherlock's is a compilation of S1E1–3, Daleks Part 1 is partial. In Speed Grapher, episodes 10 and 13 share lines. The enrichers' verdicts still need applying.
- **webget:** 7 agents asked for `--save`/`--out` that writes the URL first. The `[cache]` line goes to stderr, so the URL ends up twice or not at all. URLs with `?` need quoting in zsh. Netflix pages fail with IncompleteRead.
- **Sandbox:** shell loops, variables, braces, `sed -i` and `cd` with a redirect are refused, so about 8 agents wrote scratch Python helpers. Worth a line in the prompts.
- **Stray files:** `works/sources/tt0938458/` holds all 24 Speed Grapher subtitle gz files and an empty `manifest.json`. `tt0078404/enrich_1.txt` is a failed-fetch note. `tt29899148/enrich_5–6.txt` are empty stubs. Some dossiers cite sources that are not cached (Blake's 7 "The Web", Origin, 626 Evolution, two Murdoch/Leyla episodes).
- **Sources:** IMDb, TV Tropes and several review sites return 403. Wayback TV.com has 2000s recaps (space requests 8–10 s). The scope prompt is unclear on whether `works/sources/<id>/wikipedia_*.txt` may be read.
- **Timing:** scope 2–8 min a work; enrichment about 3–4 min a film, 10–40 min a series. The Chaos Theory forks hit the 5-hour usage limit. Os Mutantes used about 5M tokens in forks, now moot under the telenovela rule. Split took 1–6 min a series.

## Settled by the rules already

- Wild Child (a spoken "born / made abnormal" dispute is explicit framing); Greystoke (a maker's interview counts); Mork & Mindy (genes against "personality" without upbringing is not nature vs nurture); Class of Nuke 'Em High 3 (ruled nurture).
- Moon Child (a disease never presented as inherited does not count); CSI: Miami XYY ("genetic science at work"); Felidae, Murdoch (eugenics without genetic technology is eugenics only); blood-group paternity (not DNA identification); World War Z, Tamala (ruled).
- Split: a villain of the week inside a serial, or a recurring clone villain's new schemes, stay in the arc while its conflict runs; SNW S1E1's genetic disguise is a means ("would tell another story"); arc episodes with little genetics stay ("an arc lists every episode with a dossier").
- Enrichment: Speed Grapher 1.16, a part-recap with new genetic material, keeps its dossier; single episodes with their own entry are treated as films.
