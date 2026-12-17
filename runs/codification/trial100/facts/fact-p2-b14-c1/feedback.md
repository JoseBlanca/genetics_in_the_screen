# Feedback, fact-p2-b14-c1

## (a) Rules that were unclear
1. **S1 and ordinary conception as a counterpoint** (*The Very Idea*, "The story concludes when Mrs. Goodhue announces that she is pregnant"; *Picnic on the Grass*, "Étienne discovers that Nénette is pregnant with his child"). Both works set a natural pregnancy against an artificial reproductive plan; it is the point of the ending. S1 says ordinary conception makes no product, but S1 (d) and A1 make it codable as `create {natural_reproduction}`. I coded it, with agency `not_stated`; the sheet does not say whether this counterpoint belongs on the thread.
2. **§5.2 "plans never carried out"** vs a plan interrupted at the last moment (*Street Fighter*: "Bison prepares to kill the hostages by unleashing Charlie on them, but Guile emerges"). I coded the holding of Charlie as a weapon (`use`, success `stopped`); unclear whether interrupted execution counts as a plan never carried out.
3. **Agent of a contagion when the host acts deliberately** (*Rabid*: Rose feeds with intent; her victims then transform). The rule "a contagion's agent is the pathogen, not the host" forced a split into Rose `damage` + disease `modify {contagion}`. Unclear whether the deliberate host's feeding should carry the infection outcome itself.
4. **`argue` needs exactly one topic** when the course urged is not about knowledge, an idea or a practice (*Rabid*: Hart pleads with Rose to seek treatment; *Street Fighter*: Guile urges Dhalsim and Charlie to come back). I used a knowledge participant or left the plea uncoded.
5. **`expertise` for an amateur theorist** (*The Very Idea*, Alan Camp "has written a book on eugenics and is seeking to prove his theories"): scientist or lay? The curator wants this distinction; the sheet has no rule for self-made theorists.

## (b) Values needed and missing
- `defies`: no value for breaking one's own **agreement or contract** (*The Very Idea*: the paid parents keep the child they were paid to deliver). Coded `none`.
- `decided_by`: no value for **nature / passion / instinct** overriding a rational plan (*Picnic on the Grass*). I avoided it by coding the work's thesis as a `natural_order` idea, borne out.
- Act: no clean act for **refusing to hand over a child by agreement** (*The Very Idea*): coded `raise`.

## (c) Where the sheet did not decide, ranked
1. Whether a tested question can be held as two ideas when a character's eugenic claim (group) and the work's thesis (natural_order) differ (*Picnic on the Grass*).
2. Whether non-genetic "cerebral programming" on an engineered being is `care`/`damage` on the thread or part of the genetic `modify` (*Street Fighter*).
3. Whether The Escape's eugenics prologue makes its idea `built_to_test` when no plot event bears on heredity (`borne_out: not_tested`), and `thin` vs `minor` for a work whose only genetics is a framing prologue.
4. `story_end` for a villain "apparently killed" and revived post-credits (*Street Fighter*).
5. Grafts of reprogrammed own tissue that make the patient "mutate": `modify {engineering}` vs `unexplained` (*Rabid*).

## (d) Units too thin to code
None (no series in this batch).

## (e) Minutes per work
- tt0003890 The Escape: 10
- tt0020549 The Very Idea: 20
- tt0052765 Picnic on the Grass: 25
- tt0076590 Rabid: 25
- tt0111301 Street Fighter: 22
