# batch3-b07 feedback (rule 8)

No work in this batch had a curator note.

**Another World (tt1920846).** Act 1 is the making of the bioweapon virus. Making a pathogen stays genetic under the rule, so nothing changed.

**Chuck "Chuck Versus the Ex" (tt1185876).** Acts 2, 9, 10 and 11 are now ordinary medicine. They are the antiviral serum: LeFleur finds it, Chuck is injected so it can be "created from your blood", and the failed kiss and the injections follow. That is a serum from blood, which the episode never presents as genetic. Acts 2 and 11 lost their judgements and directions. Act 9 stays judged because it is in the minimum set, with direction 0. Chuck and Jill are no longer practitioners. Chuck loses his scientist record. Jill keeps hers with `not_applicable`. The intervention outcome and the portrayal both go from mixed to negative: the positive side was only the cure, and what is left is the condemned weapon (made, sold and released). Hard point: Jill injects "a modified version of the viral strain". I read that as immunising Chuck to raise antibodies, not as genetic engineering, and logged it in doubts.

**I Love Trouble (tt0110093).** Act 2 tests LDF on lab animals. The film calls LDF a "genetically engineered hormone", so it stays genetic. No change.

**Parasite Eve (tt0119860).** In act 7 the mitochondrial collective burns a man through his mitochondria. This is not medicine, so the rule does not reach it. The film presents the mitochondria as organisms with their own DNA, and the act's direction is already 0. No change. The collective's other acts (1, 2) are coded `unexplained`, which might fit act 7 better, but that is outside this rule.

**Save Sandra (tt10367074).** Act 8, the North Carolina stem-cell therapy, is now ordinary medicine: it is "a revolutionary stem cell therapy", never called genetic. That is the sheet's own example. The act lost its judgement and direction. Act 7 (the news of the therapy) and the therapy as a practice (ST) both get direction 0. The hospital team, William and Olga are no longer practitioners. The team, as clinicians, keeps its record with `not_applicable`; William and Olga lose theirs. The intervention outcome and the portrayal both go from positive to neutral. No genetic intervention is carried out: the disease is a natural inheritance, and the grandmother's insemination idea is refused.

**The Night They Took Miss Beautiful (tt0076458).** Act 1 is the weapon virus "developed in an unfriendly nation", which stays genetic as the making of a pathogen. Act 2 is the agency obtaining the weapon sample for anti-toxin research. That is not a medical treatment but the handling of a made pathogen, so it also stays genetic. No change.

**Tags:** none rested on ordinary medicine (`gene_therapy`, `human_experimentation` and `human_enhancement` were already `no` in Chuck and Save Sandra), so no tags file was written.

**Validator conflict:** `validate_coding.py` rejects the revised Chuck facts. It reports "a create is genetic: technique cannot be not_applicable" on act 2 (making the serum). The facts sheet says making a biological agent is genetic only when the story makes it genetic, so the validator does not allow for the rule yet. As instructed, I changed only `technique`. The validator also warns about traits left on acts that are no longer genetic (Chuck 9–11, Sandra 8).
