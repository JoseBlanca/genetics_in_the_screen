"""Build evaluation.json for t10 (redo from rebuilt dossiers)."""
import json
from pathlib import Path

HERE = Path(__file__).parent

SA1 = "https://en.wikipedia.org/wiki/Stargate_Atlantis_season_1"
SA2 = "https://en.wikipedia.org/wiki/Stargate_Atlantis_season_2"
SA3 = "https://en.wikipedia.org/wiki/Stargate_Atlantis_season_3"


def P(name, role, purpose, valence, framing, aff, rat):
    return {"name": name, "role": role, "research_purpose": purpose, "purpose_valence": valence,
            "framing": framing, "affiliation": aff, "rationale": rat}


def V(value, rat):
    return {"value": value, "rationale": rat}


E = {}

E["tt0937136"] = {
    "practitioners": [
        P("Michael", "creator_and_deployer", ["power", "military"], "negative", "villain", ["independent"],
          "Michael experiments with Iratus bugs to produce monsters for an army with which he means to rule the galaxy; he is the antagonist whose lab the team must survive."),
    ],
    "intervention_outcome": V("negative", "The experiments produce countless creatures that Michael can no longer control and that attack the Atlantis team."),
    "overall_portrayal": V("negative", "Creature-making is the tool of a villain seeking galactic domination, and the creations escape his control: a cautionary monster-lab story."),
    "themes": ["hybrids_chimeras"],
    "confidence": "low",
    "sources": [SA3],
    "amendments": [],
}

E["tt8788458"] = {
    "practitioners": [
        P("The demons (farm system under the Promise)", "sponsor", ["power"], "negative", "villain", ["other"],
          "The demons set up the human breeding farms to eat intelligent children and so keep their human attributes and avoid degenerating; the demon queen Legravalima is an antagonist the heroes fight, though some demons help them (affiliation: the demon world)."),
        P("Peter Ratri", "creator_and_deployer", ["not_stated"], "not_applicable", "villain", ["other"],
          "Ratri manages the Farms where children are bred and raised as food; the heroes fight him as an antagonist (affiliation: the farm system serving the demons). The source does not state his own motive."),
        P("Isabella", "creator_and_deployer", ["not_stated"], "not_applicable", "ambivalent", ["other"],
          "As 'Mom' of Grace Field she raises the children to be as intelligent as possible for the demons; the story stages her as a loving mother who is also the farm's overseer (affiliation: Grace Field farm)."),
    ],
    "intervention_outcome": V("negative", "The breeding programme sends children to be eaten, like Conny; the children's freedom is won by fighting and dismantling the system, not by the programme."),
    "overall_portrayal": V("negative", "Human breeding and selection for intelligence are the horror at the core of the story, which ends with the children escaping and the system abolished."),
    "themes": ["eugenics"],
    "confidence": "medium",
    "sources": ["https://en.wikipedia.org/wiki/The_Promised_Neverland"],
    "amendments": [],
}

E["tt0562929"] = {
    "practitioners": [
        P("Pangol", "deployer", ["power", "military"], "negative", "villain", ["other"],
          "Pangol, himself the product of a cloning experiment, uses the Tachyon Recreation Generator to create an army of copies for a war-forged empire against the Foamasi; he is the antagonist, foiled by the Doctor and regressed to a baby (affiliation: the Argolin Hive)."),
        P("Argolin cloning experimenters", "creator", ["not_stated"], "not_applicable", "neutral", ["other"],
          "The Argolins' cloning experiment with the Generator produced only one successful child, Pangol; the source says nothing of who ran it or why (affiliation: the Argolin Hive)."),
    ],
    "intervention_outcome": V("negative", "The one successful clone becomes a hate-driven warmonger, and his attempt to mass-produce an army leads to Romana's capture; it fails only because of the Doctor's sabotage."),
    "overall_portrayal": V("negative", "Cloning appears as a machine that a fanatic seizes to multiply himself for war; the story's resolution undoes it rather than vindicating it."),
    "themes": ["cloning"],
    "confidence": "medium",
    "sources": ["https://en.wikipedia.org/wiki/The_Leisure_Hive"],
    "amendments": [],
}

E["tt0562850"] = {
    "practitioners": [
        P("Davros", "creator", ["power", "ideological"], "negative", "villain", ["government", "military"],
          "Davros, chief of the Kaled scientific and military elite, creates the Daleks through experiments a colleague calls unethical and kills Kaleds who oppose him; critics call him a Hitler-like mad scientist whose creation consumes him, and the Daleks exterminate him."),
        P("Kaled leadership", "sponsor", ["ideological", "military"], "negative", "villain", ["government", "military"],
          "The Kaled leadership, staged with Nazi uniforms and salutes, seeks to keep its race pure by banishing the mutated Mutos and hosts Davros's project until the Doctor persuades it to halt; the story frames it as a fascist regime."),
    ],
    "intervention_outcome": V("negative", "The Daleks exterminate the Kaleds who oppose Davros, slaughter Thals and finally kill Davros; the Doctor can only delay their rise."),
    "overall_portrayal": V("negative", "The serial is read as a warning that scientists can deliberately bring about the ultimate evil; creating a race 'evil by design' is the story's horror, entangled with Nazi-style racial purity."),
    "themes": ["eugenics", "nazi", "mutants", "genetic_engineering"],
    "confidence": "medium",
    "sources": ["https://en.wikipedia.org/wiki/Genesis_of_the_Daleks"],
    "amendments": [],
}

