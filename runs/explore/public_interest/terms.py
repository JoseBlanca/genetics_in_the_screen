"""Draft term families, one per topic (for the curator to correct). NGRAM: all variants, summed.
HANSARD: fewer, main terms (one web request per term and period). Terms left out on purpose:
artificial insemination (mostly cattle), cloned human (cloned human genes), mutants and transgenic (laboratory vocabulary),
feeble-minded (mental-health law), OMG/GMO alone (other meanings)."""
NGRAM = {
    "Eugenics": ["eugenics", "eugenic", "race suicide", "racial hygiene", "sterilization of the unfit"],
    "Radiation and heredity": ["genetic effects of radiation", "genetic damage", "genetic hazards", "radiation mutations"],
    "Germ weapons": ["biological warfare", "germ warfare", "biological weapons", "bioweapons", "bioweapon"],
    "Test-tube babies": ["test tube baby", "test tube babies", "test-tube baby", "test-tube babies",
                         "surrogate mother", "surrogate motherhood"],
    # The debate's wording (peaks 1977); contained in "recombinant DNA", so the two rows are never summed.
    "Recombinant DNA debate": ["recombinant DNA research", "recombinant DNA debate"],
    "Recombinant DNA, any use": ["recombinant DNA", "gene splicing"],
    # Ambiguous: used for both recombinant DNA and reproductive technologies (the curator, 2026-12-23).
    "Genetic engineering": ["genetic engineering", "genetic manipulation"],
    "Modified microbes": ["genetically engineered bacteria", "genetically engineered organisms",
                          "genetically engineered microorganisms"],
    "Cloning people": ["human cloning", "human clone", "human clones", "cloned humans", "cloning humans"],
    "Genetic testing": ["genetic testing", "genetic screening", "genetic discrimination", "genetic privacy"],
    "GM food and crops": ["genetically modified food", "genetically modified foods", "genetically modified crops",
                          "genetically modified organisms", "GM food", "GM foods", "GM crops", "Frankenfood"],
    "Designer babies": ["designer baby", "designer babies"],
}
HANSARD = {
    "Eugenics": ["eugenics", "eugenic"],
    "Radiation and heredity": ["genetic effects", "genetic damage"],
    "Germ weapons": ["biological warfare", "germ warfare", "biological weapons"],
    "Test-tube babies": ["test tube baby", "test tube babies", "surrogate mother"],
    "Recombinant DNA, any use": ["recombinant DNA"],
    "Genetic engineering": ["genetic engineering", "genetic manipulation"],
    "Cloning people": ["human cloning"],
    "Genetic testing": ["genetic testing", "genetic screening"],
    "GM food and crops": ["genetically modified", "GM crops"],
    "Designer babies": ["designer baby", "designer babies"],
}
PERIODS = [(y, y + 4) for y in range(1900, 2025, 5)]
