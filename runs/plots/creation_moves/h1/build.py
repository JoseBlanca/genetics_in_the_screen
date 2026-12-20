"""Build marks.json for group h1 from the earlier readings plus this re-reading's changes."""

import json
from pathlib import Path

ROOT = Path("/Users/jose/analyses/film_and_genetics")
HERE = ROOT / "runs/plots/creation_moves/h1"
NINE = [
    "warning_ignored", "creation_loose", "creation_harms", "turns_on_maker", "creation_used",
    "creation_rejected", "maker_falls", "creation_dies", "creation_free",
]

CREATIONS = {
    "tt8589698": [
        {"who": "Superfly and his mutant gang", "kind": "on_purpose", "maker": "Baxter Stockman"},
        {"who": "the four Turtles and Splinter", "kind": "accidental",
         "maker": "Baxter Stockman, whose mutagen spilled into the sewer when Cynthia Utrom's TCRI strike force raided his lab"},
        {"who": "Superfly as the giant kaiju", "kind": "accidental",
         "maker": "the Turtles, Splinter and the gang, who pushed Superfly into his own machine and spilled the ooze"},
    ],
    "tt0050723": [
        {"who": "the giant wasps", "kind": "accidental",
         "maker": "Dr Quent Brady and Dan Morgan, whose space programme sent them up in the rocket"},
        {"who": "the baby spider crab twice its mother's size", "kind": "inherited",
         "maker": "Brady's programme, which exposed its mother to cosmic rays"},
    ],
    "tt17079354": [
        {"who": "T'Illups (and Tuvix in the backstory)", "kind": "accidental",
         "maker": "Lars Lundy, who beamed T'Ana and Billups with the orchid petal on the pad (Voyager's transporter crew for Tuvix)"},
        {"who": "Frigleeman, Shabarnes, Chondus and the other hybrids", "kind": "on_purpose", "maker": "T'Illups"},
    ],
    "tt14169960": [
        {"who": "Lee Jin-su", "kind": "on_purpose", "maker": "his father Lee Byeong-chan"},
        {"who": "the infected hamster in the science lab", "kind": "on_purpose", "maker": "Lee Byeong-chan"},
        {"who": "the bitten zombies and half-zombies (Hyeon-ju, Jin-su's mother, Nam-ra, Gwi-nam, Eun-ji and others)",
         "kind": "accidental", "maker": "Lee Byeong-chan, whose Jonas virus spread from his son and his lab hamster"},
    ],
    "tt2122656": [
        {"who": "Inori Yuzuriha", "kind": "on_purpose",
         "maker": "Keido and Da'ath (one source says GHQ)"},
        {"who": "Shu Ouma", "kind": "accidental",
         "maker": "Inori and Funeral Parlor under Gai, who stole GHQ's Void Genome and put the vial in Shu's hands; it shattered on him in a GHQ attack"},
    ],
    "tt6045840": [
        {"who": "the Freeland metahumans", "kind": "on_purpose",
         "maker": "the A.S.A. (Helga Jace and its programme), through the tainted vaccine trials"},
        {"who": "Tobias and Gravedigger, boosted", "kind": "on_purpose", "maker": "Lynn Stewart; the Markovians"},
        {"who": "Anissa and Jennifer Pierce", "kind": "inherited",
         "maker": "the A.S.A., whose tainted vaccine made their father Jefferson a meta"},
    ],
    "tt0204993": [
        {"who": "the X5s and other Manticore transgenics", "kind": "on_purpose", "maker": "Manticore (Lydecker, Dr Vertes)"},
        {"who": "Jude", "kind": "on_purpose", "maker": "Dr Tanaka"},
        {"who": "Jace's baby", "kind": "inherited", "maker": "Manticore, which engineered its mother Jace"},
    ],
    "tt0374455": [
        {"who": "the test subjects among Teyla's ancestors", "kind": "on_purpose", "maker": "a lone Wraith scientist"},
        {"who": "Teyla Emmagan", "kind": "inherited",
         "maker": "the Wraith scientist, who gave her ancestors Wraith DNA"},
    ],
    "tt7086706": [
        {"who": "Bella and the other altered bull sharks", "kind": "on_purpose", "maker": "Carl Durant"},
        {"who": "Bella's pups", "kind": "inherited", "maker": "Carl Durant, who altered their mother Bella"},
    ],
}

