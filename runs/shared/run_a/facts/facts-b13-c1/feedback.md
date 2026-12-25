# Feedback, facts-b13-c1

Work: tt7948998, God Friended Me.

## (a) Rules that were unclear

- **End of an arc told only outside the episodes with a dossier.** The prompt says that only the episodes with a dossier are coded; S9 asks for the action that ends the story of a central participant. The series dossier gives Ali's end ("The tumour is removed, but a clot endangers her life; Miles goes to the church and asks for help, and she recovers"). Not coded; Ali's `story_end` is `[]`.
- **Unnamed performers who are not shown (S6).** "The IVF clinic and its staff: neither named nor shown in the dialogue". The couple, then Julia alone, are the agents. For the egg freezing, "the doctors" are spoken of, so they are a group and co-agents.
- **Implanting an embryo made earlier.** "She had the last one implanted without telling Sam". Coded as a second `create`, with the child as product, although the embryo exists since action 1.
- **Postponing a treatment.** "Ali tells the family that she will see a fertility specialist and delay the treatment." The sheet covers declining a treatment and a refusal later reversed, not a delay. Only `defies: warning` on the egg freezing records it.
- **`expression` on an ordinary IVF `create`.** The act has no trait, so `not_applicable` was kept; the validator warns (actions 1 and 2).
- **`regime` with one value per field** when two storylines on that field differ (Julia's secret implantation, Ali's ordinary egg freezing).

## (b) Values the lists did not have

- `defies`: a signed agreement between the parties ("They had signed a clause by which any remaining embryos would be destroyed if they divorced"). `ban` was used.
- `act`: no line in the key for preserving one's own eggs. `care` was used.

No `proposals` entry was written: the closest values serve.

## (c) Most important places where the sheet did not decide, ranked

1. Whether the end of Ali's cancer story, outside the dossiered episodes, is coded.
2. The act for the implantation of an existing embryo, and its agents when the clinic is not shown.
3. The act for egg freezing.
4. How a postponed treatment is recorded.
5. One `regime` for two unlike storylines on the same field.

## (d) Units too thin to code

None.

## (e) Minutes per work

- tt7948998: about 4 minutes by the clock, from the first reading of the episode dossiers to the final validation.
