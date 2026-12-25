"""The nets of the corpus scan. A line that matches a net is kept with the lines around it.

MEDICINE is a set of term classes. A class is a kind of thing said, not a synonym list: the score
counts how many different classes a title uses, which common words alone cannot raise.
"""

import re


def _compile(patterns: dict[str, str]) -> dict[str, re.Pattern[str]]:
    return {name: re.compile(rf"\b(?:{pattern})\b", re.I) for name, pattern in patterns.items()}


# Words said in most dramas, medical or not: kept, but worth little in the score.
MEDICINE_COMMON = _compile({
    "doctor": r"doctors?|dr|doc|docs|physicians?",
    "hospital": r"hospitals?|clinics?|infirmary|sick ?bay|med ?bay|ambulances?|emergency room",
    "nurse": r"nurses?|nursing|paramedics?|medics?|orderly|orderlies",
    "illness": r"sick|ill|illness\w*|diseases?|infect\w*|fever\w*|cancer|heart attacks?|coma|pneumonia|"
               r"pregnan\w*|in labou?r|give birth|gave birth|giving birth|bleeding|wounds?|wounded|injur\w*",
    "remedy": r"medicines?|pills?|drugs?|medication\w*|cure[sd]?|curing|treatments?|treated|prescri\w*|"
              r"injections?|vaccin\w*|antidotes?|antibiotics?|morphine|painkillers?|aspirin|penicillin",
    "medical": r"medical\w*|patients?|health|heal|heals|healed|healing|healers?",
    "operation": r"operations?|operated?|operating|remed(?:y|ies)|witch doctors?|herbs|bandag\w*|sanator\w*|sanit[ao]ri\w*",
    "mind": r"psychiatr\w*|shrink|insane|insanity|asylum|mental hospital|mental institution|"
            r"mental\w* ill\w*|nervous breakdown|therapists?|therapy|madhouse|loony bin|nuthouse|straight ?jacket",
})
# Words of medical work itself.
MEDICINE_CLINICAL = _compile({
    "surgery": r"surger\w*|surgeons?|surgical\w*|operating (?:room|table|theatre|theater)|scalpels?|forceps|"
               r"sutur\w*|retractor|incision|amputat\w*|scrub in|scrubbing in|anesthe\w*|anaesthe\w*|"
               r"need to operate|have to operate|must operate|operate (?:on|immediately|now|right away)|"
               r"(?:the|an|this|your|his|her|my) operation (?:was|is|went|will|a success)|post-?op|pre-?op|"
               r"appendectomy|appendicitis|\w+ectomy|bypass|c-section|cesarean|caesarean",
    "emergency": r"cardiac arrest|arrest(?:ing)?,? (?:start|begin) cpr|cpr|defib\w*|crash cart|flatlin\w*|"
                 r"v-?fib|v-?tach|asystole|charg(?:e|ing) to \d+|epinephrine|\bepi\b|adrenaline|atropine|"
                 r"lidocaine|intubat\w*|ventilator|respirator|tourniquet|trauma (?:one|two|center|centre|bay|"
                 r"unit|team|surgeon)|gurney|stretcher|code blue|\d+ cc'?s?|\d+ milligrams?|ccs? of|"
                 r"bp(?: is|'s)?|blood pressure|pulse ox|vitals?|vital signs|pulse is|no pulse|weak pulse|"
                 r"heart rate|tachycardi\w*|losing (?:him|her) (?:doctor|again)|chest compressions?|hemorrhag\w*|"
                 r"haemorrhag\w*|internal bleeding|triage",
    "diagnosis": r"diagnos\w*|misdiagnos\w*|prognosis|symptoms?|symptomatic|biops\w*|mri|ct scan|cat scan|x-?rays?|"
                 r"ultrasound|ekg|ecg|eeg|blood tests?|blood work|blood count|white (?:blood )?cells?|"
                 r"test results|lab results|stethoscope|benign|malignant|metasta\w*|syndrome|"
                 r"terminal(?:ly)? ill\w*|inoperable|incurable|stage (?:three|four|iii|iv|3|4)|"
                 r"(?:months?|weeks?|days?) to live",
    "disease": r"tumou?rs?|leukemia|leukaemia|lymphoma|carcinoma|melanoma|aneurysm\w*|embolism|sepsis|septic|"
               r"gangrene|strokes?|seizures?|epilep\w*|diabet\w*|tubercul\w*|consumption|polio|cholera|"
               r"typhoid|typhus|smallpox|malaria|leprosy|lepers?|syphilis|diphtheria|scarlet fever|measles|"
               r"influenza|meningitis|encephalitis|hepatitis|cirrhosis|aids|hiv|ebola|alzheimer\w*|dementia|"
               r"parkinson\w*|multiple sclerosis|muscular dystrophy|cystic fibrosis|sickle cell|h[ae]mophili\w*|"
               r"anemi\w*|asthma|concussion|brain damage|hydrocephal\w*|paraly[sz]\w*|quadripleg\w*|parapleg\w*",
    "epidemic": r"epidemics?|pandemics?|plague|outbreaks?|quarantin\w*|contagio\w*|virus\w*|cdc|patient zero|"
                r"serum|immuni[sz]\w*|inoculat\w*",
    "care": r"intensive care|icu|life support|pull the plug|vegetative state|brain dead|ventilated|dialysis|"
            r"transfusions?|transplants?|organ donors?|donor (?:heart|kidney|liver)|chemo\w*|radiation "
            r"(?:treatment|therapy)|radiotherapy|catheter|bedpan|iv drip|iv line|bandages?|dressing (?:the|his|her) "
            r"wound|stitches|hospice|palliative|euthanasia|assisted suicide|mercy killing|rehab\w*|prosthe\w*|"
            r"dosage|dose|doses|overdos\w*|insulin|sedat\w*|tranquili[sz]\w*|side effects?",
    "profession": r"medical (?:school|student|students|board|license|licence|degree|center|centre|"
                  r"ethics|research|records?|history|attention|care|treatment|condition|emergency)|"
                  r"malpractice|m\.d\.|hippocratic|chief of (?:surgery|medicine|staff)|attending|"
                  r"(?:surgical|medical|chief|first-year) (?:intern|resident)s?|residency|bedside manner|"
                  r"head nurse|(?:cardio|neuro|onco|gyn[ae]*co|uro|dermato|radio|patho|an[ae]*sthesio|"
                  r"h[ae]*mato|immuno|epidemio|neo?nato|endocrino)log(?:y|ist|ists|ical)|cardiac|neurosurge\w*|"
                  r"pediatric\w*|paediatric\w*|orthop[ae]*dic\w*|obstetric\w*|ob-?gyn|midwi\w+|quack\w*|dentists?",
    "trial": r"clinical trials?|human trials?|drug trials?|test subjects?|guinea pigs?|placebo\w*|"
             r"experimental (?:drug|treatment|procedure|surgery|therapy|medicine)|side-effects?|fda|"
             r"pharmaceutical\w*|(?:new|miracle) (?:drug|cure|treatment|vaccine|serum)|find a cure|cure for|"
             r"informed consent",
    "birth": r"abortion\w*|abortionist|miscarr\w*|stillborn|breech|contractions?|dilated|placenta|umbilical|"
             r"premature baby|caesarian|prenatal|delivery room|maternity ward|water broke|epidural|"
             r"trimester|preeclampsia",
    "psychiatry": r"schizophren\w*|bipolar|electro-?shock|shock (?:treatment|therapy)|lobotom\w*|"
                  r"psychiatric (?:ward|hospital|patient|unit|evaluation|care|facility|treatment)|psychos[ie]s|"
                  r"psychotic|psychoanaly\w*|psychotherap\w*|catatoni\w*|antidepressants?|lithium|thorazine|"
                  r"straitjacket|electroconvulsive|committed to (?:a|an|the) \w+",
    # The kinds the curator has not ruled on (shared_rules.md, section 8) have classes of their own, with
    # psychiatry and birth above, so that their part in a score can be seen.
    "dead_body": r"autops\w*|coroners?|morgue|pathologists?|post-?mortem|medical examiner|cause of death|"
                 r"time of death|rigor mortis|lividity",
    "animal": r"vets?|veterinar\w*",
    "contraception": r"contracepti\w*|birth control|the pill|condoms?|morning.after pill|steriliz\w*|vasectomy|"
                     r"tubes tied",
    "anatomy": r"kidneys?|livers?|lungs?|spleen|spinal|spine|artery|arteries|arterial|aort\w*|ventric\w*|valve|"
               r"cerebral|cortex|cranial|skull fracture|fractur\w*|pancrea\w*|intestin\w*|appendix|uterus|"
               r"ovar(?:y|ies|ian)|bone marrow|abdom\w*|thorac\w*|trachea|femoral|carotid|pericardi\w*|"
               r"blood type|blood loss|clots?|swelling",
})

