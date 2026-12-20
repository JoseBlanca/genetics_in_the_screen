# Practitioners: kinds of main characters

Made by `uv run code/practitioner_groups.py` on 2026-12-20 from the settled practitioner codings
(`runs/codification/practitioners_trial2/settled/`, sheet draft 5) and `works.csv` and
`participants.csv` in `results/codings/` (run `runs/archive/codification_trial100`,
rules version `trial100: sheet B with decisions 22-32 applied by revision`, without the genetic-test rule
of 2026-12-18).

**Who.** Of the 180 scientists and clinicians of the pilot (tags-only works left out), 71 are a
protagonist or antagonist in a storyline where they are a scientist or clinician; the 52 of them with
at least three of the four grouping traits shown are grouped. They come from 40 works.

The 19 left out are mostly protagonists, who are described less: 13 of the 32 protagonists, 6 of the
39 antagonists. So the size of a group is not how common that kind is.

**How.** The curator decided (2026-12-20; `docs/rulings.md`, "Analysis of the pilot", 11) who is
grouped, the four traits the groups are formed from (fixation, overreach, warmth and works_with), and
that endings, role, attitude, organisation and method only describe the groups afterwards. The distance
between two people is the mean difference over the traits shown for both, the tree joins the closest
first, and the groups are tested by drawing the works again; the curator agreed to these. The choices
below are the analysis's own:

- average linkage. With complete linkage the two warm groups join; the cold one stays;
- three groups: more only split off one or two of the 52;
- many distances are tied, so the tree depends on the order of the people, and the grouping kept is the
  commonest of 1000 random orders (84% of them give it);
- two people with no trait shown for both are halfway apart (none among the 52, 4 pairs of the 61);
- a person's traits come from all the storylines where they are a scientist or clinician, the minor
  ones included. With the main storylines alone only Chandra Suresh (*Heroes*) moves, from haunted to caring.

Seed 20261222.

- `members.csv`: the 71 main characters, with their group or `not_grouped`. Each trait is the share of the person's storylines showing
  it that have the marked value (obsessive, overreaching, cold, alone): 1 or 0 unless they vary.
- `group_traits.csv`: each group's traits, roles and endings; one vote per person, shared among the
  storylines where they are a scientist or clinician.
- `stability.csv` (the groups numbered from the largest: 1 ruthless, 2 caring, 3 haunted in the
  three-group rows of the 52): the same grouping into 2 to 5 groups, for the 52 and for two wider sets: the 61
  main characters with two traits shown, and the 68 that add the supporting characters with three.
  `stability`: how well the group comes back when the works are drawn again (1000 draws, mean Jaccard
  similarity; by the usual reading, 0.75 or more is stable, and 0.6 to 0.75 a pattern whose members
  are uncertain). `order_share`: the share of the random orders that give exactly that grouping.
  `kept_median`, `kept_low`, `kept_high`: how many of the 52 stay in the matching group, over the orders
  (the 5%, 50% and 95% points).
- `chance.csv`: the same stability when each trait is dealt again at random among the people it is shown
  for (200 shuffles), and the share of the shuffles at least as stable as the real group.
- `tree.svg`: the tree, with the traits of each person.

The three kinds, named by the curator (2026-12-20):

| Kind | People | What tells it apart |
|---|---|---|
| ruthless | 33 in 30 works | cold; nearly always obsessive and overreaching too |
| caring | 11 in 8 works | warm, works in a team |
| haunted | 8 in 7 works | warm, works alone; mostly obsessive and overreaching |

How to read them:

- **The groups are provisional.** The haunted group is under 0.75, and shuffled traits reach the stability of the
  three groups in 6%, 10% and 20% of the shuffles (ruthless, caring, haunted). What is solid is the link between
  obsessive, overreaching and cold, not a sharp border between kinds.
- The groups almost follow warmth and works_with alone: cold; warm and in a team; warm and alone.
- Leo Weiß (*Potato Salad*) is a borderline case among the ruthless: his warmth is not shown and he is measured.
- The caring group has 11 people in 8 works, 4 of them from *Stargate Atlantis*, so its endings lean on that series.
- Four two-way traits allow few kinds; types such as the eccentric cannot appear.
- The traits are read before any turn in the story (sheet, P4).
- Trait values come from coders who are all versions of one family of models; no person has checked
  them.
- The coders knew how the stories end, so a link between a kind and an ending may be partly theirs.
