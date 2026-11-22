"""Build texts_patch.json and evaluation.json for agents/new_titles_nn/t1."""

import json
from pathlib import Path

HERE = Path(__file__).parent

W = "https://en.wikipedia.org/wiki/"

SRC = {
    "tt4702826": [W + "Birthmarked_%28film%29", "https://pt.wikipedia.org/wiki/Birthmarked"],
    "tt0048977": [W + "The_Bad_Seed_%281956_film%29",
                  "https://es.wikipedia.org/wiki/La_mala_semilla_%28pel%C3%ADcula_de_1956%29",
                  "https://de.wikipedia.org/wiki/B%C3%B6se_Saat"],
    "tt0088766": [W + "The_Bad_Seed_%281985_film%29"],
    "tt0087365": [W + "Greystoke%3A_The_Legend_of_Tarzan%2C_Lord_of_the_Apes",
                  "https://es.wikipedia.org/wiki/Greystoke%2C_la_leyenda_de_Tarz%C3%A1n%2C_el_rey_de_los_monos",
                  "https://fr.wikipedia.org/wiki/Greystoke%2C_la_l%C3%A9gende_de_Tarzan"],
    "tt0094739": [W + "Big_Business_%281988_film%29", "https://es.wikipedia.org/wiki/Big_Business",
                  "https://de.wikipedia.org/wiki/Zwei_mal_Zwei"],
    "tt0064285": [W + "The_Wild_Child", "https://es.wikipedia.org/wiki/El_peque%C3%B1o_salvaje",
                  "https://de.wikipedia.org/wiki/Der_Wolfsjunge"],
    "tt3077818": [W + "Fonzy", "https://fr.wikipedia.org/wiki/Fonzy"],
    "tt0107478": [W + "Made_in_America_%281993_film%29",
                  "https://es.wikipedia.org/wiki/Made_in_America_%28pel%C3%ADcula%29",
                  "https://fr.wikipedia.org/wiki/Made_in_America_%28film%2C_1993%29"],
    "tt0842926": [W + "The_Kids_Are_All_Right_%28film%29", "https://es.wikipedia.org/wiki/The_Kids_Are_All_Right",
                  "https://de.wikipedia.org/wiki/The_Kids_Are_All_Right"],
    "tt0116324": [W + "Flirting_with_Disaster_%28film%29", "https://es.wikipedia.org/wiki/Flirting_with_Disaster",
                  "https://fr.wikipedia.org/wiki/Flirter_avec_les_embrouilles"],
    "tt0113691": [W + "Losing_Isaiah", "https://de.wikipedia.org/wiki/Die_andere_Mutter"],
    "tt0103017": [W + "Switched_at_Birth_%281991_film%29", "https://it.wikipedia.org/wiki/Il_destino_nella_culla"],
    "tt2326574": [W + "The_Identical", "https://es.wikipedia.org/wiki/The_Identical",
                  "https://www.inquirer.com/philly/entertainment/movies/20140905_He_ain_t_nothing_but_a_twin_bro.html"],
    "tt1242460": [W + "We_Need_to_Talk_About_Kevin_%28film%29", "https://es.wikipedia.org/wiki/Tenemos_que_hablar_de_Kevin"],
    "tt3896198": [W + "Guardians_of_the_Galaxy_Vol._2", "https://es.wikipedia.org/wiki/Guardianes_de_la_Galaxia_vol._2",
                  "https://marvel.fandom.com/wiki/Guardians_of_the_Galaxy_Vol._2_(film)",
                  "https://www.filmink.com.au/?p=40289"],
    "tt0780571": [W + "Mr._Brooks", "https://es.wikipedia.org/wiki/Mr._Brooks", "https://fr.wikipedia.org/wiki/Mr._Brooks"],
    "tt0029957": [W + "La_B%C3%AAte_Humaine_%28film%29", "https://es.wikipedia.org/wiki/La_bestia_humana_%28pel%C3%ADcula_de_1938%29",
                  "https://it.wikipedia.org/wiki/L%27angelo_del_male_%28film_1938%29"],
    "tt0002241": ["https://it.wikipedia.org/wiki/Heredity_%28film_1912%29", "https://www.tvguide.com/movies/heredity/2000062120/"],
    "tt0061135": [W + "The_Ugly_Dachshund", "https://fr.wikipedia.org/wiki/Quatre_Bassets_pour_un_danois"],
    "tt1001526": [W + "Megamind", "https://it.wikipedia.org/wiki/Megamind", "https://dreamworks.fandom.com/wiki/Megamind_(film)"],
    "tt2304589": [W + "Defending_Jacob_(miniseries)",
                  "https://www.psychologicalscience.org/news/apples-new-tv-show-reconsiders-the-murder-gene-heres-what-the-science-says.html"],
    "tt0708779": [W + "Suddenly_Human", "https://pt.wikipedia.org/wiki/Suddenly_Human",
                  "https://memory-alpha.fandom.com/wiki/Suddenly_Human_(episode)"],
    "tt0708514": [W + "Cardassians_%28Star_Trek%3A_Deep_Space_Nine_episode%29",
                  "https://memory-alpha.fandom.com/wiki/Cardassians_(episode)"],
    "tt0708611": [W + "The_Abandoned_%28Star_Trek%3A_Deep_Space_Nine%29", "https://de.wikipedia.org/wiki/Der_Ausgesetzte",
                  "https://memory-alpha.fandom.com/wiki/The_Abandoned_(episode)"],
    "tt0779668": [W + "Lisa_the_Simpson", "https://simpsons.fandom.com/wiki/Lisa_the_Simpson"],
    "tt5902028": [W + "Law_%26_Order:_Special_Victims_Unit_season_18",
                  "https://www.refinery29.com/en-us/2017/03/146815/law-and-order-svu-rape-gene"],
    "tt0629670": [W + "Law_%26_Order:_Special_Victims_Unit_season_6"],
    "tt0629187": [W + "Law_%26_Order_season_4"],
    "tt1376282": [W + "Law_%26_Order:_UK_series_1", W + "List_of_Law_%26_Order:_UK_episodes"],
}

TEXTS = {}
from texts import TEXTS  # noqa: E402,F811
from evals import EVALS  # noqa: E402


def text(t, src):
    return {"text": " ".join(t.split()), "origin": "ai", "reviewed": "no", "sources": src}


def main():
    ids = [d["id"] for d in json.loads((HERE / "input.json").read_text())]
    patch, ev = {}, {}
    for i in ids:
        plot, gen = TEXTS[i]
        src = SRC[i]
        patch[i] = {"plot.en": text(plot, src), "genetics_summary.en": text(gen, src)}
        e = dict(EVALS[i])
        e["sources"] = src
        ev[i] = e
        for name, t in (("plot", plot), ("gen", gen)):
            n = len(t.split())
            lo, hi = (80, 150) if name == "plot" else (80, 180)
            if not lo <= n <= hi:
                print(f"{i} {name}: {n} words")
    (HERE / "texts_patch.json").write_text(json.dumps(patch, ensure_ascii=False, indent=1))
    (HERE / "evaluation.json").write_text(json.dumps(ev, ensure_ascii=False, indent=1))
    print(len(patch), "entries")


if __name__ == "__main__":
    main()
