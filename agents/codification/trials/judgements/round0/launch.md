# Judgements loop, round 0: launch log

2026-12-15. The conflicts loop stopped after round 2 (targets met; curator accepted α about 0.8).
Works: `../works.json`. The 4 anchors (Okja, Code of a Killer, Never Let Me Go, Annihilation), the
9 works of conflicts round 1, and the 8 of conflicts round 2. Judgements round 1 is planned on the
anchors plus the round 1 works, and round 2 on the anchors plus the round 2 works.

Adjudicated conflicts are written in one neutral format, `../conflicts_input_format.md` (a copy of
sheet A's conflicts format, with `not_stated` added), so that both judgement sheets read the same
input. The adjudicators work from the design documents and apply the current rules, including the
made-beings ruling of round 2.

| Agent | Task | Writes to | Status |
|---|---|---|---|
| adjudicator_1 | settle the conflicts of the 9 round 1 works | `adjudicator_1/` | launched |
| adjudicator_2 | settle the conflicts of the 4 anchors and the 8 round 2 works | `adjudicator_2/` | launched |
| writer_A | judgements sheet A, its appendices and format | `sheets/A/judgements*` | launched |
| writer_B | judgements sheet B, its appendices and format | `sheets/B/judgements*` | launched |

Next: check both sheets against `3_judgements.md`; write the derivation script (from the formats'
derivation tables) and the judgements comparison script; then judgements round 1.
