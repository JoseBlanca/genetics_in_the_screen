# Feedback, facts-b04-c1

## (a) Rules that were unclear
- **Who is the agent of an abortion a woman chooses** (§5.1 A1, §5.3). *Choices*: "She has the abortion after the required wait"; *Rain Without Thunder*: "the procedure is done". I coded the woman and the clinic as co-agents, and the woman also as an `affected` patient. The other reading is the clinic as agent and the woman as `instigator`.
- **An abortion when the embryo is already dead** (§5.1 A1, §5.8). *Rain Without Thunder*: "she had miscarried before arriving". I coded `prevent`, `achieved`, with no `prevented` patient, and the miscarriage as its own agentless `damage`.
- **Laws that ban a practice** (§5.4 `field`). "orders, declines, ends" does not name banning. *Rain Without Thunder*, the 28th Amendment and the Kidnapping Act: I coded `medical`. The same question arises for a medical board that suspends a licence (*Doctor Mack*).
- **Medical tests used as legal evidence** (§2.1 "not in any field" covers autopsies only). *Rain Without Thunder*: "Allison's blood and uterus are examined under warrant". I coded field `none`.
- **`practice_status` with an unnamed performer** (§5.5). The sheet says "an unnamed person is a human agent", but the validator warns when the agent is `not_stated` (*Choices*, actions 1 and 10). I followed the sheet and left the two warnings.
- **`technique_care` has no value for an abortion by unstated means** (*Choices*). I used `other`.
- **Experiments on the undead** (§5.5 "a living patient"). *The Dead Next Door*: "takes in captured zombies as specimens". I coded `experimental: yes`.
- **Taking a dying man out of hospital at his wish** (§5.2). *Doctor Mack*: "asks to get away from hospital; Mack takes him out". I coded `care`, `relieve`; `free` or a stopped `care` were possible.
- **Healing by a made being's power** (§2.1, §5.4). *The Return of Swamp Thing*: "Swamp Thing heals Abby with his regenerative powers". I coded field `none`.

## (b) Values needed that the lists do not have
- `purpose`: avoiding parenthood for reasons other than heredity or health (*Choices*, *Rain Without Thunder*; proposed as `avoid_parenthood`).
- `trait`: bringing the dead back to life (*The Dead Next Door*); I used `lifespan`, with `behaviour`.

## (c) Where the sheet did not decide, ranked
1. The agent and purpose of an abortion.
2. The abortion of an embryo already dead.
3. The field of laws, boards and court tests about a practice.
4. An attack whose agent is only implied: Mercer hunts Moulsson, who is then attacked and dies (*The Dead Next Door*); the switched vials for which Arcane accuses Zurrell (*The Return of Swamp Thing*). I coded the implied agent with a doubt.
5. People turned into monsters: `modify` or `create` (*The Return of Swamp Thing*: "creating an army of monsters").

## (d) Units of series too thin to code
None: the five works are films.

## (e) Minutes per work
From the clock, reading, coding and fixes included; the works overlap a little, so the figures are approximate. The three sheets are counted in the first.

| Work | Minutes |
|---|---|
| tt0090835 Choices | 2 |
| tt0094962 The Dead Next Door | 2 |
| tt0098193 The Return of Swamp Thing | 2 |
| tt0105215 Rain Without Thunder | 1 |
| tt0113672 Doctor Mack | 1 |
