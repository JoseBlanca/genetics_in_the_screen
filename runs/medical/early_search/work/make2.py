"""Scratch: writes records2.tsv (second batch of rows) and corrects some rows of records1.tsv."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
W = "https://en.wikipedia.org/wiki/"
SWEEP = "Sweep of the episode tables of English Wikipedia (wikitext) for words of the subject"
TITLES = "Search of the IMDb title table for words of the subject"
US, D, S, M, U = "United States", "drives the story", "secondary strand", "only mentioned", "unclear"
ONLY = "Known only by its title in the IMDb table; no synopsis was found."
STE = W + "List_of_St._Elsewhere_episodes"
FC = W + "List_of_Falcon_Crest_episodes"
FCN = "Borderline: the summaries read do not say how Robin becomes pregnant; a search excerpt says that she seduced Cole."
rows = [
 ("tt0020635", "Germany", "artificial insemination", D, "high", "A professor impregnates a prostitute in a laboratory with the semen of a hanged murderer and adopts the daughter, Alraune. She learns of her origin and takes revenge on him.", W + "Alraune_(1930_film)", "none", "English Wikipedia full-text search: \"artificially inseminated\" film", "First sound version of the story. Wikipedia dates it 1930; IMDb gives 1929."),
 ("tt0061675", "Japan", "artificial insemination; sperm donation", D, "high", "Shingo and Ritsuko have a son conceived by artificial insemination. The donor, Sakaguchi, was a poor medical student and is now a visitor to the house, and Ritsuko seeks to settle whose child the boy is.", "https://movie.jorudan.co.jp/film/22303/", "https://eiga.com/movie/35459/", "TMDB keyword page: artificial insemination; web search in Japanese: 炎と女 吉田喜重 1967 人工授精", "none"),
 ("tt9115554", "Indonesia; Malaysia", "surrogacy with embryo transfer", D, "high", "Jelina, whose family is short of money, is paid by a Malaysian couple to carry their embryo. After the birth she feels that the baby is her own flesh and blood.", "https://id.wikipedia.org/wiki/Bayi_Tabung_(film)", "none", "Indonesian Wikipedia full-text search: \"bayi tabung\" film", "none"),
 ("tt0080468", US, "gestation outside the body", S, "high", "In a future where pregnancy is outlawed, babies are made in the laboratory and sorted into five classes. One of the main characters is a supervisor of the hatcheries.", W + "Brave_New_World_(1980_film)", "none", "English Wikipedia full-text search: \"artificial womb\" film", "none"),
 ("tt0075931", US, "impregnation by a machine with synthetic sperm", D, "high", "A computer holds a woman prisoner, makes spermatozoa from her cells and impregnates her so that it can have a child.", W + "Demon_Seed", "none", "TMDB keyword page: forced impregnation", "Borderline: insemination by a machine, not a medical treatment."),
 ("tt0056758", US, "artificial insemination", S, "high", "Audrey believes that her husband Steve is sterile and has herself inseminated without telling him. She becomes pregnant and loses the baby in a car accident.", W + "Steve_Hardy_(General_Hospital) " + W + "Audrey_Hardy", "none", "English Wikipedia full-text search: \"artificial insemination\" soap opera character", "Daily serial. The story falls between the marriage of the couple in 1965 and March 1968. The record is for the series."),
 ("tt0645279", US, "infertility treatment", D, "medium", "A childless young Greek Orthodox couple seek treatment for infertility.", W + "List_of_Medic_episodes", "none", SWEEP, "The summary does not name the treatment."),
 ("tt0707973", US, "in vitro fertilisation; sperm donation", S, "medium", "Terri Valere has in vitro fertilisation, and Dr Fiscus makes a donation.", STE, "none", "English Wikipedia full-text search: \"artificially inseminated\" in episode lists", "The summary does not say that Fiscus's donation is of sperm; a later episode (Rites of Passage) does. Dated by the air date, 6 November 1985."),
 ("tt0707919", US, "surrogacy", S, "medium", "The Valeres interview a woman who may be their surrogate.", STE, "none", "English Wikipedia full-text search: \"artificially inseminated\" in episode lists", "Episode of 22 January 1986, the one before Family Feud. Its title was taken from the IMDb numbering."),
 ("tt0707965", US, "artificial insemination; sperm donation", S, "high", "A woman who was inseminated with Dr Fiscus's sperm gives birth.", STE, "none", "English Wikipedia full-text search: \"artificially inseminated\" in episode lists", "none"),
 ("tt0576045", US, "surrogacy", S, "medium", "Cole and Melissa consider hiring a surrogate mother. Melissa's cousin Robin arrives and sets her sights on Cole.", FC, "none", SWEEP, FCN),
 ("tt0575949", US, "surrogacy", S, "medium", "Robin sees Melissa's search for a surrogate mother as a way to get closer to Cole.", FC, "none", SWEEP, FCN),
 ("tt0575883", US, "surrogacy", S, "medium", "Cole tells Melissa that her surrogate mother plan has worked, because Robin is pregnant.", FC, "https://www.thetvdb.com/series/falcon-crest/seasons/all", SWEEP, FCN),
 ("tt0502135", US, "artificial insemination", S, "high", "Sandra wants a child, finds no suitable husband and decides to be artificially inseminated. Her friends argue against it, and after seeing a neighbour go into labour she changes her mind.", W + "List_of_227_episodes", "none", SWEEP, "none"),
 ("tt0660681", US, "sperm bank", S, "medium", "Dan is morose because a sperm bank has rejected him as a donor.", W + "List_of_Night_Court_episodes", "none", SWEEP, "none"),
 ("tt0653727", US, "in vitro fertilisation; sperm donation", D, "high", "Murphy wants a child after visiting a pregnant friend. She considers in vitro fertilisation and talks her colleague Frank into being the donor, and when that does not work out they consider a physical union.", W + "List_of_Murphy_Brown_episodes", "none", SWEEP, "none"),
 ("tt0624142", US, "fertility doctor", S, "medium", "Stuart accuses Ann of avoiding the fertility doctor.", W + "List_of_L.A._Law_episodes", "none", SWEEP, "none"),
 ("tt0624115", US, "fertility treatment", S, "medium", "Stuart takes prescribed drugs to increase his fertility.", W + "L.A._Law_season_3", "none", "TMDB and episode guide search: fertility; " + SWEEP, "Borderline: treatment with drugs, no assisted conception stated."),
 ("tt0577794", US, "surrogacy", D, "medium", "Yolanda Morales is carrying a child as a surrogate mother and comes to the island to look into the future. It is one of the two stories of the episode.", "https://thetvdb.com/series/fantasy-island/episodes/255393", "none", TITLES, "The summary does not say how the pregnancy was achieved."),
 ("tt15560438", "Canada", "test-tube baby", M, "low", "In one sketch a couple decide to tell their child that he was a test-tube baby.", W + "List_of_Bizarre_episodes", "none", SWEEP, "Sketch comedy. The id assumes that IMDb and Wikipedia number the episodes of season 2 in the same way, which was not checked."),
 ("tt0158772", "Japan", "test-tube baby", S, "medium", "Masato learns that he was a test-tube baby genetically linked to the robot Zeorymer. The embryo had been handed to the Japanese government fifteen years before by the scientist behind the robots.", W + "Hades_Project_Zeorymer", "none", SWEEP, "Animated video series, 1988-1990. The reveal is in the second part, of June 1989. Borderline: science fiction close to cloning."),
 ("tt0102800", US, "test-tube baby", S, "medium", "Athena, one of the robot fighters, is a test-tube baby made from the genes of famous fighters of the past, and the professor who created these children is a character.", "https://ja.wikipedia.org/wiki/ロボ・ジョックス " + W + "Robot_Jox", "none", "Japanese Wikipedia full-text search: 試験管ベビー", "IMDb dates it 1989, Wikipedia 1990: it may fall outside the period."),
 ("tt0088083", "Poland", "reproduction without men", S, "medium", "Two men wake from hibernation in 2044 in a society of women that reproduces by parthenogenesis.", W + "Sexmission", "none", "Wikipedia full-text search in Polish", "Borderline: parthenogenesis, and the page read names no medical procedure."),
 ("tt0551234", "Spain", "artificial insemination", D, "high", "Luisa and Manolo's marriage is in crisis, and his father suggests that they have a child. Manolo is sterile because he had mumps, so they turn to artificial insemination.", "https://ca.wikipedia.org/wiki/Cuentos_imposibles", "none", "Catalan Wikipedia full-text search: \"inseminació artificial\" pel·lícula", "none"),
 ("tt0186435", "Philippines", "surrogacy", D, "medium", "Pregnancy could be fatal to Fina, so her husband Rodel hires a surrogate, Ditas, and becomes attracted to her.", W + "Palimos_ng_Pag-ibig_(film)", "none", "TMDB keyword page: surrogate mother", "Borderline: the page read does not say how the pregnancy is achieved. The page says that the story is based on The Baby Maker."),
 ("tt0072899", "France; Belgium", "surrogacy", D, "medium", "A rich businessman and his wife cannot have children. On their doctor's advice they turn to a surrogate mother, who makes him doubt his love for his wife.", "https://www.allocine.fr/film/fichefilm_gen_cfilm=204541.html", "none", TITLES + "; web search in French: La donneuse 1976", "Borderline: the synopsis does not say how the pregnancy is achieved. The countries come from a search excerpt of the same page."),
 ("tt0767209", "United Kingdom", "surrogacy or adoption, not stated", U, "low", "Three women, Rose from Devon, Christina from Stuttgart and the wealthy Fiona Dunkerley, are linked by a baby broker.", "https://www.themoviedb.org/keyword/11829-infertility", "none", "TMDB keyword page: infertility", "Whether any medical technique is involved is unknown."),
 ("tt9276186", "Brazil", "test-tube baby", U, "low", "unknown", "https://pt.wikipedia.org/wiki/O_Bem-Amado_(série)", "none", "Portuguese Wikipedia full-text search: \"bebê de proveta\"", "Known only by its title in the Wikipedia list, O bebê de proveta (3 November 1982)."),
 ("tt8123922", "West Germany", "artificial insemination", U, "low", "unknown", "none", "none", TITLES, ONLY + " Whether the programme is fiction was not checked."),
 ("tt8131902", "West Germany", "surrogacy", U, "low", "unknown", "none", "none", TITLES, ONLY + " Whether the programme is fiction was not checked."),
 ("tt38629138", "France", "surrogacy", U, "low", "unknown", "none", "none", TITLES, ONLY + " The title plays on mère porteuse (surrogate mother)."),
 ("tt33343052", "Turkey", "in vitro fertilisation", U, "low", "unknown", "none", "https://pro.imdb.com/title/tt33343052", TITLES, ONLY + " Tüp bebek means test-tube baby."),
 ("tt11465564", "unknown", "surrogacy", U, "low", "unknown", "none", "none", TITLES, ONLY),
 ("tt0085731", "unknown", "artificial insemination", U, "low", "unknown", "none", "none", TITLES, ONLY),
 ("tt0344892", "France", "sperm bank", U, "low", "unknown", "none", "none", TITLES, ONLY + " Pornographic short according to its IMDb genre. The country is inferred from the title."),
 ("tt1534953", US, "surrogacy", U, "low", "Nixon becomes a surrogate mother to make money, according to the title.", "none", "none", TITLES, ONLY),
 ("tt0947398", "United Kingdom", "sperm donation", U, "low", "unknown", "none", "none", TITLES, ONLY + " The title speaks of a batch mix donor."),
]
bad = [r[0] for r in rows if len(r) != 10]
assert not bad, bad
(HERE / "records2.tsv").write_text("".join("\t".join(r) + "\n" for r in rows), encoding="utf-8")

old = [line.split("\t") for line in (HERE / "records1.tsv").read_text(encoding="utf-8").splitlines() if line.strip()]
FR8 = "https://fr.wikipedia.org/wiki/Saison_8_de_Dynastie_(1981) " + W + "Dynasty_(1981_TV_series)_season_8"
fixes = dict(
 tt0052765=dict([(5, "A biologist standing for president of Europe campaigns for compulsory artificial insemination. A farmer's daughter who applies to be a test subject for his project is hired as his chambermaid, and the two go off together during a picnic.")]),
 tt0094696=dict([(5, "Dramatisation of the Baby M case: Bill and Betsy Stern ask Mary Beth Whitehead to bear a child for them. She refuses to give the baby up and goes on the run, and the case goes to court."), (6, "https://www.tvguide.com/movies/baby-m/2000279321/"), (9, "The insemination is stated only in a search excerpt.")]),
 tt0397015=dict([(1, "United Kingdom"), (5, "One sister acts as surrogate for the other, conceives naturally with her brother-in-law and falls in love with him."), (6, "https://criticsir.com/media/tv/327985"), (7, "https://imdb.com/title/tt0397015 https://www.allmovie.com/movie/to-have-and-to-hold-v270557"), (9, "Borderline: the synopsis says that the child is conceived naturally. The country (London Weekend Television) comes from a search excerpt of AllMovie.")]),
 tt0567565=dict([(4, "high"), (5, "Dana cannot have children. She thinks of adoption and then takes hope from what she learns about surrogate mothers."), (6, FR8), (7, "none"), (9, "The story goes on in later episodes of the season (The Primary, The Testing, The Setup).")]),
 tt0567566=dict([(4, "high"), (5, "Dana sees a lawyer about surrogacy. Adam is against it until he meets the surrogate, Karen Atkinson."), (6, FR8), (7, "none"), (9, "The story goes on in later episodes of the season (The Primary, The Testing, The Setup).")]),
 tt0361532=dict([(5, "Renu cannot conceive again after a miscarriage and advises her husband Anil to hire a prostitute, Chanda, to bear a child. Chanda keeps the baby after the birth."), (6, W + "Doosri_Dulhan https://scroll.in/reel/815397/expect-the-unexpected-the-surrogacy-debate-as-seen-by-bollywood"), (4, "low"), (9, "Borderline: no page read says that the pregnancy is achieved by medical means.")]),
 tt0057741=dict([(5, "Glenda Banks cannot conceive and wants a test-tube baby in spite of the doubts of her family. She has the treatment in 1983 and a baby is born."), (6, W + "Crossroads_(British_TV_series) https://crossroadsmotel60s70s80s.blogspot.com/2010/06/1983-controversy-over-glendas-test-tube.html")]),
)
seen = set()
for r in old:
    if r[0] in fixes:
        seen.add(r[0])
        for i, v in fixes[r[0]].items():
            r[i] = v
assert seen == set(fixes), set(fixes) - seen
(HERE / "records1.tsv").write_text("".join("\t".join(r) + "\n" for r in old), encoding="utf-8")
print(len(rows), "new rows;", len(seen), "corrected")
