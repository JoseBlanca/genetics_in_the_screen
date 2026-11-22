# Reconciliation pass (read after brief.md)

Each input record now carries `previous`: the scope a first agent gave it before the curator issued new rulings. The rulings are now in `agents/evaluate_titles.md`, "Scope: groups and prominence": read that section first. Re-decide every record under it, using `previous` as a starting point. The output format is the one in brief.md, with `eugenics` as a fourth possible group.

What changed (curator decisions):
1. **Eugenics is its own group.** Breeding programmes, forced sterilisation and hereditarian social policy go to `eugenics`. Without genetic technology, such a title is `eugenics` only (it leaves `genetics`). With genetic technology for eugenic aims, it is both.
2. **DNA identification as the only genetic element** is `forensics` only, not `genetics`.
3. **Hereditary disease**: `genetics` plot theme when central and presented as inherited; out if the story never presents it as inherited.
4. **Backstory that creates the premise** is `plot_theme` (Khan, the *28 Days Later* virus, *Jurassic Park* sequels). `mention` only when the genetic element is incidental. Re-check every previous `mention` against this.
5. **Clone stories** are `nature_nurture` too only when upbringing versus genes is an explicit question.
6. Specific titles: *Onyx* and *Treehouse of Horror XIII* are out; *Lilith Needs a Favor* is a genetics mention (Mendel's laws and genes as jokes, no nature/nurture debate); *Blood of the Condor* is eugenics.
7. Keep pairs consistent (remakes, sequels, two films about the same case), e.g. *Rabid* 1977 and 2019, *My Daughter Hildegart* and *The Red Virgin*, the *Jurassic Park* sequels.

Records whose material is thin: database entries have dossiers at `data/dossiers/<id>.md`, candidates at `agents/classify_pass3/dossiers/<id>.md`; read one when the text leaves the decision open (for *Spiral*, *Tomorrowland*, *The Enemy* and *Gav-n*, read it). Candidates previously marked "insufficient sources" stay `groups: []` with doubt "insufficient sources"; the coordinator handles them.

Only flag `doubt` for calls the rulings genuinely leave open. In your report, also list every record whose groups or prominence changed from `previous` (one line each, old → new).
