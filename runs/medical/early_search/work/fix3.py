"""Scratch: gives read sources to three rows of records1.tsv and writes records3.tsv. Run after fix2.py."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
W = "https://en.wikipedia.org/wiki/"
FIX = dict(
    tt0528602=dict([(4, "high"), (5, "A pregnant woman who has miscarried twice faces an abortion to save her life. A doctor proposes moving the embryo into another woman's womb, and her younger sister volunteers."), (6, W + "List_of_The_Bold_Ones:_The_New_Doctors_episodes"), (9, "none")]),
    tt0636724=dict([(6, W + "List_of_The_Love_Boat_episodes"), (9, "The page read does not name the medical method.")]),
    tt0081728=dict([(5, "A professor develops a method of artificial insemination, and a Nobel laureate acts as donor. A businessman then persuades him to sell the sperm of elite men, and the firm ends up taking it by force."), (6, "https://fr.wikipedia.org/wiki/Voulez-vous_un_bébé_Nobel_?"), (9, "none")]),
)
rows = [line.split("\t") for line in (HERE / "records1.tsv").read_text(encoding="utf-8").splitlines() if line.strip()]
done = set()
for r in rows:
    if r[0] in FIX:
        done.add(r[0])
        for i, v in FIX[r[0]].items():
            r[i] = v
assert done == set(FIX), done
(HERE / "records1.tsv").write_text("".join("\t".join(r) + "\n" for r in rows), encoding="utf-8")
new = ("tt0744030", "United States; Canada", "embryo implantation", "drives the story", "medium",
       "Harrison finds that an old friend, at a hospital, is being forced to implant alien embryos in human hosts. A hybrid baby is born.",
       W + "War_of_the_Worlds_(1988_TV_series)", "none",
       "Sweep of the episode tables of English Wikipedia (wikitext) for words of the subject",
       "Borderline: the embryos are alien. The countries were taken from memory.")
(HERE / "records3.tsv").write_text("\t".join(new) + "\n", encoding="utf-8")
