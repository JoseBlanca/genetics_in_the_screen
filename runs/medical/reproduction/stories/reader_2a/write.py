"""Write verdicts.json from the verdicts read and judged by hand, and check them against the part."""
import json, re
from pathlib import Path
HERE = Path(__file__).parent
# series-row | verdict | rule | group | sure | episodes | reason
T = """
tt0066696-01|yes|yes|A|yes|tt0764584|The adultery suit exists only because the wife conceived by artificial insemination.
tt0072554-01|yes|yes|A|yes|tt1102882|The request for sperm, the doubts and the withdrawal are the plot, though it is never done.
tt0072554-02|no|5|B|yes|tt1293416|A diagnosis of infertility; fertility clinics are named in one line and no technique is taken up.
tt0088470-01|yes|yes|A|yes|tt0502135|Sandra's plan to be inseminated, and its abandonment, is a real strand of the episode.
tt0094514-01|yes|yes|A|yes|tt0653727|The sperm bank and the request to Frank move the whole plot.
tt0094514-02|no|4|B|yes|tt0653937|One line on fertility clinics in a story of an accidental pregnancy.
tt0088526-01|yes|yes|A|yes|tt0589828 tt0589721|Rebecca's insemination drives the first episode and causes the quarrel of the second.
tt0088526-02|no|4|B|yes|not_stated|A clip that repeats a scene of the other story.
tt0158772-x1|no|8|A|no|tt4607682|Told in the note, without a row: Masato, the stolen test-tube zygote bred as a pilot, is a clone of Kihara.
tt0806910-01|yes|yes|A|yes|tt1223131|The murdered woman carried a child conceived by artificial fertilisation in her doctor's practice, which is the secret of the case.
tt0806910-02|yes|yes|B|yes|tt1361254|The case turns on a clinic that implants other people's eggs.
tt0806910-03|yes|yes|C|yes|tt2372270|The case turns on who secretly gave the sperm for the patients' children.
tt0806910-04|yes|yes|D|yes|tt7064562|The victims are half-siblings born of one woman's eggs implanted in many patients.
tt0806910-05|yes|yes|E|yes|tt13364390|The family's secret is that the grandmother's egg was used.
tt0806910-06|no|6|F|no|tt29519580|The plot is the surrogacy; a fertility clinic is named only as the place, and the embryo transfer is implied and never spoken of.
tt0806910-07|no|4|G|yes|tt0780620|Tissue of an aborted foetus treats another in the womb; no technique of the list is part of the plot.
tt1280822-01|yes|yes|A|yes|tt1875249|The suit is against a sperm bank over a donor's untested mutation.
tt1280822-02|yes|yes|B|yes|tt2194454|The case is about a private sperm donor's place in the child's life.
tt1280822-03|yes|yes|C|yes|tt2946002|The IVF in Moldova with donated egg and sperm is told in court and decides whose child it is.
tt1280822-04|yes|yes|D|yes|tt2993294|The case is a dispute over frozen embryos.
tt1280822-05|yes|yes|E|yes|tt3625310|The search for a marrow donor runs through an anonymous sperm donor and his other children.
tt1280822-06|yes|yes|F|yes|tt3001884 tt2993294 tt3100970 tt3113994 tt3045732 tt3142124 tt3625330|Stacy's choice of a donor, insemination and pregnancy are the arc.
tt1280822-07|yes|yes|F|no|tt3001882 tt3084252 tt3129202 tt3093090 tt3292034 tt3520868 tt3563828 tt3625132 tt3568832|Minor moments of the arc of Stacy's donor pregnancy, which qualifies as a whole; not a story of its own.
tt0166453-01|yes|yes|A|yes|tt0664564 tt0664563 tt0664570 tt1098857 tt0664568 tt1098858 tt0664549|Tracy's insemination, from decision to birth, is the premise and the arc.
tt0166453-02|yes|yes|B|no|tt0664552|Her status as an inseminated mother wins the place at the first academy, so part of the story would change, though the rivalry for the second school stands.
tt0166453-03|yes|yes|C|no|tt1007677|The unknown name of the donor is used as an argument and its discovery closes the episode; a small but real strand, long after the insemination arc has ended.
tt1597420-01|yes|yes|A|yes|tt2098290|Jackie's choice of Joe's sperm at a sperm bank is the plot.
tt1597420-02|no|4|B|yes|tt3000546|A way round a vasectomy proposed in passing.
tt1597420-03|no|4|C|no|tt3764826|The false donor story is only what Dani believes; the plot is that Joe is her father by an ordinary affair, and it stands without it.
tt1597420-04|no|4|D|yes|tt3634238|A fertility specialist is suggested in a line and refused.
tt3376556-01|yes|yes|A|yes|not_stated|Gabriel seeks the children born of the semen he sold, which is the premise.
tt3376556-02|yes|yes|A|no|not_stated|The hidden donor of Magdalena's insemination breaks her marriage; she is one of Gabriel's four women, so it is a thread of the one continuous story.
tt3376556-03|yes|yes|A|no|not_stated|Julieta's birth by insemination is her secret and her link with Gabriel; a thread of the same continuous story.
tt0257315-01|yes|yes|A|yes|tt0992341|The plot is the request that Ben be a sperm donor and the clinic's finding.
tt0257315-02|no|4|B|yes|tt0654426|A joke and a word in a list of jobs.
tt19389564-01|yes|yes|A|yes|tt19722522 tt19722520 tt19722518 tt19722526 tt19722524 tt19722528 tt32145866 tt32152118 tt32152140 tt32200371 tt32200387|Nana's self-insemination with stolen sperm drives the series.
tt19389564-02|yes|yes|A|no|tt19722526 tt19722524 tt19722528|The wrong insemination comes from the straws Nana misplaced in the theft, and belongs to the same cover-up.
tt19389564-03|yes|yes|B|yes|tt19722522 tt19722526 tt19722528|The strand is the insemination of Helle's partner and its result.
tt19389564-04|yes|yes|C|yes|tt19722520 tt19722518 tt19722524 tt19722528|The strand is the couple's IVF and what they do with the pregnancy.
tt19389564-05|yes|yes|D|yes|tt19722518|Treatment refused for age starts a debate that changes the clinic's rule.
tt19389564-06|no|9|E|no|tt32200371 tt32200387|Lucia's pregnancy is an ordinary one seen in a scan, and hiding it involves no technique.
tt19389564-07|yes|yes|F|no|tt19722522 tt19722520 tt19722518 tt19722526 tt19722524 tt19722528|Several small unconnected cases in one row, each about insemination or donation at the clinic; none would exist without the technique.
tt19389564-08|yes|yes|A|no|tt32145882|A minor moment of the arc of the stolen sperm, between Nana and the father who does not yet know; not a story of its own.
tt0103426-01|yes|yes|A|yes|tt0589903|Blanche's request for her daughter's egg is the plot.
tt13244588-01|yes|yes|A|yes|tt13983154 tt14081584 tt14180124 tt14270914 tt14582828 tt14635150|The search for the donor who fathered Nicky is the arc.
tt13244588-02|yes|yes|B|no|not_stated|A child born of Octavio's donations appears, a consequence of the technique, but the sources tell almost nothing of it.
tt0108778-01|yes|yes|A|yes|tt0583619|Monica's plan to have a baby with bank sperm is the plot.
tt0108778-02|yes|yes|B|yes|tt0583541 tt0583600 tt0583608 tt0583552 tt0583440|The embryo transfer to Phoebe is shown and starts the arc.
tt0108778-03|yes|yes|C|yes|tt0583605 tt0583597|A possible sperm donor is brought home and refused, which is the plot of the second episode.
tt0108778-04|no|4|D|no|not_stated|Joey is paid as a subject of a fertility study; nobody is to be conceived, and no technique of the list is at stake.
tt0108778-05|no|4|E|yes|not_stated|Only lines on donating sperm.
tt0108778-06|no|4|F|yes|tt0583471|One line that recalls the triplets, years after that story closed.
tt0108778-07|no|4|G|yes|tt0583580|One line on infertility.
tt0115320-01|yes|yes|A|yes|tt0678066 tt0678067|The story is set in a fertility clinic whose patients' children were screened in secret.
tt0115320-02|yes|yes|B|yes|tt0678129 tt0678130|Ethan was made with stolen frozen sperm, and finding him is the story.
tt0115320-03|no|5|C|yes|tt0678080|Fertility drugs and a pregnancy, without a technique of the list.
tt2645122-01|yes|yes|A|yes|tt5500966 tt5500968 tt5500970 tt5500972 tt5500974 tt5500976 tt5500978 tt5500980|The suit is over a frozen embryo.
tt2645122-02|no|5|B|yes|tt2730290 tt2891852 tt5500976 tt5500978|Infertility with tests only, and a pregnancy without treatment.
tt0880565-01|yes|yes|A|yes|tt9842974|Embryos sold by a clinic and a daughter by donor sperm are the plot.
tt0880565-02|yes|yes|B|yes|tt14605650|The murderer, owner of a sperm bank, frames a man with the sperm he had just donated.
tt0880565-03|no|7|C|yes|tt3215018|The semen is a stallion's.
tt6925076-01|yes|yes|A|yes|tt6955406 tt6955436 tt6955470 tt6955480 tt6955492 tt6955514 tt6955500 tt6955506 tt6955502|The child by an unknown donor is the premise and the final revelation.
tt0312151-01|yes|yes|A|yes|not_stated|The insemination by mistake causes the whole plot.
tt20227130-01|yes|yes|A|yes|tt20232296 tt20232298 tt20232300 tt20232304 tt20232316 tt20232318 tt20232320 tt20232342|The insemination by mistake causes the whole plot.
tt20227130-02|yes|yes|A|no|tt20232302 tt20232314 tt20232328 tt20232332 tt20232336|Episodes of the same continuous story in which the insemination is only recalled; not a story of its own.
tt18079692-01|yes|yes|A|yes|tt18116602 tt20413496 tt20413498 tt20413500 tt20413506 tt20413512 tt20413508 tt20413510|The embryo transferred to the wrong woman causes the whole plot.
tt18079692-02|yes|yes|A|no|tt20413504 tt20413502|The same people go on with the same struggle: the pregnancy, and then whose child the baby is; not a story of its own.
tt38644602-01|yes|yes|A|yes|not_stated|Marie's conception with mixed-up sperm and the search for her father are the plot.
tt38644602-02|yes|yes|A|no|not_stated|The study is about azoospermia and not a technique, but through it Marie learns the secret of her conception, so it is a thread of the one continuous story.
tt5848774-01|yes|yes|A|yes|tt6811750 tt6811758 tt6811762 tt6811764 tt6811768 tt6811772 tt6811778 tt6811780 tt6811786 tt6811788|The season follows one round of IVF with a sperm donor.
tt5848774-02|yes|yes|A|no|tt6811768|Its own plot is not known, but it is an episode in the middle of the IVF round; not a story of its own.
tt0106017-01|yes|yes|A|yes|tt0788518|The request for Grace's egg, the shots and the refusal are the plot.
tt0106017-02|no|5|B|no|tt0591700|A fertility clinic is proposed a season earlier, with no technique named; it could be read as the start of the same wish for a child.
tt0106017-03|no|9|C|yes|tt0591745 tt0591682|A pregnancy and a birth with no technique stated.
tt0103512-01|yes|yes|A|yes|tt0674723|A doctor's secret insemination of a patient is the mystery and the crime.
tt0103512-02|yes|yes|B|yes|tt0674703|The IVF is spoken of as the origin of the pregnancy that is fought over in court.
tt0103512-03|yes|yes|C|yes|tt0674667|Human embryos are carried by cows, so the technique is used for people and drives the plot.
tt0103512-04|yes|yes|D|yes|tt0674705|The dispute is over the use of frozen sperm.
tt0103512-05|no|4|E|yes|tt0674665|A later recollection in a line.
tt0103512-06|no|4|F|yes|tt0674741|A juror's remark and a citation in a speech.
tt0103512-07|no|4|G|yes|tt0674696|Frozen embryos are only an example in a conversation.
tt0090418-01|yes|yes|A|yes|tt0825853 tt0558639 tt0558569|Mary Jo's wish for a baby by a donor, the insemination and the loss are the arc.
tt0090418-02|yes|yes|B|yes|tt0558614|The lawsuit is over a burnt sperm bank.
tt0090418-03|no|4|C|no|tt0558598|One line by Allison about Mary Jo and the sperm bank, in an episode about something else.
tt1692131-01|yes|yes|A|yes|tt1740202 tt1741325 tt1758129 tt1774817 tt1777146 tt1873846 tt1878304 tt1881521 tt2061113 tt2065285 tt2070996|The grandchild made from the dead son's frozen semen is the main plot.
tt1692131-02|no|5|B|yes|tt2070996|Tests for infertility and a pregnancy, with no technique stated.
tt3187578-01|yes|yes|A|yes|tt4156326|The victim is an IVF doctor who faked pregnancies, and that is the motive.
tt3187578-02|no|4|B|yes|tt4785380|A line of a couple who say that they tried IVF.
tt27679025-01|yes|yes|A|yes|tt27738602 tt27764261 tt27773989 tt27789285 tt28144518 tt28155157 tt28186225 tt28585740 tt28668912 tt28681195 tt28688870 tt28740844 tt28770089|The exchange of IVF embryos is the whole plot.
tt7949212-01|yes|yes|A|no|tt19397024|The plot is a surrogacy, but the couple's IVF and their gametes are spoken of, and bear on whose the child and its deafness are.
tt7949212-02|yes|yes|B|yes|tt22325992|The claimed and false sperm donation makes Jessie break into the sperm bank.
tt7949212-03|yes|yes|C|yes|tt34571017|The wife's IVF is her means to win her husband back.
tt7949212-04|no|4|D|yes|tt21089570|IVF is only something that a wife cannot afford, said in passing.
tt0137302-01|yes|yes|A|yes|tt1178816|The plot is the request that Reggie be a sperm donor.
tt9257510-01|yes|yes|A|yes|tt9443242 tt9443268 tt9443278 tt9443290|The insemination to have a donor sibling, and the bargain over the child, are the plot.
tt9257510-02|yes|yes|A|yes|tt9443580 tt9443588 tt9443598|The suit over the child so conceived is the end of the same arc.
tt0098749-01|yes|yes|A|yes|tt0522802 tt0522836 tt0522965 tt0522876|Matt's donation to his brother, and his later decision to be the father, are the arc.
tt0098749-02|yes|yes|A|no|tt0522836|A step of the same arc, the brother's death, though the donation is not named; not a story of its own.
tt0098749-03|no|4|B|yes|tt0522793|A lawyer's joke.
tt2467372-01|yes|yes|A|yes|tt4371322|The ransom is for Boyle's frozen sperm.
tt2467372-02|no|4|B|no|tt4371346 tt4371344 tt6214956|Unspecified fertility treatments told in a few lines before an adoption, after the story of the ransom has closed.
tt2467372-03|no|5|C|yes|tt10322292|Hormones for ovulation, in a mention.
tt2467372-04|no|4|D|yes|tt4371312|A joke.
tt2467372-05|no|7|E|yes|tt7469976|A joke about the insemination of cows.
tt1595859-01|yes|yes|A|yes|tt9131008|The doctor's use of his own sperm in his patients' IVF is the motive.
tt1595859-02|yes|yes|B|no|tt1748781|The plot is the sale of babies, but the buyers are the fertility doctor's patients after failed IVF, so part of it would change without the technique.
tt1595859-03|no|4|C|yes|tt3429146|Ten rounds of IVF are told in a line.
tt1595859-04|no|4|D|yes|tt9191918|A line on fertility bills.
tt0106080-01|yes|yes|A|yes|tt0657262|Fran's plan to use a sperm bank is the plot.
tt0106080-02|no|5|B|yes|tt0657279|Herbs, hormones and an ovulation kit, with no technique of the list.
tt0106080-03|no|4|C|yes|tt0657343|A joke.
tt1442437-01|yes|yes|A|yes|tt2209159|Claire's offer of an egg, called off, is the plot.
tt1442437-02|yes|yes|B|yes|tt11248096|The request to be sperm donors, the acceptance and the withdrawal are a strand of the episode.
tt1442437-03|no|4|C|yes|tt2393824|A joke in a line.
tt1442437-04|no|4|D|yes|tt3508794|A line on frozen eggs.
tt0320038-01|yes|yes|A|yes|tt0616591|The boy's search among sperm donors, and their murders, are the plot.
tt13715982-01|yes|yes|A|yes|tt13721118 tt13721716 tt13721722|Elin's secret IVF drives the arc.
tt13715982-02|yes|yes|A|no|tt13721728 tt13721730 tt13721734|The friend's eggs are Elin's next step in the same secret struggle for a child.
tt13715982-03|yes|yes|B|no|tt13721730 tt13721734 tt13721736 tt13721738|IVF with tissue typing to help Stella is the plot; its conflict is the girl's illness, though Elin's wish for a child runs into it.
tt13715982-04|yes|yes|C|no|tt13721716 tt13721730 tt13721734 tt13721738|The dispute is over the ownership of an IVF clinic, and over algorithms that pick embryos and research; the technique is what is sold.
tt13715982-05|yes|yes|D|yes|tt13721728|The case is whether the couple may have treatment, which the clinic refuses.
tt13715982-06|yes|yes|E|yes|tt13721730 tt13721738|The couple's strand is whether to use donor sperm.
tt13715982-07|yes|yes|F|no|tt13721118|Small cases of patients of the clinic in one row; Kjersti's last attempt has an egg retrieval and would not exist without the technique.
tt1733785-01|yes|yes|A|yes|tt3923726 tt4493508 tt4493516 tt4493556 tt4493562|The murders go back to a sperm donation and its secrecy.
tt1733785-02|yes|yes|A|no|tt4493508|The code on the fridge is the clue to the donor in the same arc; not a story of its own.
tt1733785-03|no|9|B|yes|not_stated|A pregnancy and an abortion with no technique.
tt0440987-01|yes|yes|A|yes|tt0864137 tt0865415 tt0873638 tt0881803 tt0888364 tt0889887 tt0891413|The children come from an artificial uterus run by people, which is a real strand of the series.
tt0440987-02|yes|yes|A|no|tt0862626|Shoko's origin, with the baby handed over, is part of the strand of the artificial uterus and its foster families; not a story of its own.
tt0440987-03|yes|yes|B|no|tt0881803 tt0879719 tt0880343|A human scientist took Tsubaki from her assimilated mother and she was kept in a container that one source calls an artificial womb; the rest of her story is supernatural.
"""
KEYS = ("story", "qualifies", "rule", "story_group", "sure", "episodes", "reason")
records = []
for line in T.strip().splitlines():
    r = dict(zip(KEYS, line.split("|"), strict=True))
    r["episodes"] = r["episodes"].split()
    records.append({k: r[k] for k in ("story", "qualifies", "rule", "story_group", "episodes", "reason", "sure")})
rows = re.findall(r"^- \*\*(tt\d+-\d+)\*\*", (HERE.parent / "part2.md").read_text(), re.M)
got = [r["story"] for r in records if "-x" not in r["story"]]
assert got == rows, set(got) ^ set(rows)
(HERE / "verdicts.json").write_text(json.dumps(records, ensure_ascii=False, indent=1) + "\n")
from collections import Counter
print(len(rows), Counter(r["qualifies"] for r in records), Counter(r["sure"] for r in records))