E["tt0562969"] = {
    "practitioners": [
        P("Dastari", "creator", ["power"], "negative", "villain", ["academia"],
          "The biogeneticist Dastari, head of projects on the research station Space Station Camera, plans to extract the secret of time travel from the Second Doctor's genes and gives him a forced '50 per cent Androgum inheritance' to serve Chessene; he relents too late and is shot by her."),
        P("Chessene", "sponsor", ["power"], "negative", "villain", ["criminal"],
          "The augmented Androgum Chessene, conspiring with the Sontarans, asks Dastari to turn the Doctor into an Androgum so she can use the time module; she kills Dastari and dies in the sabotaged module."),
    ],
    "intervention_outcome": V("negative", "The Second Doctor is forcibly hybridised with blood taken from Shockeye without consent; the change only fails to become permanent because Shockeye breaks him out, and the plot ends in several deaths."),
    "overall_portrayal": V("negative", "Biogenetics is the instrument of kidnapping and forced transformation by power-seeking villains, with no positive counterpart."),
    "themes": ["hybrids_chimeras", "human_experimentation", "genetic_engineering"],
    "confidence": "medium",
    "sources": ["https://en.wikipedia.org/wiki/The_Two_Doctors"],
    "amendments": [],
}

E["tt3398976"] = {
    "themes": ["genetic_engineering", "cloning"],
    "confidence": "low",
    "sources": ["https://en.wikipedia.org/wiki/Knights_of_Sidonia"],
}

E["tt8303474"] = {
    "practitioners": [
        P("The architects of the plan (shadowy organisation)", "creator_and_deployer", ["ideological"], "negative", "villain", ["unknown"],
          "They plan to sterilise most of humanity through a vaccine to cut the population to about 500 million and avert planetary collapse; they kill people to stage a fake pandemic and hunt the young heroes, who expose them. They work with elites, NGOs and governments, but their own employer is not stated."),
    ],
    "intervention_outcome": V("negative", "The sterilisation scheme leads the conspirators to poison and kill people to sell the fake pandemic and to hunt the comic's fans; the source does not say whether the vaccine is ever administered."),
    "overall_portrayal": V("negative", "Coercive population control is the villains' conspiracy, presented as murderous and something the heroes must stop."),
    "themes": ["eugenics", "pandemic"],
    "confidence": "low",
    "sources": ["https://slate.com/culture/2020/09/utopia-amazon-series-remake-gillian-flynn-spoilers-uh-oh.html",
                "https://en.wikipedia.org/wiki/Utopia_%282020_TV_series%29",
                "https://fr.wikipedia.org/wiki/Utopia_%28s%C3%A9rie_t%C3%A9l%C3%A9vis%C3%A9e%2C_2020%29"],
    "amendments": [],
}

E["tt0562872"] = {
    "practitioners": [
        P("The Daleks (Supreme Dalek's faction)", "creator_and_deployer", ["military", "power"], "negative", "villain", ["military"],
          "The Daleks plan to duplicate the Doctor and his companions in a duplication chamber and use the copies to assassinate the Gallifrey High Council; they are the story's aggressors and are wiped out by the Movellan virus."),
        P("Davros", "deployer", ["power"], "negative", "villain", ["independent"],
          "Freed to cure the Movellan virus, Davros instead uses it to kill Daleks sent to kill him so that he can lead a new Dalek race; he ends infected by it."),
        P("The Doctor", "deployer", ["military"], "positive", "hero", ["independent"],
          "The Doctor realises the 'unexploded bombs' contain the Movellan virus and releases it against the Daleks to stop their attack, a defensive use of a bioweapon by the hero."),
    ],
    "intervention_outcome": V("mixed", "The duplication scheme is stopped before it works, and the bioweapon kills both Dalek factions, saving Earth at the cost of a huge body count and infecting Davros."),
    "overall_portrayal": V("negative", "Duplication and a species-killing virus are weapons in a grim, violent war among villains; the Doctor's use of the virus is a last resort, not an endorsement."),
    "themes": ["cloning", "engineered_pathogens"],
    "confidence": "medium",
    "sources": ["https://en.wikipedia.org/wiki/Resurrection_of_the_Daleks"],
    "amendments": [],
}