REPRODUCTION = _compile({
    "ivf": r"ivf|in[- ]vitro|test[- ]?tube (?:bab\w*|child\w*|kids?|births?|conception|fertili\w*)|"
           r"bab(?:y|ies) (?:in|from) (?:a )?(?:test[- ]?tubes?|bottles?|petri dish\w*|laborator\w*)",
    "insemination": r"(?:artificial\w*|intrauterine|donor) (?:in)?semin\w*|inseminat\w*|turkey baster",
    "donor": r"(?:sperm|egg|eggs|ovum|semen|oocyte|embryo) (?:donors?|donat\w*|banks?)|donor (?:sperm|eggs?|"
             r"father|dad|embryos?|semen)|donat\w* (?:\w+ ){0,2}(?:sperm|eggs|ovaries|semen)|"
             r"(?:anonymous|biological) donor",
    "surrogacy": r"surroga(?:cy|te (?:mothers?|moms?|mums?|pregnan\w*|parents?|womb\w*|birth\w*|carrier))|"
                 r"gestational carrier|(?:rent|borrow|hire|loan)\w* (?:a|her|my|your|the|out) (?:\w+ )?womb\w*|"
                 r"wombs? for (?:rent|hire)|(?:be|as|a|our|your|the|my|their) surrogates?|"
                 r"carry (?:our|your|their|my|his) (?:baby|child) for",
    "artificial_womb": r"(?:artificial|synthetic|mechanical|external|exo-?) ?(?:womb|uter|placenta)\w*|ectogen\w*|"
                       r"(?:growth|birthing|gestation|incubation|maturation) (?:chamber|tank|vat|pod)s?|"
                       r"grown in (?:a )?(?:vat|tank|lab|laborator|test[- ]?tube)\w*|uterine replicators?|"
                       r"hatcher(?:y|ies)|decanted",
    "fertility_care": r"fertility (?:clinic|treatment|doctor|drug|specialist|expert|cent|pill|shot|test|problem|"
                      r"issue|procedure|program|hormone|medic|therap)\w*|infertil\w*|"
                      r"assisted (?:reproduction|conception|fertili\w*)|reproductive (?:technolog|medicine|"
                      r"clinic|specialist|endocrin)\w*|sperm counts?|low motility|ovarian stimulation|"
                      r"artificial (?:conception|reproduction|fertili[sz]\w*|birth|procreation)|icsi",
    "embryo": r"embryo\w*|zygotes?|blastocyst\w*|fertili[sz]ed (?:eggs?|ov\w+)|fertili[sz](?:e|ing) "
              r"(?:\w+ ){0,2}(?:eggs?|ov\w+)|(?:froze|frozen|freez\w*) (?:\w+ ){0,2}(?:sperm|eggs|embryo\w*|semen)|"
              r"harvest\w* (?:\w+ ){0,2}(?:eggs|ov\w+|embryo\w*)|(?:sperm|semen) samples?|implant\w* "
              r"(?:\w+ ){0,3}(?:eggs?|embryo\w*|uterus|womb)",
    # Weak alone: needs reading beside another line.
    "weak": r"test[- ]?tubes?|surrogates?|designer bab\w*|petri dish\w*|insemin\w*|fertility",
})

