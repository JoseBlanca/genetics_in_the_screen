# Feedback, facts-b01-c1

## (a) Rules that were unclear
- **tt0099700, asexual multiplication and metamorphosis by magical rules** ("water ... spills onto his head, causing him to spawn four new mogwai"; "eat after midnight ... transforming into gremlins"). A1 makes the spawning a `create`, which §5.4 always counts as genetic, though the story does not frame it as genetics. The metamorphosis would be a `modify` by A2 and would make every gremlin `altered`; I left it out as the creatures' natural life cycle. The sheet has no rule for either. The validator warns that the `create` of action 7 has no `expression`; I left it, since the act has no designed trait.
- **tt0101591, a product that kills itself by a built-in flaw** ("the creatures tend to go into spontaneous meltdown"). §5.7 puts it on the `create`; S9 wants an action for the ending. I coded both: the flaw as an outcome of the create, the deaths as a `damage` with agent `none`. The validator warns about the valence `harm`, which I kept because the condition is shown suffered.
- **tt0101591, a remedy for a genetically made being** ("culled from the sapherical remains"). I followed "unclear remedy, else a drug", but the remedy is made from an engineered body.
- **tt0101591, a scientist who resigns** ("refuses to have her killed ... and resigns"). A7 says "renounced", but not whether one person's resignation halts a project that may go on.
- **tt0819018, `expression` on a `transmit` whose parents predicted nothing.** The rule speaks of what the agent designed or predicted; the worked example writes `as_predicted`. I followed the example. tt0196764 action 3 (`partly`) has the same problem.
- **tt0819018, forgoing children before the disease is known to be hereditary** ("they had decided never to have children"). I coded `prevent`, `by_heredity: yes`, `failed`.
- **tt0224759, a closing declaration** ("kill all humans!"). It is a plan never carried out, but also the ending of the central participant's story. I coded a `reject`.
- **tt0224759, `origin` of beings bred to a plan** (human and ASH offspring). `selected` is the nearest value, but nobody selects among variants.

## (b) Values needed and not in the lists
- `relation`: an ancestor further back than a parent (tt0819018: grandfather and grandson; hidden Jewish ancestors and the families). Proposed as `genetic_ancestor_of`.
- `origin`: a being bred on purpose from chosen parents, without selection (tt0224759). Not proposed; `selected` was used.

## (c) Where the sheet did not decide, most important first
1. Whether a ruler's defeat or a chief scientist's death, flight or resignation is a `halt` when nothing says that the project stops (tt0196764, tt0099700: not coded; tt0101591: coded on the resignation).
2. Built-in fatal flaws: outcome of the `create`, separate action, or both (tt0101591).
3. Reproduction and metamorphosis of invented creatures (tt0099700).
4. A declared future killing that ends the film (tt0224759).
5. `regime` for a ruling power's own programme when its secrecy is not stated (tt0196764) or is only partial (tt0101591): `exceptional` or `clandestine`.
6. Several beings changed at once by different serums: one action with several traits, or one each (tt0099700).

## (d) Units too thin to code
None: no work in this batch is coded in units. tt0224759 has thin sources (mostly unlabelled subtitles), but a resolution and 11 codable actions, so it is `complete`.

## (e) Minutes per work
By the clock between validator runs, reading included; works 4 and 5 were built and validated together, so their split is approximate.

| Work | Minutes |
|---|---|
| tt0099700 | 3 |
| tt0101591 | 1 |
| tt0224759 | 1 |
| tt0819018 | 1 |
| tt0196764 | 1 |
