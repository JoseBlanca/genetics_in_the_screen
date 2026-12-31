# Feedback, facts-b22-c1

## (a) Rules that were unclear

- **Practice carried out by a machine** (tt15768848, actions 7 and 8: "Rachel takes her doubts, and then Alvy, to an AI therapist, Eliza"). §5.5 gives `not_applicable` to acts with no human agent, so an ordinary AI therapy loses its `practice_status`, although the story says how usual it is ("human therapists no longer exist").
- **An embryo moved from one woman to another** (tt0528602, action 3). §2.1 puts exchanged embryos under `reproductive`, but no act is named for it. I chose `care`, since nobody new begins to exist; `create` is the other reading.
- **`medical_research` without a stated wish to learn** (tt0528602, action 3: "has never been tried in a human before"). §2.1 counts developing an operation; §5.5 says that what makes research is `know`. The settled fields give `medical_research`; no source gives `know`. I coded the field without the purpose.
- **A technique resisted, ending unknown** (tt0641992, action 4: "the husband resists"). A declined act is `stopped`, but he may give in later. `unresolved` would fit the evidence better.
- **A private lawsuit** (tt0764584, action 2: "suing her for adultery"). `rule` needs a court's decision. `reject` and `damage` both fit in part.
- **A donor who accepts and then withdraws** (tt1102882, action 8). §5.2 has a refusal later reversed, not an acceptance later withdrawn. I coded one `use`, `stopped`, with the donor as agent.
- **Unnamed agent and `practice_status`** (tt0764584, action 1). The validator warns when the agent is `not_stated`; §5.5 says that an unnamed person is a human agent. I left `not_stated`.
- **`defends_nature` for a cultivated collection** (tt15768848: a botanist objects to replacing greenhouse plants with holograms). The rule excludes one captive animal and is silent on a plant collection. I wrote `yes`.

## (b) Values needed and not in the lists

- `technique_reproduction`: `embryo_transfer` (tt0528602).
- `technique_care`: `counselling` (tt0641992).

## (c) Where the sheet did not decide, most important first

1. The act and the fields of the embryo transplant (tt0528602, action 3).
2. Who is the agent of a donation planned by a couple, accepted and then withdrawn by the donor (tt1102882, action 8).
3. The centre's refusal of a home birth and the remote disconnection of the pod (tt15768848, actions 14 and 17): a declined `free` and a `damage` with no outcome.
4. `stopped` or `unresolved` for a technique resisted in a story with no known ending (tt0641992, action 4).
5. `established` or `new` for the artificial womb (tt15768848): two years of waiting list and children born, but also "the first time in history".

## (d) Units too thin to code

No work is in units. Three episodes are thin as whole works, with no ending in the sources: tt0528602, tt0641992, tt0764584 (`coding_basis: thin`).

## (e) Minutes per work

By the clock, reading included; the sheets were read during the first work.

| Work | Minutes |
|---|---|
| tt15768848 | 2 |
| tt0528602 | 1 |
| tt0641992 | 0.5 |
| tt0764584 | 0.5 |
| tt1102882 | 1 |
