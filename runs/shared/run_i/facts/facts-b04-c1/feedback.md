# Feedback, facts-b04-c1

## (a) Rules that were unclear
- **Two fields of mind and body in one act** (tt0083849). §2.1: psychology is "never also `medical` or `medical_research`". But the settled fields make both central, and each fight is a drug trial and a behaviour experiment ("notes the effect of dosage"; "control the mind of man"). I kept both fields on the two trials and on the lies about them, and one field elsewhere.
- **Practice status of non-human performers** (tt0095756). An alien's test of blood on himself, or his transfusion to the Davanna woman, takes `not_applicable` ("acts with no human agent"). The validator says so too, but §5.4 also says status is judged by the technique.
- **`practice_status` of a judge's confinement** (tt0093286, "the judge orders it and four others quarantined"). The act is genetic only through `by_heredity`, and no practice is carried out. The validator refused `not_applicable`, so I wrote `new`.
- **`modify` by a drug with a foreseeing-nothing maker** (tt0093286, "medication caused the mutations"). `expression` asks about the agent's design; there was none. Same for the children feeding the insect (tt0092677).
- **A cure nobody meant as a treatment** (tt0092677, "drinking with her friend Dede"). A `care` with field `none`, or only an outcome?
- **Henchmen** (tt0092733, Dozu; tt0083849, Boris). Dozu is left out as one who only executes, though the rape and mutilation may be his own. Boris is in as an assistant.

## (b) Values needed and missing
- `technique_care`: transfusion (tt0095756, the centre of its medical plot; proposal filed). Coded `other`.
- `purpose`: transport or smuggling, a body used as a container (tt0092733). Coded `acquire`, `evade`.

## (c) Where the sheet did not decide, ranked
1. tt0083849: field of the serum trials (above).
2. tt0093286: genetic `regime` when the change is an accident of a drug sold to the public: `normalised` or `natural_only`.
3. tt0095756: Johnson's transfusions are ordinary care to the clinic and a test to him; coded as two actions.
4. tt0083849 and tt0095756: an ending no source tells. I coded an action with agent `not_stated` for the stated effect only.
5. tt0083849: Hilda, whose lobotomy is a `mention` field, is hanged in the last shot; S1 and S9 leave her out.
6. tt0092677: Alice's leaving the specimen, an omission that opens the way for others' act.

## (d) Units too thin to code
None: no work is in units.

## (e) Minutes per work
Rounded, from clock readings between steps; reading of the sheets not included.
- tt0083849: 1.5
- tt0092677: 1
- tt0092733: 1
- tt0093286: 1.5
- tt0095756: 1

## Notes
- The JSON files were written with small helper scripts in `scratch/` (`build.py`, `w1.py` to `w5.py`).
- The dossier and enrichment of works 2 to 5 were opened just after the previous work was built and before its last errors were fixed. Each `central_conflict` was written before coding that work and not changed.
- Warning left on purpose: tt0093286 action 10 (the grant cancelled). The agent is unnamed but human.