E["tt10483250"] = {
    "practitioners": [
        P("The parents (originals), with Zack's father's technology", "sponsor", ["power", "personal"], "negative", "villain", ["independent", "corporation", "government"],
          "The parents had their children cloned as younger bodies for their own memories, with technology from Zack's father (bio-technology industry), and stranded them in space when the Genome Control Act threatened exposure; they are arrested at the end. Affiliations mix private industry (Zack's father) and a senator (Luca's father)."),
        P("Noah Vix, King of Vixia", "sponsor", ["power"], "negative", "villain", ["government"],
          "Noah had Charce made as a spare body and ordered him to eliminate the other clones; his daughter Seira, who opposed the project, was assassinated, and Charce abolishes the monarchy."),
        P("Zack Walker", "creator", ["curiosity"], "neutral", "hero", ["independent"],
          "Zack runs the DNA test that reveals Quitterie and Funicia are identical, uncovering the cloning conspiracy; he is a sympathetic crew member."),
    ],
    "intervention_outcome": V("negative", "The cloning programme makes children into replaceable bodies and leads their parents to try to have them killed in space; the DNA test exposes the truth, but the harm drives the plot."),
    "overall_portrayal": V("negative", "Cloning is the originals' crime against their own children, condemned and punished at the end; the clones find worth in their bonds, not in the science."),
    "themes": ["cloning", "dna_identification"],
    "confidence": "high",
    "sources": ["https://en.wikipedia.org/wiki/Astra_Lost_in_Space"],
    "amendments": [],
}

E["tt0709227"] = {
    "practitioners": [
        P("Dr. Carson Beckett and the Atlantis medical team", "creator", ["military", "benevolent"], "positive", "hero", ["other"],
          "Beckett's retrovirus is meant to turn Wraith into humans, a weapon against the expedition's enemy; in this episode the team races to reverse the retrovirus's effects and save Sheppard (affiliation: the Atlantis Expedition)."),
    ],
    "intervention_outcome": V("negative", "The retrovirus turns Sheppard into an Iratus bug hybrid and endangers him; the source does not state how the reversal turns out."),
    "overall_portrayal": V("mixed", "The retrovirus causes the crisis, but the expedition's scientists are the heroes working to undo it, and the episode is a rescue story rather than a condemnation."),
    "themes": ["hybrids_chimeras", "genetic_engineering"],
    "confidence": "low",
    "sources": [SA2],
    "amendments": [],
}

E["tt0709236"] = {
    "practitioners": [
        P("Dr. Carson Beckett", "creator", ["military", "benevolent"], "positive", "hero", ["other"],
          "Beckett develops the retrovirus meant to turn Wraith into humans, the season's central project; here an incomplete version is used without his control (affiliation: the Atlantis Expedition)."),
        P("The Wraith girl", "deployer", ["personal"], "neutral", "ambivalent", ["independent"],
          "Raised in secret by a human, she takes the unfinished drug to turn herself human; the episode presents her sympathetically but says she does not consider the consequences."),
    ],
    "intervention_outcome": V("negative", "The summary stresses that she takes an incomplete drug without considering the consequences, and the next episode shows the retrovirus producing an Iratus hybrid; the exact outcome here is not stated."),
    "overall_portrayal": V("mixed", "A well-meant experimental treatment offers a Wraith raised among humans the chance to change what she is, but its unfinished state makes it dangerous."),
    "themes": ["genetic_engineering"],
    "confidence": "low",
    "sources": [SA2],
    "amendments": [],
}

E["tt0709248"] = {
    "practitioners": [
        P("Dr. Carson Beckett", "creator", ["benevolent", "military"], "positive", "hero", ["other"],
          "Beckett analyses Teyla's DNA with findings from an abandoned Wraith lab to explain her nightmares, and his discovery gives the expedition a possible way to gather intelligence on the Wraith (affiliation: the Atlantis Expedition)."),
    ],
    "intervention_outcome": V("positive", "The DNA analysis explains part of Teyla's trouble and opens a way to gather information on the approaching Wraith."),
    "overall_portrayal": V("positive", "Genetic analysis is a helpful tool in the hands of a sympathetic expedition doctor and yields a strategic advantage."),
    "themes": ["genetic_testing"],
    "confidence": "low",
    "sources": [SA1],
    "amendments": [],
}

E["tt0855631"] = {
    "practitioners": [
        P("The Ancients (makers of the device)", "creator", ["not_stated"], "not_applicable", "neutral", ["unknown"],
          "An Ancient device in Atlantis alters McKay's DNA; the source says nothing about who activated it or what the Ancients intended."),
    ],
    "intervention_outcome": V("mixed", "The DNA change gives McKay superhuman powers and greater brilliance, but also condemns him to death unless he overcomes his ego and ascends."),
    "overall_portrayal": V("mixed", "Genetic enhancement is shown as a seductive blessing that turns deadly, a moral about ego rather than about science; the source does not say how it ends."),
    "themes": ["human_enhancement", "genetic_engineering"],
    "confidence": "low",
    "sources": [SA3],
    "amendments": [],
}

(HERE / "evaluation.json").write_text(json.dumps(E, ensure_ascii=False, indent=1) + "\n")
ids = [x["id"] for x in json.loads((HERE / "input.json").read_text())]
assert set(ids) == set(E), set(ids) ^ set(E)
print("ok", len(E))
