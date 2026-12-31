# Feedback, facts-d03-c2

## (a) Rules that were unclear

- **Origin of beings altered in coded backstory** (§4.1 `origin` against G6). *Doghouse*: "They find all the town's women transformed". The infection is before the first scene but is a coded action; "first appearance in the story world" could mean before it. Coded `altered` from the start.
- **What `trait` means for a made germ** (§5.4). *Doghouse*, *Virus X*: is it the germ's own feature (lethality, speed: `ability`) or its effect on the hosts (`behaviour`, `disease`)? Coded the hosts' behaviour in *Doghouse* and the germ's `ability` in *Virus X*.
- **`expression` on a `create` that is not genetic** (§5.5). *Virus X*, the antidote: the sheet asks for a value on every `create`, but there is no trait to express. Left `not_applicable`; the validator warns.
- **`by_heredity` for acts against the infected** (§5.5). *War for the Planet of the Apes*: "he ordered his own troops to kill any carriers". The virus has changed them, but they are killed as contagious. Coded `no`.
- **Mercy instead of killing** (§5.2). *War*: "Caesar refuses to kill the Colonel". It is not a declined help, nor a plan prevented by others, yet it settles the central conflict. Not coded on its own.
- **Beings made from henchmen** (A1 against A2). *Farce Wars*: "a clown is born", but by splicing DNA into existing men. Coded `modify`.
- **Exclusion by a company that acts as a state** (A6). *Space Sweepers*: "we select only the most upstanding citizens to bring to space". `reject` or `rule`? Coded `reject`.

## (b) Values needed and not in the lists

- `purpose`: to settle or make a place habitable (*Space Sweepers*, terraforming Mars). Proposed as `settle`.
- `purpose` or `act` for sparing an enemy (*War*). Not proposed: one case.

## (c) Places where the sheet did not decide, ranked

1. *War*: whether the raids and the enslavement are `by_heredity`; the Colonel's reason ("you'd eventually replace us") is stated in general, not for each act.
2. *Space Sweepers*: `complete` or `minor`; genetics is the villain's ideology, not the mechanism of the plot.
3. *Virus X*: the team's infection, an accident (dialogue) or deliberate (one review).
4. *Farce Wars*: whether the children's powers are inherited; no `transmit` coded.
5. *War*: context `regime`, when the only human intervention belongs to an earlier film.
6. *Doghouse*: `social_axis` `sex_gender` for a virus that affects only women, with no genetic reason given.

## (d) Units too thin to code

None: no series in this batch.

## (e) Minutes per work

Wall-clock times from the validator runs, rounded; reading the sheets is not included.

| Work | Minutes |
|---|---|
| tt1023500 Doghouse | 1 |
| tt1509125 Virus X | 2 |
| tt3450958 War for the Planet of the Apes | 2.5 |
| tt6172666 Avengers of Justice: Farce Wars | 1 |
| tt12838766 Space Sweepers | 1.5 |

Procedure note: in *Doghouse* a missing `stance` was added after the first validator run. A `sed` edit for it was refused by the permission settings, and the change was made with the editor instead. No `central_conflict` was changed after it was written.
