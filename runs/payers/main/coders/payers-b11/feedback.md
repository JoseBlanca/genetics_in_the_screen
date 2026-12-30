# Feedback, payers-b11

One work: tt0213327 Andromeda (one treatment act, order 60, episode 3.14).

- **Tests of the disease or of the cure.** The sheet counts those harmed "to find or test" the treatment. Here a company tests bio-viruses on prisoners, one of whom is later kept alive with an experimental compound shown to him by one of its researchers. The files tell of tests of the viruses only, so I took them as the origin of the illness and coded `nobody`. The sheet could say whether victims of the research that caused the illness count when cure and weapon come from the same programme.
- **`unclear` or `nobody`.** It is not plain how strongly the files must "point to" a payer for `unclear`. I required some sign that the harm served the treatment itself.
- **`only_for_a_few`.** The theft is defended in "Robin Hood" terms, but no line says that wealth, rank or power decides who is treated. I chose `not_told`; whether a strong implication is enough for `yes` is not stated.
- **`other_end`.** The patient injects himself, and a researcher showed him how. The sheet does not say which of them is "whoever gives it". I looked at the researcher, whose motive is not told.
- **`later_harm`.** It assumes a recovery; this is a continuing treatment without one. I chose `no`.
- **Scope.** Other cures and life extensions in the series (Venetri's clones in 1.15, the mixed blood in 4.14) are not in `treatment_acts.json`, so I left them out. Including Venetri's clones could change `payer`.
