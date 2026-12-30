"""R003: what the coders' reasons give as the ground of a negative portrayal of research. One reader (Claude, this session), who knew the
portrayals and the question: a reading aid, not a coding. All 82 negatives of medicine, psychology and psychiatry; 50 of the 196 of genetics,
drawn with seed 20261230. Writes reasons.csv and prints the counts. Run after build.py: uv run runs/explore/why_research_negative/reasons.py

S those it is tried on are harmed, or used as material (a researcher who tries it on themselves included) | C no consent, deceit, captives
O what it makes, frees or finds harms others | E done for other ends: money, fame, power, weapons | H secret, illegal or covered up
N the reason says that no good comes of it, or only a repair of its own harm | X warnings ignored, untested, too far too fast
K knowledge, science or the experiment is put before people, said by those who do it or against them | B breaks the order of nature
R ridiculed, false or futile"""
import csv, random, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from tables import wilson

CODES = {
"medical": """tt0049363 OHN|tt0063442 SCN|tt0063549 OBNX|tt0069372 SCERN|tt0074851 SCEN|tt0075859 SEN|tt0081572 SCEN|tt0083849 SCEN|tt0083863 SHO|tt0093286 SN
tt0094962 SOX|tt0095756 SC|tt0098193 SC|tt0102848 SCN|tt0106421 SCHN|tt0116768 SEXN|tt0118912 O|tt0251075 SN|tt0279493 CEHN|tt0280593 SCHO|tt0407696 SCEN|tt0438427 SEH
tt0442896 SCE|tt0620034 SCN|tt0742251 OBN|tt0764037 CHRN|tt0818418 SN|tt0909544 CEH|tt0951357 OX|tt10231326 OHN|tt10247678 SCHN|tt1065036 SCH|tt11580602 SCHE|tt1270096 OBX
tt1281841 CEHN|tt12876244 SERX|tt1353097 SCEH|tt1363468 SN|tt13648286 SCEN|tt13834006 CXR|tt13964142 SCN|tt15048078 SCON|tt16252620 SN|tt1698097 SN|tt1710900 SCER|tt17219484 SB
tt1798181 SCX|tt19766558 CEON|tt2592614 OEN|tt28526239 SCEH|tt3164782 S|tt3570210 ON|tt3949936 SEON|tt4218998 SCHN|tt4704918 OHN|tt5352888 SNK|tt5481404 SCHK|tt6164212 SH""",
"psychological": "tt0091553 ON|tt0163799 SCN|tt0212275 SC|tt0219822 SRN|tt0233910 SO|tt0330171 SCE|tt0508907 SCEN|tt0519606 SEN|tt1229164 SON|tt1311082 SCK|tt7821116 CRN",
"psychiatric": "tt0071211 SEHX|tt0091444 SC|tt0094701 SCN|tt0099173 XB|tt0135444 OK|tt0185371 SN|tt0223154 SCK|tt0289765 REN|tt0290230 CO|tt0402249 SC|tt14471774 SN|tt5580252 SC|tt9249086 SC",
"genetic": """tt0649365 EK|tt0374455 SCO|tt1509125 SCOK|tt0638731 OXK|tt20565150 SCBNK|tt0386741 SH|tt9288892 SOBN|tt0979137 SNK|tt11946300 OK|tt0244684 SCHK|tt0960890 SC|tt15058024 SCOE
tt0760437 SER|tt3570210 O|tt1855325 SC|tt11580602 SCH|tt0702794 SENK|tt9896768 SCE|tt1659175 SOE|tt8489330 SCK|tt0636177 SCHK|tt1137996 OB|tt0434694 SEBK|tt1159984 OX|tt14502728 SCK
tt6203998 SCK|tt0078087 OK|tt13654226 SEHK|tt0140751 COXH|tt2200779 OHK|tt15048024 OXK|tt1877832 SC|tt0091343 SCOH|tt22084616 SCE|tt0085169 SCH|tt24786094 SCE|tt0172086 SOK|tt0155425 ORN
tt4276624 SX|tt0756509 SC|tt0072844 SCER|tt0429416 SCK|tt11125620 SCK|tt1136608 SCEH|tt1321713 SCOH|tt3974320 SXK|tt18413900 SC|tt11839578 OE|tt0096063 OHB|tt7277942 SCK"""}


def main():
    with (HERE / "cases.csv").open(encoding="utf-8") as h:
        cases = [r for r in csv.DictReader(h) if r["portrayal"] == "negative"]
    rows = []
    for field, text in CODES.items():
        coded = dict(x.split() for line in text.splitlines() for x in line.split("|"))
        ids = [r["imdb_id"] for r in cases if r["field"] == field]
        if field == "genetic":
            random.Random(20261230).shuffle(ids)
            ids = ids[:50]
        assert set(ids) == set(coded), (field, set(ids) ^ set(coded))
        rows += [{"field": field, "imdb_id": i, "grounds": "|".join(coded[i])} for i in ids]
        counts = Counter(c for i in ids for c in coded[i])
        print(field, len(ids), {c: f"{counts[c]} ({100 * counts[c] / len(ids):.0f}%, {100 * wilson(counts[c], len(ids))[1]:.0f}-{100 * wilson(counts[c], len(ids))[2]:.0f})" for c in "SCOEHNXKBR"},
              "| S or C or O:", sum(bool(set("SCO") & set(coded[i])) for i in ids), "| K without S, C or O:", sum("K" in coded[i] and not set("SCO") & set(coded[i]) for i in ids))
    with (HERE / "reasons.csv").open("w", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)


if __name__ == "__main__":
    main()
