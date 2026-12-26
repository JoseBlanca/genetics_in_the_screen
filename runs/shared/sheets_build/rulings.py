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
RULINGS = {
    "{{ARTIFICIAL_WOMBS}}": ARTIFICIAL_WOMBS,
    "{{BY_TECHNIQUE}}": BY_TECHNIQUE,
    "{{MEDICAL}}": MEDICAL,
    "{{MEDICAL_RESEARCH}}": MEDICAL_RESEARCH,
    "{{TREAT_OR_STUDY}}": TREAT_OR_STUDY,
    "{{NOT_MEDICINE}}": NOT_MEDICINE,
}


def fill(text):
    for name, ruling in RULINGS.items():
        text = text.replace(name, ruling)
    if "{{" in text:
        msg = f"unknown ruling: {text[text.index('{{'):][:40]}"
        raise ValueError(msg)
    return text
