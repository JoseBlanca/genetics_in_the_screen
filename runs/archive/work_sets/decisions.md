# Work sets: decisions (2026-11-26)

`sets.csv` and `members.csv` are the reviewed sets, built from `proposed_*.csv` with these decisions.
They will be written to `data/work_sets.csv` and `data/work_set_members.csv` by a script with its
own validation.

## Curator
- A franchise is one continuity; a reboot starts a new set. Franchise sets link separate works, not
  episodes of one series.
- X-Men: First Class is a reboot → `ws_x_men_original` (X-Men, The Last Stand) and
  `ws_x_men_first_class` (First Class, Days of Future Past, Logan).
- Buffy and Angel are one franchise (`ws_buffyverse` kept).
- Blade Runner, Blade Runner 2049 and Soldier are independent (`ws_blade_runner` dropped).
- Jurassic Park and Jurassic World are two franchises (`ws_jurassic_park`, `ws_jurassic_world`).
- Kept as proposed: Man of Steel + Batman v Superman; the two Amazing Spider-Man films; the Planet of
  the Apes reboot films; the 28 Days/Weeks/Years films; the Avatar films; The Boys + Gen V; Dune 2021 +
  Part Two; Lilo & Stitch (the original continuity, including the Stitch! anime).
- Dune 1984 is a different continuity (alone); the two Twelve Monkeys are different (no franchise set).

## Claude (delegated by the curator)
- Frank Herbert's Dune (2000 miniseries): its own continuity, alone. `ws_src_dune` keeps all four
  adaptations of the novel.
- Twelve Monkeys: the source set is kept, because the 2015 series is an adaptation of the 1995 film
  (curator to confirm).
- Lilo & Stitch 2025: a remake, only in the source set.
- MCU: Agents of S.H.I.E.L.D., Inhumans and The Fantastic Four: First Steps kept (officially MCU).
- Resident Evil CG: Infinite Darkness kept; the Netflix series alone.
- Species: The Awakening left out (standalone, no story link).
- Deep Blue Sea: 2 and 3 kept together; the 1999 film alone (2 is a stand-alone sequel).
- Kept as proposed: Dragon Ball (same characters), Universal Soldier (Day of Reckoning continues the
  1992 film through Regeneration), the Pokémon anime films, the loose Frankenstein versions (all
  adapt the novel), the Mewtwo remake, Watchers (source only).
- `ws_src_hot_zone` dropped: Outbreak was only loosely inspired by the book.

Result: 48 franchise, 21 source and 22 series sets; 371 memberships of 286 works.