# This re-reading's changes and re-written reasons: (mark, why).
EDITS = {
    "tt8589698": {
        "turns_on_maker": ("unsure",
            "The Turtles, accidental creations of Stockman, fight his own creation and 'son' Superfly, and the gang Stockman made "
            "turns on Superfly, but no creation attacks Stockman himself, who died before: \"together they turn on Superfly\" "
            "(works/sources/tt8589698/fandom_1.txt)."),
        "creation_dies": ("no",
            "No mutant dies; Superfly is turned back into ordinary animals and held by Utrom."),
    },
    "tt0050723": {
        "turns_on_maker": ("yes",
            "The wasps, changed by the radiation of Brady and Morgan's rocket test, pursue the two scientists and their party: "
            "\"Lorna and the men are pursued by one of the wasps\" (works/sources/tt0050723/wikipedia_en.txt)."),
        "creation_used": ("yes",
            "The baby spider crab, born twice its mother's size after she was exposed in Brady's programme, is kept in the lab "
            "as a specimen: \"Now here, there's mama, spider crab. On the left, we have baby.\" (works/dossiers/tt0050723.md)."),
        "maker_falls": ("no", "Brady and Morgan, whose rocket test changed the wasps, survive and nothing is taken from them."),
    },
    "tt17079354": {
        "turns_on_maker": ("yes",
            "T'Illups, made when Lundy beamed T'Ana and Billups, has the bartender merged with Lundy himself and takes the "
            "crew hostage: \"They take the bartender to Tuvix him with Lundy\" (works/sources/tt17079354/fandom_1.txt)."),
    },
    "tt14169960": {
        "creation_loose": ("yes",
            "Hyeon-ju, infected by the lab hamster and locked in the lab by Byeong-chan, escapes and bites the nurse: \"She "
            "escapes the next day, though now infected and delirious\" (works/sources/tt14169960/enrich_1.txt)."),
        "creation_harms": ("yes",
            "Jin-su, turned, bites his mother, and the infected spread through the school and city: \"Jin-su turned into a "
            "zombie and infected his mother as well\" (works/sources/tt14169960/enrich_1.txt)."),
        "turns_on_maker": ("yes",
            "Jin-su bites the maker's wife, and the infected horde bites Byeong-chan himself: \"Byeong-chan, who is bitten, "
            "informs Jae-ik that his research on a cure is on his laptop\" (works/sources/tt14169960/enrich_1.txt)."),
        "creation_dies": ("yes",
            "The bombing wipes out thousands of the infected, and Nam-ra kills the turned Woo-jin: \"The bombs are dropped, "
            "wiping out thousands of zombies\" (works/sources/tt14169960/enrich_1.txt)."),
        "warning_ignored": ("no", "No one warns or objects about Byeong-chan's work before it goes ahead in the texts read."),
        "maker_falls": ("yes",
            "Byeong-chan is bitten and sacrifices himself to the horde: \"He sacrifices himself to the horde\" "
            "(works/sources/tt14169960/enrich_1.txt)."),
    },
    "tt2122656": {
        "creation_used": ("yes",
            "Shu is held at GHQ Isolation Facility Four, Gai takes Inori's blood, and Keido binds Inori for the ritual: "
            "\"Shu is apprehended by Segai in front of his classmates and is taken to GHQ Isolation Facility Four\" "
            "(works/sources/tt2122656/enrich_1.txt, E4)."),
        "creation_loose": ("yes",
            "Inori breaks into the facility to free Shu (E4), and Shu frees the bound Inori from Keido (E12): \"Inori, ignoring "
            "orders, has broken in to rescue Shu herself\" (works/dossiers/episodes/tt2173247.md)."),
        "creation_harms": ("yes",
            "Shu, changed by the Void Genome, kills the infected boy Jun with Yahiro's Void, at Jun's own plea: \"he is "
            "horrified when Shu admits to having killed Jun\" (works/sources/tt2122656/enrich_1.txt, E9)."),
        "turns_on_maker": ("unsure",
            "Who changed Shu is doubtful: if Funeral Parlor, Shu has to stab through its leader Gai, who dies; if GHQ, whose "
            "weapon it was, he fights GHQ throughout: \"Shu has to stab through Gai with Inori's Void\" "
            "(works/dossiers/episodes/tt2173241.md); Inori's maker is also given as GHQ by one source."),
        "maker_falls": ("unsure",
            "Gai, who had Inori steal the Void Genome and Shu carry it, dies at the end of Part 1, but whether he is Shu's "
            "maker is doubtful, and Inori's maker Keido is only knocked out: \"Gai holds Mana and they vanish together\" "
            "(works/dossiers/episodes/tt2173241.md)."),
        "creation_rejected": ("no",
            "GHQ hunts Inori for the theft of the Void Genome and Segai arrests Shu for his ties to Funeral Parlor, not for "
            "what they are."),
        "creation_dies": ("no", "Neither Inori nor Shu dies in Part 1; the destroyed pod held the soul of Mana, who was not made."),
    },
}


