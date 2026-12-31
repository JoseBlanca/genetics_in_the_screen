"""The purposes of the genetic interventions meant to heal, prevent or save, one label per act. Writes therapy_labels.csv.

One reading by one session (2026-12-29) of the coded act: its slots, those it is done to and its line of evidence, with every
portrayal and judgement hidden. NOT a settled coding: no second reader, and the summaries were not read. Candidates: genetic acts
that intervene and aim to heal, relieve or give spare parts, or that bear on a disease and aim to protect, preserve, bond, reproduce or
shape heredity.
T  treats an illness, injury or disability somebody already has     P  prevents a disease in somebody (vaccine, pill, early operation)
R  reproductive prevention of a hereditary disease, wanted           C  the same, imposed (sterilisation, a ban)
D  develops a remedy, or tries it with no identified patient          U  undoes a change or a disease that genetics or a made germ caused
S  parts, or a body, taken from somebody made for it                  X  none of these
Run: python3 runs/explore/cross_field/label_therapy.py"""
from common import *
L = """tt0052187 T3,7|tt0060672 D2|tt0063729 X3|tt0065842 D1|tt0066349 X7|tt0067669 S1,2|tt0069795 T3,4,6 U16|tt0070423 T6|tt0073754 S4|tt0076190 U10
tt0076458 D2|tt0076590 T2|tt0078062 S1,2,3,4,8|tt0078404 T5,13|tt0084684 T4,5|tt0096584 U17|tt0097368 U18|tt0099387 U5,8|tt0101029 X20|tt0101368 D3 T5,6,9,15
tt0102709 D2|tt0104981 C6|tt0108783 U6,27,53|tt0112159 X6|tt0112319 U11|tt0117218 D2 T6|tt0119279 C1 X2|tt0119961 U12,13|tt0120611 D11 T12,20
tt0123816 X3,9,91,93,175 T13,17,122,123,221,246 U103,203,236,241 D220,232 S14,16|tt0126245 S2,3|tt0131613 U21,45,50,53,76,84,98,102,108,109,122,125,154,168,169,234,237,239,242,249
tt0143746 T2,4|tt0146233 U8|tt0158051 T3,4,6,8|tt0189973 T1|tt0190273 S1|tt0196764 X4|tt0204993 X4 T17,29,35 U27,28,119 S59,60|tt0213327 S6 X11,61 T60|tt0214677 D1
tt0218080 U8|tt0218791 S16|tt0220107 C3,10|tt0228786 X1,2,3|tt0246834 U12|tt0253754 U7|tt0272880 T8|tt0285331 U28,37|tt0286716 U4|tt0289658 R1
tt0374454 T2,4 D3|tt0374455 U3,32,33,69,97,99,120,124,125|tt0386741 T1,2,3|tt0390708 X5|tt0396514 T8|tt0402022 U7|tt0419706 T15|tt0427392 D17 T18
tt0429422 S1,2,3,70,71 D16,39,58,236,280 T55,59,64,72,120,175,238,281,282 X146,147,211,287 U192,193,194,255,256|tt0432021 X3 U14|tt0459392 T1|tt0480489 U31
tt0490240 D1 T2,3 U5|tt0527925 D3|tt0553474 R10|tt0584450 U4,5,6|tt0610945 U7|tt0636177 T1|tt0644550 R1|tt0663234 D1,2|tt0681826 D1 T2,5|tt0684950 U6
tt0694233 D1|tt0698552 D1|tt0702794 D2|tt0703703 D2|tt0706330 S6,13|tt0708634 U7,8,9,16|tt0709000 U5,8,14|tt0723375 U9|tt0760437 U36|tt0768212 T8,9
tt0772145 X9|tt0805576 D6|tt0812083 T3|tt0813715 X6,9,54,84,120 S16 U98 T151,152|tt0816711 P13,14|tt0819018 R3|tt0823333 T24|tt0844894 U9,14,15|tt0866432 X3
tt0948470 D7,8,10 T11,12 U19|tt0950753 X10|tt0965394 X9,47,108 U54,86,107 T123|tt0979137 D3,4 T5|tt0984977 T9,10|tt10207090 S8,9|tt10483250 S1,2,3,4,8
tt1071203 X12|tt11125620 U19|tt1136608 U11|tt1137996 D2,3,4|tt11580602 T5,6,17|tt1160699 T26|tt11680642 T41|tt1181919 U13,16|tt11829316 P5,8,10,12 D19 T24,30
tt1185876 U13|tt1220634 X10,16,18|tt12327578 X5 T17,40,44 U32,33,38,47,48,54|tt1256118 D1|tt1263287 P7,9,10|tt12809988 D6,8,10 X9 U20,30,33,42|tt12837488 S1
tt12851324 D3|tt1307824 U8,31 X24|tt1321713 U26|tt13323626 D12|tt13634792 T34|tt13696224 R15|tt1408101 T4,17|tt14419076 X3|tt14444722 X1 R2
tt14502728 D4 T6,11,12 U27,32,38,43,46,47|tt1461321 T1|tt1483013 X11|tt14906826 U5,7,14,23|tt15048024 D3|tt15478076 T2,3,5,11|tt1591493 T1,2,34,35,39,44 U37
tt1622894 X2|tt1798194 D5|tt1816768 U5|tt1835955 D4,5|tt18412256 T15|tt18413900 T10|tt1877832 T3|tt19899752 D1 X2,3 U24|tt2000353 S11|tt2122656 D6 T19,43
tt21308888 T2 U20,22|tt2177461 X4,23,25 T5,10|tt2215797 T22 X43|tt2384811 X13|tt24786094 T6|tt26756685 U3|tt2758950 T24 U25,26,62|tt31036941 D10,15|tt32123395 T2,5 X7,15
tt3223980 S1|tt3409208 D1 T4|tt3450958 D1|tt3560430 D16,21 U24|tt3570210 D1 P2 U6|tt3695904 S5|tt3843168 D3,4,8,16,107 T15,17,74,77,87,103,110 U60,61,78
tt3974320 T5 X11|tt4276624 X11 S13|tt4343108 D15,17,31 T22,23,35|tt4540422 D3|tt4575932 D3|tt4935110 U4,17|tt5296406 X30|tt5311542 C1,7|tt5337806 C1 X19
tt5420376 X33|tt5515212 D1,4,18 U13,17,41|tt5544224 D1|tt5884052 T10 U22,25|tt5957644 X1 U4,15,16|tt5981944 T8,9|tt6045840 U52,66|tt6203998 D4,8
tt6656238 D1,8,13,23 T3,46,50 U28,29,31 X40,48,53|tt6917250 R14 X15|tt7588054 U13,19,21,40,100,101,102,108,121 D42,87 T47 S70,71 X104|tt8128866 S1,2|tt8489330 T12
tt8806524 U26,29,62|tt9021332 R10|tt9686194 S6 X11,30 T32"""
INTERVENE = {"create","modify","use","care","transmit","substitute","prevent","raise","accept"}
def candidate(i, a):
    pu, tr = set(a["purpose"]), set(a["trait"])
    return a["order"] in GENETIC[i] and a["act"] in INTERVENE and (pu & {"heal","relieve","spare_parts"} or
        ("disease" in tr and pu & {"protect","shape_heredity","reproduce","preserve","bond"} and a["agency"] != "none"))
if __name__ == "__main__":
    got = {}
    for item in L.replace("\n", "|").split("|"):
        i, *groups = item.split()
        for g in groups:
            for o in g[1:].split(","):
                assert (i, int(o)) not in got, (i, o); got[i, int(o)] = g[0]
    out, missing = [], []
    for i in RATED:
        for a in facts(i)["actions"]:
            if candidate(i, a):
                k = (i, a["order"])
                if k not in got: missing.append(k); continue
                out.append((i, WORKS[i]["title"], a["order"], got.pop(k), a["act"], "|".join(a["technique"]), "|".join(a["purpose"]), a["success"], a["evidence"]))
    assert not missing and not got, (missing, got)
    write("therapy_labels.csv", ("imdb_id","title","order","label","act","technique","purpose","success","evidence"), out)
    print(len(out), collections.Counter(r[3] for r in out), {k: len({r[0] for r in out if r[3]==k}) for k in "TPRCDUSX"})
