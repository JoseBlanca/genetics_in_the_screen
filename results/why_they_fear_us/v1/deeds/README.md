# Heroes or villains, by what the scientists do to a being

Written by `code/analysis/scientist_deeds.py`; do not edit. Inputs: `works.csv`, `practitioners.csv`,
`scientists.csv`, `participants.csv`, `actions.csv` and `patients.csv` in `../inputs/codings/`, `../inputs/act_parts.csv` and `../inputs/genetic_care.csv`; their runs and rules
versions are in `../README.md`.

- A case is one scientist or clinician in one storyline: 716 cases, 639 people.
  51 cases are not judged in the coding (often minor characters): counted, not in the shares.
- How they are shown is the story's verdict at the start; a later change of verdict is not in the shares.
- The works at each step:
  - 584: coded;
  - 540: with a practitioner;
  - 500: with a scientist or clinician among them;
  - 432: with a single person among these;
  - 360: with a case;
  - 348: with a case judged in the coding;
- Of the 2373 rows of the practitioners table, left out by the first reason that applies:
  - 959: neither a scientist nor a clinician;
  - 413: a group, a population or an organisation;
  - 117: no genetic act of making, altering, using, treating or observing of their own;
  - 11: genetic acts all prevented, abandoned or declined;
  - 133: genetic acts that observe, treat, use, alter or make no being (only germs, plants, things, ideas), or take goods from somebody;
  - 22: themselves the only being;
  - 2: makes beings only by ordinary IVF, not genetic by the facts sheet;
- Acts that never happened (prevented, abandoned or declined) do not count (the curator, 2026-12-25); acts
  carried out that failed do. Ordering an act is not doing it.
- Beings are people, animals, aliens and supernatural creatures, and those whose kind is not stated; not germs,
  plants, machines or things. Someone only told something is not a being the act is done to.
- What they do is the strongest of their genetic acts on a being other than themselves: create, then alter, use,
  treat, observe. Each may also do what comes later in this order. Making a germ or a serum from someone's cells creates no being.
  The strongest act of 96 cases is `use`: they are in the tables, not in the panel.
- To alter is to change the genes, also to switch them on or off, or to undo such a change. A care that does something else is to treat: another biological treatment (cells, blood, a
  vaccine, a hormone), ordinary medicine done for what genetics tells (a stomach removed for an inherited risk), or one
  whose doing the sources do not show; one that only tests is to observe (the curator, 2026-12-28; `../inputs/genetic_care.csv`,
  read twice by the sheet `runs/care/sheet.md`, with the reasons and which readings differed). The strongest act of 27 cases is `treat`: in the tables, not in the
  panel; `cares` in `deed_cases.csv` says which. Hiding or rescuing a being is no such act.
- To modify alters whom it changes or was meant to change (an attempt that failed counts), not who is only reached by the
  change of another, as a mother by that of her child. Who loses or gains by it untouched, as a rival robbed of his
  work or a firm, is no being the act is done to, and harm to them is no cost (the curator, 2026-12-28; `../inputs/act_parts.csv`,
  from the coding and, where it does not show it, from `../inputs/changed_beings.csv`, with the reasons).
- Nor is somebody who only loses or gains money or goods by the making or use of something else, as a robbed firm (the curator,
  2026-12-28). Their loss is kept in `third_party_loss` of `deed_cases.csv` (13 cases here) and, for those who are no case
  for that reason, in the codings. Someone whose own blood or cells are taken is a being the act is done to, whatever they lose.
- What it costs is the worst harm to any being they act on, in the person's own acts, genetic or not. Injury or
  death: harm to life, body, genome or reproduction. Distress or captivity: any other harm (mind, liberty, bonds,
  standing, wealth), or being confined. What others do to the being, and harm to anyone else, does not count.
  In 59 cases with a cost it falls on another being than the one of the strongest act (the donor, not the clone).
- The pain of being told something is not a cost (the curator, 2026-12-25): 20 cases that cost nothing have it.
- What it is for, from the purposes of those genetic acts, the first group that applies:
  `tool`: control, food, labour, material, spare_parts, spectacle, weapon;
  `heal_or_protect`: heal, protect, relieve;
  `child_or_copy`: bond, replicate, reproduce;
  `other`: the rest, with 13 cases that state no purpose.
- Shares: one vote per work in each bar, shared among its cases there. Not weighted by the draws. A work can be in
  several bars, so the works of the bars add up to more than the works.
- Bars of fewer than 5 works are not drawn, and those of fewer than 15 are pale (guessed, not measured).
- The curator asked for the three questions (2026-12-25) and chose this panel from a draft. The groups of acts,
  costs and aims are the session's.

How to read it:

- The aims were grouped after reading some of these cases: they need testing on new works.
- The sheets never count being brought into existence as a harm, so a creation that costs nothing can still wrong
  the being (clones made as spare bodies).
- The sheets tell coders not to endorse a scientist whose genetic work brings disaster, so part of the link between
  harm and villains is in the rules.
- `deed_shares.csv`: one row per bar (`n_people`, `n_works` and the shares are of the cases judged).
  `deed_cases.csv`: the cases, sorted by work, unit and participant.
