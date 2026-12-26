# Feedback, facts-b17-c1

## (a) Rules that were unclear

- **Drug trial that is also an experiment on the mind** (tt4218998, "to separate and isolate their emotions and so find the warning signs of violence"). Sheet §2.1 says psychology is "never also `medical_research`", but the settled fields give both and the act is one. I coded one `use` with both fields; the validator warns on actions 4, 5 and 10, and I left the warnings.
- **Refused research funding** (tt5370828, "the institute will not finance it"). §5.2 describes a refused funding only as a `care`. I coded a `discover`, `stopped`, by the professor who refuses.
- **A doctor's book** (tt5370828, the manual withheld, cut and published). §5.4 says an act that "tells or hides the field's practice" is of the field; whether printing or banning a manual counts is not said. I coded `medical`, technique `none`.
- **A parentage kept secret in a work with no genetic field** (tt5370828, "baptised as Michalina's twins"). §2.1 gives it "the settled field its thread is on", but here it is on no thread. Left out.
- **A mutant experimented on because he is a mutant** (tt4935110, "tie Gu down and experiment without anaesthetic"). `by_heredity: yes` makes the act genetic, although no genetic method is used. I followed this, with technique `none`.
- **Undoing a mutation by unnamed means** (tt4935110, "I could've turned you back since the beginning"). Coded `medical` only.
- **A mass killing through a treatment device** (tt5481404, "overdosing every carrier"). Coded `damage`, `medical`, by analogy with murder by false prescription.
- **A poisoning by a scientist to make others find a remedy** (tt3949936). Coded `medical_research`, following the enrichment's table; the act alone looks like an ordinary crime.
- **An accidental change of the genome in a trial** (tt4935110, "only Mr. Park Gu developed a mutation"). The `modify` needs a purpose and a success, but the change was nobody's aim. I wrote `know`, `failed`.

## (b) Values needed and not in the lists

None proposed. Two places were tight:
- `relation` has no remoter descent (tt3949936: Kadri is Veenre's great-granddaughter); not coded.
- No act for a sample lost by accident (tt5481404: "the stolen drug is lost underground"); coded `halt`, agent `none`.

## (c) Where the sheet did not decide, most important first

1. Whether plans that drive the plot but are never carried out should stay out (tt5481404: Ingot's plan to release a new strain, the company's main scheme, leaves no action).
2. The field of acts that harm by the means of medicine or research (tt5481404 Afterlife; tt3949936 the poisoning).
3. `medical_research` beside `psychological` in one act (tt4218998).
4. `genetic` through `by_heredity` alone (tt4935110).
5. Consent of prisoners offered a trade (tt4218998) and of someone who signs without reading (tt4935110).
6. `access` when one product is sold dear or one scarce service is sought (tt4935110, tt5370828).

## (d) Units too thin to code

No work is in units. tt4218998 is `thin`: no source tells what happens in the final incident, who is hurt or how it ends.

## (e) Minutes per work

From clock readings between validator runs; reading the sheet is not included.

| Work | Minutes | Actions |
|---|---|---|
| tt3949936 | 2 | 20 |
| tt4218998 | 1 | 11 |
| tt4935110 | 2 | 18 |
| tt5370828 | 1.5 | 15 |
| tt5481404 | 2 | 19 |
