"""Rulings that several sheets state, each written once; the build puts them into every sheet."""
# The curator, 2026-12-24: artificial wombs and hatcheries without cloning are assisted reproduction,
# told apart by the technique `artificial_womb`; the technique decides the field, never the purpose.
ARTIFICIAL_WOMBS = ", artificial wombs and hatcheries (without cloning)"
BY_TECHNIQUE = ("the technique used decides, never its purpose or outcome: insemination done for a cruel experiment "
                "is `reproductive` as much as a couple's treatment")


def fill(text):
    return text.replace("{{ARTIFICIAL_WOMBS}}", ARTIFICIAL_WOMBS).replace("{{BY_TECHNIQUE}}", BY_TECHNIQUE)