DNA_ID = _compile({
    "dna": r"dna",
    "paternity": r"paternity|maternity tests?",
    "genetic_id": r"genetic(?:ally)? (?:fingerprint\w*|match\w*|profil\w*|tests?|testing|identif\w*|markers?)|codis|"
                  r"are (?:not )?the (?:biological )?father|biological father",
})

# Added on the curator's rulings of 2026-12-24 (shared_rules.md, draft 2): the mind and the vets are groups of
# their own. The medicine net keeps its own words on both, for scoring titles that mix them.
MIND = _compile({
    "psychiatrist": r"psychiatr\w*|alienists?",
    "psychologist": r"psycholog\w*",
    "therapist": r"therapists?|counsell?ors?|counsell?ing|psychotherap\w*|shrinks?|head ?shrinkers?",
    "analysis": r"psychoanaly\w*|(?:my|your|his|her|an|the) analyst|freud\w*|jungian|rorschach|ink ?blots?|"
                r"free associat\w*|hypno\w*|oedip\w*|transference|subconscious\w*|repress(?:ed|ing|ion)",
    "session": r"therapy|(?:our|your|my|last|next|first|this|these|group|his|her) sessions?|support group|"
               r"how (?:does|did) (?:that|it|this) make you feel|doctor-patient (?:confidential\w*|privilege)",
    "institution": r"asylums?|(?:mental|psychiatric|psych) (?:hospital|ward|institution|patient|home|unit|facility|"
                   r"evaluation|eval|hold)s?|madhouse|loony bin|nut ?house|funny farm|sanator\w*|sanit[ao]ri\w*|"
                   r"padded (?:cell|room)|strai(?:gh)?t ?jackets?|institutionali[sz]ed|sectioned|"
                   r"(?:have|had|get|got|be|been|getting) (?:\w+ )?committed|commit (?:him|her|me|you) (?:to|against)",
    "mind_treatment": r"electro-?shock|electroconvulsive|shock (?:treatment|therapy)|lobotom\w*|leucotom\w*|"
                      r"anti-?depressants?|anti-?psychotics?|lithium|thorazine|haldol|prozac|xanax|valium|zoloft|"
                      r"sedat\w*|tranquili[sz]\w*|(?:my|your|his|her|off|the) med(?:s|ication)",
    "disorder": r"schizo\w*|bipolar|psychos[ie]s|psychotic|delusion\w*|hallucinat\w*|paranoi\w*|amnesi\w*|"
                r"(?:personality|anxiety|stress|eating|mental|mood) disorders?|(?:split|multiple) personalit\w*|"
                r"dissociat\w*|catatoni\w*|phobias?|\w+phobi[ac]|ptsd|post-?traumatic|neuros[ie]s|neurotic|"
                r"obsessive.compulsive|ocd|manic|psychopath\w*|sociopath\w*|autis\w*|anorexi\w*|bulimi\w*|"
                r"nervous breakdown|suicidal|mental\w*|insane|insanity|depress(?:ed|ion)|traumati[sz]ed|"
                r"childhood trauma",
    "mind_experiment": r"behaviou?ral|conditioning|brain ?wash\w*|mind control|test subjects?|sensory deprivation|"
                       r"personality tests?|(?:human|social|psych\w*) experiments?|(?:the|this|an) experiment",
    "profiler": r"profilers?|criminal psycholog\w*|criminolog\w*|behaviou?ral (?:analysis|science)s?|bau|"
                r"(?:psychological|criminal|killer's|offender) profil\w*",
})
ANIMALS = _compile({
    # Tightened after the scan (blind reading of the pilot): war veterans and "put it down" are not vets' work.
    "vet": r"(?<!vietnam )(?<!war )(?<!army )(?<!navy )(?<!marine )(?<!korean )(?<!iraq )(?<!combat )(?<!gulf )"
           r"(?<!nam )(?<!wounded )(?<!homeless )(?<!disabled )vets?(?! (?:hall|day|affairs|center))|veterinar\w*|(?:animal|horse|dog|cattle|cow|pet) (?:hospital|clinic|doctor|medicine|surgeon)s?",
    "animal_care": r"put(?:ting)? (?:him|it|them) to sleep|put(?:ting)? (?:the|my|your|that|this|his|her|our|a) (?:\w+ )?"
                   r"(?:dog|horse|cat|cow|mare|foal|puppy|animal|pony|bull|elephant)s? (?:down|to sleep)|euthani[sz]\w*|neuter\w*|spay\w*|foal\w*|calving|distemper|rabies|rabid|colic|heartworms?|"
                   r"foot.and.mouth|hoof.and.mouth|kennel cough|mastitis|(?:wildlife|animal|marine) "
                   r"(?:rescue|rehab\w*|sanctuary|shelter|hospital|control)|zoo ?keepers?|"
                   r"(?:dog|horse|cat|cow|mare|calf|foal|puppy|elephant|whale|dolphin|bird|lion|tiger|bear|sheep|animal)"
                   r"(?:'s| is| was) (?:very |really |still )?(?:sick|ill|dying|hurt|injured|limping|lame|bleeding)",
    "animal_experiment": r"lab(?:oratory)? (?:rats?|mice|mouse|animals?|monkeys?|chimps?|rabbits?)|"
                         r"animal (?:test\w*|experiment\w*|research|trials?|subjects?|liberation|rights)|guinea pigs?|"
                         r"vivisect\w*|(?:test\w*|experiment\w*) (?:it |this |them )?(?:on|with) (?:the )?(?:animals?|rats?|"
                         r"mice|monkeys?|dogs?|chimp\w*|rabbits?|cats?|apes?|pigs?)|chimps?|chimpanzees?|primates?",
})

NETS = {
    "medicine": MEDICINE_COMMON | MEDICINE_CLINICAL,
    "reproduction": REPRODUCTION,
    "dna": DNA_ID,
    "mind": MIND,
    "animals": ANIMALS,
}
# One pattern per net for the scan: a line that matches none is dropped at once.
ANY = {net: re.compile("|".join(p.pattern for p in classes.values()), re.I) for net, classes in NETS.items()}


def find_classes(net: str, text: str) -> dict[str, tuple[str, ...]]:
    """The terms of each class of a net found in one line, in lower case."""
    found = {}
    for name, pattern in NETS[net].items():
        terms = tuple(m.group(0).lower() for m in pattern.finditer(text))
        if terms:
            found[name] = terms
    return found