def load(path: str) -> list[dict]:
    return json.loads((ROOT / path).read_text())


def find(entries: list[dict], imdb_id: str, story: str) -> dict:
    for e in entries:
        if e["imdb_id"] == imdb_id and e.get("story", story) == story:
            return e
    raise KeyError((imdb_id, story))


def main() -> None:
    stories = [s for s in load("runs/plots/creation_moves/stories.json") if s["group"] == "h1"]
    out = []
    for s in stories:
        first = find(load(s["first_marks"]), s["imdb_id"], s["story"])["moves"]
        layer: dict = {}
        if s["accidental_or_inherited_layer"] != "none":
            layer = find(load(s["accidental_or_inherited_layer"]), s["imdb_id"], s["story"]).get("moves", {})
        moves = {}
        for m in NINE:
            if m in EDITS.get(s["imdb_id"], {}):
                mark, why = EDITS[s["imdb_id"]][m]
            elif m in layer:
                mark, why = layer[m]["mark"], layer[m]["why"]
            else:
                mark, why = first[m]["mark"], first[m]["why"]
            moves[m] = {"mark": mark, "why": why}
        out.append({
            "imdb_id": s["imdb_id"], "title": s["title"], "story": s["story"],
            "creations": CREATIONS[s["imdb_id"]], "moves": moves, "order": ORDERS.get(s["imdb_id"], s["current_order"]),
        })
    (HERE / "marks.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")


ORDERS = {
    "tt8589698": ["being_made", "being_altered", "project_destroyed", "maker_falls", "creation_loose",
                  "creation_rejected", "origin_learnt", "creation_used", "creation_harms", "cure_sought", "creation_free"],
    "tt0050723": ["creation_used", "creation_loose", "creation_harms", "turns_on_maker", "creation_dies"],
    "tt17079354": ["creation_rejected", "creation_dies", "truth_out", "creation_harms", "being_altered", "being_made",
                   "turns_on_maker", "germ_loose", "maker_falls", "creation_used", "cure_sought"],
    "tt14169960": ["germ_made", "being_altered", "for_loved_one", "creation_harms", "turns_on_maker", "germ_loose",
                   "creation_used", "creation_loose", "cure_sought", "truth_out", "maker_falls", "creation_rejected",
                   "creation_dies", "creation_free"],
    "tt2122656": ["germ_loose", "being_made", "creation_used", "creation_loose", "cure_sought", "creation_harms", "truth_out",
                  "origin_learnt", "breeding_plan", "project_destroyed", "creation_free"],
}

if __name__ == "__main__":
    main()
