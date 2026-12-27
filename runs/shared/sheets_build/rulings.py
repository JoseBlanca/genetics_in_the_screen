"""Rulings that several sheets state, each written once; the build puts them into every sheet."""
# The curator, 2026-12-24: artificial wombs and hatcheries without cloning are assisted reproduction,
# told apart by the technique `artificial_womb`; the technique decides the field, never the purpose.
ARTIFICIAL_WOMBS = ", artificial wombs and hatcheries (without cloning)"
BY_TECHNIQUE = ("the technique used decides, never its purpose or outcome: insemination done for a cruel experiment "
                "is `reproductive` as much as a couple's treatment")

# The curator, 2026-12-26 (runs/medical/decisions.md, 13): treating and research are judged apart, so each
# is a field; research counts without a patient, and so does changing healthy people; learning does not.
MEDICAL = ("**treating people**: diagnosing, treating, operating on or nursing a living human patient, or deciding not "
           "to; an untried treatment given only to save this patient; treating and containing a natural epidemic; reviving a "
           "patient who has just died, as a doctor does; abortion, contraception and ordinary births")
MEDICAL_RESEARCH = ("**trying to learn or develop something** about the human body, its diseases or their remedies, beyond one "
                    "patient's care, with or without a patient: looking for the cause of a disease or an epidemic; developing a "
                    "drug, a vaccine, an operation or a device put in the body; a trial or an experiment on people, on animals or "
                    "on oneself; a drug or an operation tried on healthy people to change or strengthen them")
TREAT_OR_STUDY = ("finding out what one patient has is treating, however hard it is; an act that both treats a patient "
                  "and studies something takes both fields, `medical` and `medical_research`; what is done decides, "
                  "not the job title")
NOT_MEDICINE = "learning or teaching medicine (lectures, dissection, exams)"
# The curator, 2026-12-25 (runs/medical/decisions.md, 10; runs/nature/rules_draft.md): the study of nature
NATURE_STUDY = ("**studying living nature to know it**: watching, following, describing, collecting, classifying or testing "
                "animals, plants or their environment, in the wild or in captivity, whatever the person's profession or title, "
                "amateurs included; fossils too, and living dinosaurs, invented species and the life of other planets when they are "
                "studied as nature; studying or testing animals or plants in order to control them or fight them; examining the wounds or "
                "remains of a victim to know which animal did it; defending nature, when done by those who study it or because of what "
                "a study found")
NOT_NATURE = ("hunting, trade, training for shows, zoos and gardens, unless somebody also studies the animals or plants; "
              "defending nature with no study behind it; an alien met only as an enemy or a patient; watching animals with no wish to "
              "know, record or find them; giving or showing animals or plants only to please somebody; killing pests, by itself; a biologist who does none of this work in the story")
NATURE_OR_MEDICINE = ("research on animals or plants for a medical or a genetic end (a drug tried on monkeys, a cure sought in the "
                      "forest) is `medical_research` or `genetic`; it is also `nature_study` only when the animals or plants are studied for "
                      "themselves too")
RULINGS = {
    "{{ARTIFICIAL_WOMBS}}": ARTIFICIAL_WOMBS,
    "{{BY_TECHNIQUE}}": BY_TECHNIQUE,
    "{{MEDICAL}}": MEDICAL,
    "{{MEDICAL_RESEARCH}}": MEDICAL_RESEARCH,
    "{{TREAT_OR_STUDY}}": TREAT_OR_STUDY,
    "{{NOT_MEDICINE}}": NOT_MEDICINE,
    "{{NATURE_STUDY}}": NATURE_STUDY,
    "{{NOT_NATURE}}": NOT_NATURE,
    "{{NATURE_OR_MEDICINE}}": NATURE_OR_MEDICINE,
}


def fill(text):
    for name, ruling in RULINGS.items():
        text = text.replace(name, ruling)
    if "{{" in text:
        msg = f"unknown ruling: {text[text.index('{{'):][:40]}"
        raise ValueError(msg)
    return text
