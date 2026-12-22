# Feedback, facts-b15-c1

## (a) Rules that were unclear

1. **An ordeal or substance that changes the mind, not the genome** (*Dune: Part Two*: "Jessica uses her Bene Gesserit training to transmute the poison, surviving and inheriting the memories of her female ancestors"). No act in §5.1 fits. I coded `discover`, because its genetic result is the knowledge of a parent, with the mental change as an outcome. The same for Paul's awakening.
2. **Powers bred into a hero, and everything he then does** (*Dune: Part Two*, "gaining the support of the southern Fremen by reading their thoughts"). S1 (b) says an act counts when it comes from the made nature, but Paul's whole war does. I coded it to the throne and the first attack, and left out his marriage and Chani's departure.
3. **A parasitic birth** (*Alien: Romulus*, "A seed that will amalgamate with her DNA and rapidly grow out of her"). It could be `create`, `modify` or `damage` of the host. I coded `create` by the Facehuggers, the host as `source`. Whether offspring of an engineered animal are `engineered` or `natural` is also not said (§4.1 covers only `altered`).
4. **`by_heredity` when a double is killed because it is a double** (*Infinity Pool*, "the duplicate is then executed in the original's place"). I read "status" in §5.5 as covering it: `yes`, technique `none`.
5. **Made bio-weapons nothing presents as genetic** (*Sardar 2*, Doku). §5.4 says a biological agent is genetic only when the story makes it so, but also that harming with a made pathogen stays genetic. I followed the second.
6. **`backstory`** when events come after the opening scene but are told only later (*Alien: Romulus*, the station's experiments). By the letter: `no`.
7. **`access`** when the made beings cannot refuse but the service is bought (*Infinity Pool*). I took the first key, `imposed`; `unequal` is lost.

## (b) Values needed and not in the lists

- `relation`: a genetic tie beyond parent and sibling, such as grandparent or uncle (*Dune: Part Two*, "Grandfather. You die like an animal."). Proposed.
- `origin`: `contested` has no way to name its candidates (*Infinity Pool*: is James the original or the copy?).
- `act`: staying behind or withdrawing (*Infinity Pool*, "James intentionally misses his flight"). Coded `reject`.
- `trait`: resistance of a microbe. Coded `ability`.

## (c) Where the sheet did not decide, ranked

1. How far S1 (b) follows a being with bred powers (*Dune: Part Two*, actions 13 to 18).
2. The act for the Water of Life (*Dune: Part Two*, actions 4 and 10).
3. The parasitic birth and the origin of its product (*Alien: Romulus*, action 7).
4. Made or mutated superbug: `create` and `engineered`, or `modify` and `altered` (*Sardar 2*, action 6).
5. Execution of doubles as `by_heredity` (*Infinity Pool*, actions 6 and 10).
6. `coding_basis` for a pathogen work whose dialogue never mentions genes: `complete` or `minor` (*Sardar 2*).

## (d) Units too thin to code

None: all four works are films, coded whole.

## (e) Minutes per work

By the clock, reading and coding together, rounded.

| Work | Minutes | Actions |
|---|---|---|
| tt10365998 Infinity Pool | 3 | 19 |
| tt15239678 Dune: Part Two | 2 | 18 |
| tt18412256 Alien: Romulus | 2 | 20 |
| tt28541577 Sardar 2 | 2 | 19 |

All four are over the target of 15 actions, with a doubt in each.

Evidence quotes were checked word for word against the two files of each work (`scratch/check_quotes.py`). The only ones not found are five relations, where I added in brackets to whom the tie is secret.
