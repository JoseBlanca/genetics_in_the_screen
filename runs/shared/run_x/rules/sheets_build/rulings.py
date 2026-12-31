"""Rulings that several sheets state, each written once; the build puts them into every sheet."""
# The curator, 2026-12-24: artificial wombs and hatcheries without cloning are assisted reproduction,
# told apart by the technique `artificial_womb`; the technique decides the field, never the purpose.
ARTIFICIAL_WOMBS = ", artificial wombs and hatcheries (without cloning)"
BY_TECHNIQUE = ("the technique used decides, never its purpose or outcome: insemination done for a cruel experiment "
                "is `reproductive` as much as a couple's treatment")

# The curator, 2026-12-29 (runs/medical/reproduction/rulings.md): what counts at the edges of the technique; that
# treating infertility without a technique is `medical`: confirmed by the curator the same day
REPRODUCTION_LIMITS = ("rare techniques in people count (ovarian tissue frozen, a womb transplanted to receive an embryo, embryos made "
                       "for research), techniques used on animals do not; a technique planned, refused, called off, faked or only claimed "
                       "counts when the plot turns on it; so does a story that exists because of a technique used before it began (a child "
                       "looks for the donor); infertility with only tests, drugs or timed intercourse does not (treating it is `medical`), "
                       "nor does a surrogate whose IVF is only implied")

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
# The curator, 2026-12-28 (runs/nature_applied/rules_draft.md, coding_rules_draft.md): applied knowledge of nature
NATURE_PRACTICE = ("**applying knowledge of living nature to act on it**: acting on animals, plants, or a wild or cultivated place, to change, "
                   "control, use, protect or restore them, by using what is known of them (how an animal behaves or what it needs, how a crop "
                   "grows, what kills a pest, how soil, water or a wild place works), known from science, a book, a tradition or experience; "
                   "farmers and amateurs included, whatever the title: controlling a pest or a plague; growing crops, trees or livestock when the "
                   "story turns on how it is done (a method, a disease, a drought, a plan to make something grow); bringing a species to a "
                   "place or back to it; managing wildlife, water or a wild place (sharing out or damming the water of the fields too, when the story turns on it, "
                   "whoever owns it); protecting or restoring a species or a place; making a "
                   "dead place or planet live (a stated project to do it is enough); rescuing, raising or returning to the wild one animal with knowledge of it; protecting a herd "
                   "or a population from a disease. The end may be bad: a pest released on crops by what is known of it counts. When the knowledge applied cannot be named, it is not of the field")
NOT_PRACTICE = ("a farm, a ranch, a vineyard or a garden as only the setting; hunting, taming, training, riding, zoos or trade, unless done to "
                "manage or protect a population; saving an animal out of affection with no knowledge of it used; a protest, a lawsuit or a "
                "sabotage in defence of nature that rests on no knowledge of nature; guarding animals from poachers, or hunting poachers down, when no "
                "knowledge of nature used for it can be named; killing one dangerous animal or a monster; people "
                "harmed by pollution or a poison, and those who investigate it; aliens who invade the Earth or change it for themselves; magic; "
                "breeding or crossing to change animals or plants, cloning or changing genes (`genetic`; pairing the last animals of a species so that it "
                "survives, with nothing said of heredity, is `nature_practice`); treating an animal as a patient (`veterinary`)")
STUDY_OR_PRACTICE = ("finding out is `nature_study`, using what is known is `nature_practice` (testing what kills a pest: study; spraying it: "
                     "practice); an act that does both takes both fields; so does the defence of nature by those who study it, when they act on "
                     "nature with what they know")
# The session, 2026-12-29, after the trial of assisted reproduction (runs/shared/run_v/doubts.md): to be confirmed
AROUND_REPRODUCTION = ("an operation that is a step of an IVF (eggs or sperm taken out) belongs to it, `reproductive` only; care for a harm "
                       "the technique does, and the reduction of a multiple pregnancy, are `medical`, as abortion is; developing or testing a "
                       "technique of reproduction takes both `reproductive` and `medical_research`")
RULINGS = {
    "{{AROUND_REPRODUCTION}}": AROUND_REPRODUCTION,
    "{{NATURE_PRACTICE}}": NATURE_PRACTICE,
    "{{NOT_PRACTICE}}": NOT_PRACTICE,
    "{{STUDY_OR_PRACTICE}}": STUDY_OR_PRACTICE,
    "{{ARTIFICIAL_WOMBS}}": ARTIFICIAL_WOMBS,
    "{{BY_TECHNIQUE}}": BY_TECHNIQUE,
    "{{REPRODUCTION_LIMITS}}": REPRODUCTION_LIMITS,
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
