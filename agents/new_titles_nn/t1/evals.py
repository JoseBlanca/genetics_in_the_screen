def u(themes, conf):
    return {"themes": themes, "confidence": conf}


NN = "nature_nurture"

EVALS = {
    "tt4702826": u([NN, "human_experimentation"], "medium"),
    "tt0048977": u([NN, "heredity"], "high"),
    "tt0088766": u([NN, "heredity"], "medium"),
    "tt0087365": u([NN], "high"),
    "tt0094739": u([NN], "medium"),
    "tt0064285": u([NN, "real_science"], "high"),
    "tt3077818": u(["heredity"], "low"),
    "tt0107478": u([NN, "dna_identification"], "medium"),
    "tt0842926": u([NN], "high"),
    "tt0116324": u([NN], "high"),
    "tt0113691": u([NN], "medium"),
    "tt0103017": u([NN, "dna_identification"], "medium"),
    "tt2326574": u([NN], "medium"),
    "tt1242460": u([NN], "medium"),
    "tt0780571": u([NN, "heredity", "dna_identification"], "medium"),
    "tt0029957": u([NN, "heredity"], "medium"),
    "tt0002241": u([NN, "heredity"], "medium"),
    "tt0061135": u([NN], "medium"),
    "tt0708779": u([NN], "high"),
    "tt0708514": u([NN, "dna_identification"], "high"),
    "tt0629670": u([NN, "dna_identification", "human_experimentation"], "low"),

    "tt3896198": {
        "practitioners": [
            {"name": "Ego", "role": "creator_and_deployer", "research_purpose": ["power"],
             "purpose_valence": "negative", "framing": "villain", "affiliation": ["independent"],
             "rationale": "Ego fathers children across the galaxy, has them collected and kills every one who fails to inherit his Celestial power, so that he can use an heir's power to turn thousands of worlds into extensions of himself. The film reveals him as a murderer of his children and of Peter's mother, and the heroes destroy him."},
            {"name": "The Sovereign (High Priestess Ayesha)", "role": "creator_and_deployer", "research_purpose": ["ideological"],
             "purpose_valence": "negative", "framing": "villain", "affiliation": ["government"],
             "rationale": "The Sovereign are a genetically engineered people bent on physical and mental perfection, and their leader Ayesha hunts the Guardians over a theft. The film plays them as vain, humourless antagonists; their engineering is background, not shown being done."},
        ],
        "intervention_outcome": {"value": "negative", "rationale": "Ego's selection of his offspring by an inherited trait has killed countless children, and Peter's inherited power, once tapped, starts the seedlings consuming worlds; it ends only with Ego's destruction and Yondu's death."},
        "overall_portrayal": {"value": "negative", "rationale": "Breeding and selection for an inherited power are the core of the villain's monstrous plan, and engineered perfection marks the vain Sovereign. The film resolves the story by rejecting biological inheritance in favour of the father who raised Peter."},
        "themes": ["heredity", NN, "hybrids_chimeras", "genetic_engineering"],
        "confidence": "medium",
        "amendments": [],
    },

    "tt1001526": {
        "practitioners": [
            {"name": "Megamind", "role": "creator_and_deployer", "research_purpose": ["personal"],
             "purpose_valence": "negative", "framing": "ambivalent", "affiliation": ["independent"],
             "rationale": "Bored after defeating Metro Man, Megamind makes a serum from Metro Man's DNA to create a new hero he can fight, a selfish aim that unleashes Tighten on the city. The film treats him as a likeable villain who repents, then uses his device to remove Tighten's DNA-derived powers and becomes the hero."},
            {"name": "Hal Stewart (Tighten)", "role": "deployer", "research_purpose": ["power"],
             "purpose_valence": "negative", "framing": "villain", "affiliation": ["independent"],
             "rationale": "Given Metro Man's powers by the injected serum, Hal uses them out of jealousy and resentment to terrorise the city and kidnap Roxanne; he is defeated, stripped of the powers and jailed."},
        ],
        "intervention_outcome": {"value": "negative", "rationale": "The DNA serum turns a resentful man into a superpowered villain who nearly kills Megamind and wrecks the city; the harm is undone only when the powers are removed."},
        "overall_portrayal": {"value": "negative", "rationale": "The protagonist's own genetic creation causes the disaster, and the lesson is that powers can be transferred but character cannot; the comic tone softens but does not reverse this."},
        "themes": ["human_enhancement", "genetic_engineering", NN],
        "confidence": "medium",
        "amendments": [],
    },

    "tt2304589": {
        "practitioners": [
            {"name": "Dr. Vogel", "role": "creator", "research_purpose": ["benevolent"],
             "purpose_valence": "positive", "framing": "neutral", "affiliation": ["unknown"],
             "rationale": "A psychiatrist specialising in behavioural science and genetics, Vogel tests Jacob and takes DNA from Andy and Billy to help the defence prepare against a 'murder gene' argument. She is shown as a professional delivering results, and she encourages Laurie to seek help."},
        ],
        "intervention_outcome": {"value": "negative", "rationale": "The test results, a negative for the 'murder gene' but a shared violence-linked variant, deepen Laurie's doubts about her son, which end in the car crash that leaves Jacob in a coma."},
        "overall_portrayal": {"value": "negative", "rationale": "Genetics appears as a source of fear and suspicion rather than answers: the tests settle nothing about Jacob's guilt and feed the doubt that destroys the family, and the series ends in tragedy."},
        "themes": ["genetic_testing", "heredity", NN],
        "confidence": "medium",
        "amendments": [],
    },

    "tt0708611": {
        "practitioners": [
            {"name": "The Founders (Dominion)", "role": "creator", "research_purpose": ["military", "power"],
             "purpose_valence": "negative", "framing": "villain", "affiliation": ["government", "military"],
             "rationale": "The Founders engineered the Jem'Hadar as a soldier species with programmed aggression, reverence for the Founders and a built-in dependence on a substance only they supply, which the crew read as a mechanism to guarantee loyalty. They appear only through their creation, but the episode presents this as cynical control."},
        ],
        "intervention_outcome": {"value": "negative", "rationale": "The engineering produces a boy who matures in days into a soldier who can only fight; Odo's attempt to teach him free will fails, he threatens Sisko with a phaser and returns to the Dominion."},
        "overall_portrayal": {"value": "negative", "rationale": "Genetic engineering is shown as a tool for building obedient killers whose programming cannot be undone by upbringing; Odo concludes that the boy could not be changed."},
        "themes": ["genetic_engineering", "human_enhancement", NN],
        "confidence": "high",
        "amendments": [],
    },

    "tt0779668": {
        "practitioners": [],
        "intervention_outcome": {"value": "not_applicable", "rationale": "Nothing genetic is done; the 'Simpson gene' is only described, first by Grampa and then by Dr. Simpson."},
        "overall_portrayal": {"value": "neutral", "rationale": "Heredity is first a comic doom and then the explanation that frees Lisa, delivered by a successful relative; the episode uses genetics as a plot device without colouring genetic science or scientists either way."},
        "themes": ["heredity"],
        "confidence": "high",
        "amendments": [],
    },

    "tt5902028": {
        "practitioners": [],
        "intervention_outcome": {"value": "not_applicable", "rationale": "The sources describe no genetic test or work; the 'rape gene' is only claimed by the offenders."},
        "overall_portrayal": {"value": "negative", "rationale": "Genetic determinism is embodied by the antagonists, rapists who use a claimed 'rape gene' to excuse their crimes; the episode presents the claim as a predator's excuse."},
        "themes": ["heredity", NN],
        "confidence": "low",
        "amendments": [],
    },

    "tt0629187": {
        "practitioners": [],
        "intervention_outcome": {"value": "not_applicable", "rationale": "The synopsis describes no genetic work, only the defence's claim that the defendant has an extra Y chromosome."},
        "overall_portrayal": {"value": "negative", "rationale": "The genetic argument is a defence lawyer's attempt to excuse a killing as a genetic defect, set against the protagonist prosecutors; the source gives no outcome, so this rests on the series' usual framing."},
        "themes": ["heredity"],
        "confidence": "low",
        "amendments": [],
    },

    "tt1376282": {
        "practitioners": [],
        "intervention_outcome": {"value": "not_applicable", "rationale": "The synopsis describes no genetic work, only the defence's argument of a genetic predisposition to violence."},
        "overall_portrayal": {"value": "negative", "rationale": "The genetic predisposition defence is called bizarre and audacious and presented as a threat to criminal responsibility, raised by the protagonists' courtroom opponent; the source gives no outcome."},
        "themes": ["heredity"],
        "confidence": "low",
        "amendments": [],
    },
}
