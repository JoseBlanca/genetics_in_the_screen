# Feedback, facts-b02-c1

## (a) Rules that were unclear

- **Keeping an existing embryo growing (tt12923632).** "an embryo sixteen days old has been found in an incubator": the act may be a `create` (a new being) or a `use` (an existing embryo experimented on). I coded `use` for the sixteen-day embryo, because a thirteen-day one is shown before it, and `create` for the later ones, which Elliot makes.
- **A selective reduction (tt10096842).** The enrichment lists it as reproductive; the sheet puts abortion under `medical` and does not name reduction. I coded `medical`, and `genetic` because the doctor keeps the boys "to spread his bloodline through male children".
- **Role of a fetus in a `prevent`.** The fetus exists, so `affected` fits before `prevented`; the sheet's description of `prevented` (would have existed) does not cover it, and the consent of its mother has to go under `proxy_deceived`.
- **Telling or hiding who the father is, when `genetic` is only a mention (tt1671173, tt12923632).** §2.1 gives such an act the settled field of its thread when `genetic` is left out; it does not say what to do when it is a mention. I gave both fields, with trait `kinship`.
- **`medical_research` beside `reproductive` (tt12923632).** The validator warns on 12 actions. The settled fields make both central and every embryo is both grown for a child and an experiment, so I kept both, also on the acts that tell or hide it.
- **A mistake on the wrong patient (tt1671173).** "Dr Kowalewska carries out the insemination on her": I read the accident rule as `create`, `success: failed`, outcomes `unforeseen`, although a child is conceived.
- **`practice_status` with agent `not_stated`** (tt1671173, action 2): the sheet says that an unnamed person is a human agent; the validator warns that there is no human agent. I kept `established`.

## (b) Values needed and not in the lists

- `technique_reproduction`: growing an embryo outside the body past the usual or legal limit, by means not said (proposal `extended_culture`, tt12923632).
- An act for paying for or founding a project or institution. Rebecca's money for the center is coded `accept`, a poor fit.
- An act for taking over someone's work and post (Tom, "steal her work and her lab"): coded `use` of the laboratory.

## (c) Where the sheet did not decide, ranked

1. tt12923632, action 24: Elliot cuts the babies out of Beverly. `damage`, consent `not_stated`; the dialogue may imply that Beverly agrees. Whether she dies is not stated, so her fate is `loss`.
2. tt10096842, action 6: field, technique and role of the reduction of the girl against the parents' choice.
3. tt12923632: whether the embryos are `create` or `use`, and whether they are research.
4. tt10096842, action 1: `practice_status` when an ordinary technique hides an unheard-of misuse (the sheet says to judge the technique: `established`).
5. tt1671173, action 19: the falsified DNA test, another story by the dossier, coded because it denies this conception.
6. tt12923632, no `halt` coded: the FDA search ends Tom's career, but the dossier does not say that the embryo or the laboratory was destroyed or closed; the fate of the two fetuses is not told either.

All three works are over the target of about 15 actions (25, 22 and 22).

## (d) Units too thin to code

None: no work is in units.

## (e) Minutes per work

Approximate, by the clock; the works overlapped, since the files of the next were opened while the last was being validated.

- tt12923632: 3 (with the reading of the sheets)
- tt10096842: 2
- tt1671173: 2
