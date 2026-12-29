# Feedback, facts-b08-c1

## (a) Unclear rules
- **`defends_nature` when the defenders know nature from practice, not study** (§2.1). *I Dreamed of Africa*: Kuki guards the animals against poachers, but nothing says she studied them: `no`. *Silver Wolf*: "Jesse offers not to report him ... if he leaves the wolves alone", having only read about wolves: `yes`, weakly. *Wild Grizzly*: three captive bears are neither "one captive animal" nor a population: `no`.
- **Protection by force and `nature_practice`** (§2.1). Chasing poachers and arming guards (*I Dreamed of Africa*) names no knowledge of nature applied, yet it is conservation in the settled fields. The definition says "when the knowledge applied cannot be named, it is not of the field".
- **Taming and bonding** (§2.1). "Taming, training" are out, but in *Silver Wolf* the bond is made "by knowledge of its behaviour". Coded `accept`, `nature_practice`; the race `use`, field `none`.
- **Consent of an animal in an act that is both `veterinary` and `nature_practice`** (§5.6): `not_applicable` by one rule, `no_one` or `proxy` by the other. I used `no_one`.
- **Ranchers shooting wolves "to protect cattle"** (*Silver Wolf*): pest control or an ordinary killing? Coded field `none`.
- **S1 (f), "the animal that is studied or managed"**: whether the lions, buffalo and elephant of a ranch that protects its wildlife count (*I Dreamed of Africa*). Left out.

## (b) Values missing
- No act for giving up a harmful trade that is not of a field (*Grey Owl*: "he gives up trapping"). `halt` with field `none` used.
- No `practice_kind` for guarding against poachers or for growing ornamental flowers; `conservation` and `farming_forestry` used.

## (c) Where the sheet did not decide, ranked
1. `defends_nature` without study, and with a few captive animals (three works).
2. Whether guarding, chasing and racing are `nature_practice` when little knowledge is named.
3. Killing to obtain the material of a practice (*The Gardener*: the women become fertilizer): field `none` on the killing, the women as `source` of the growing.
4. A false identity that is off every field but decides how the work is received (*Grey Owl*).
5. Turning points that are plans never carried out (*Silver Wolf*: the rifle, the zoo): not coded, as the rule says, though the release answers them.

## (d) Units too thin to code
None: no work is a series.

Validator warning left on purpose: *Wild Grizzly*, action 15, `practice_status: not_stated` with agent `not_stated`. The sheet says that an unnamed person is a human agent; the warning treats the act as having none.

## (e) Minutes per work
Approximate, from clock times taken at some of the validator runs (23:27 to 23:34; the works overlapped); reading the sheets is in the first.
- tt0128239 Grey Owl: 2
- tt0140067 The Gardener: 1
- tt0158221 Silver Wolf: 1
- tt0167203 I Dreamed of Africa: 1.5
- tt0191653 Wild Grizzly: 1.5
