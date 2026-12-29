# Feedback, judgements-b12-c1

## (a) The sheet

- **Which fields drive the story** (intro, §9, §10). The facts give `relevance` `central`, `relevant` or `mention`; the sheet says "drives" and "background" without tying them to those values. I took `mention` as background (tt0901504, tt10804102, tt1156173). The checker accepts it.
- **"Main act of each field"** (§6). Not defined when the act the story is about is planned and so not coded (tt11405300, the boy's operation), or when several acts compete (tt10804102: the refused school, the journal, the diagnoses).
- **A relative who declines care for a child** (§9 D2b against appendix C2). A patient's refusal is `0` unless the work faults the treatment; a relative who keeps care from a patient is `-1`. A mother who refuses for her son fits both (tt10804102, action 6). I used `-1`.
- **A state or a court that confines through the field's people** (§9). "Those who run, fund or command it" against "nor a politician, a lawyer or a captor". I took the Fascist state and the courts as no practitioners (tt1156173 FS and CO; tt11405300 CT).
- **Asylum staff who help a patient escape** (§9). The nun of tt1156173 is a practitioner by her work and resists the practice by her act. I gave `-1`.
- **A cited abstract** (§4). `KB` in tt1140918 is cited on the endorsed pole because it is what is handed over, not what the pole stands for. Carrying `endorsed` to a company's research misleads; I overrode it. The §5 case covers only elements a pole "opposes, forbids or hides".
- **Carried relations and groups** (§4). `DD member_of FM` `contested` (tt11405300) says nothing about the work's view; the rule produces it.
- **A criminal clinician** (§9 D4, appendix C2). The acts of Jenkins get `-1`, so condemning them counts for medicine, while `intervention_outcome` counts their harm against it. Hence outcome `mixed` and portrayal `positive` (tt1140918).
- **Two records** (§10). Asked only for `medical` with `medical_research`. De La Casa does `psychiatric` and `medical`, and the work sees him differently in each; one record cannot show it.
- **The participant's judgement when `narrative_role` changes** (§6). Clement is supporting, then antagonist; I put him in the minimum set (tt0901504).

## (b) Scientist descriptions

- Three to six sentences fit David, Clement, De La Casa, Ducky, Sutherland, Cappelletti, Lui and the asylum staff.
- Too thin: the doctors who diagnosed Randall (tt10804102); the doctor who reports the tumour, the experts and Dr. Korn (tt11405300); the young nun (tt1156173); the staff of St. John's (tt0901504). Their descriptions say that the sources hold no more.
- Abby's enrichment gives her words and tests but not how the story treats her.

## (c) Facts and conflicts

- tt1140918, action 3: the self-given steroids are coded `medical_research`, the enrichment lists them as medical. The outcome and portrayal of research depend on it.
- tt1140918: the order 16 is missing in the facts (no effect).
- tt11405300, action 7: field `none`, though the surgeon does it for his patient.
- tt0901504, action 10: field `none`, though the psychiatrist says it within his sessions. Clement's death (4) is his `story_end` but comes before all he does in the film.
- tt1156173, actions 13-16 name no agent, so nobody carries the recapture, the son's commitment or the deaths.
- tt10804102: the settled entries carry nothing (`no_ending`, AC, NV), so every value is judged from the facts.

## (d) Minutes

The five works were read and written together, not one after another, so there is no measured time for each. The whole took about 5 minutes by the clock (from 13:49, after the sheet was read): about 1 minute per work.

The files are written by `scratch/build.py`. `scratch/fix_and_verify.py` applies wording corrections and checks quotations and references. It flags two quotations in tt1140918 ("more fi than sci") only because of the escaped inner quotation marks.
