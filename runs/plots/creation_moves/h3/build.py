"""Build marks.json for group h3 of the creation-moves re-reading."""

import json
from pathlib import Path

HERE = Path(__file__).parent
NINE = ["warning_ignored", "creation_loose", "creation_harms", "turns_on_maker", "creation_used",
        "creation_rejected", "maker_falls", "creation_dies", "creation_free"]


def m(mark, why):
    return {"mark": mark, "why": why}


GZ = "works/sources/tt0101962/wikipedia_en.txt"
GZD = "works/sources/tt0101962/dialogue/opus_en.txt"
TAO = "works/sources/tt0855631/dialogue/opus_en.txt"
TAOE = "works/dossiers/episodes/tt0855631.md"
AW = "cache/opus/texts/tt1920846.txt.gz"
RE = "works/sources/tt1174954/wikipedia_en.txt"
AF = "works/sources/tt11125620/wikipedia_en.txt"
AFD = "works/sources/tt11125620/dialogue/opus_en.txt"
EP = "works/dossiers/episodes/"

stories = [
    {
        "imdb_id": "tt0101962", "title": "Godzilla vs. King Ghidorah", "story": "not_applicable",
        "creations": [
            {"who": "the three Dorats", "kind": "on_purpose", "maker": "the Futurians"},
            {"who": "King Ghidorah", "kind": "on_purpose", "maker": "the Futurians, who left the Dorats on Lagos to be irradiated by the US bomb tests"},
            {"who": "Mecha-King Ghidorah", "kind": "on_purpose", "maker": "Emmy Kano and M-11"},
            {"who": "Godzilla", "kind": "accidental", "maker": "the Futurians, who teleported the dinosaur into the Bering Sea where a sunken Soviet nuclear submarine mutated it; then enlarged by Shindo's nuclear submarine"},
        ],
        "moves": {
            "warning_ignored": m("yes", "An official objects to Shindo's plan to irradiate the dinosaur, and Shindo's nuclear submarine goes all the same; Godzilla absorbs its radiation and grows: \"How dare we use nuclear weapons just to create another Godzilla?\" / \"he absorbed all of the submarine's energy\" (" + GZD + ")."),
            "creation_loose": m("yes", "The Futurians release Ghidorah on Japan: \"unleashing King Ghidorah onto the nation\" (" + GZ + ")."),
            "creation_harms": m("yes", "Ghidorah is used to \"subjugate Japan\", and Godzilla goes \"rampaging from Sapporo to Tokyo, where he kills Shindo\" (" + GZ + ")."),
            "turns_on_maker": m("yes", "Godzilla, mutated because the Futurians teleported the dinosaur into the Bering Sea, destroys their ship and kills them, and later kills Shindo, whose submarine's radiation enlarged him: \"Godzilla destroys MOTHER, killing Wilson and Grenchiko\" (" + GZ + ")."),
            "creation_used": m("yes", "Ghidorah is controlled as a weapon: \"The real issue was to see if we could control it, like we control the dorats.\" (" + GZD + ")"),
            "creation_rejected": m("no", "Ghidorah and Godzilla are attacked only after they have caused destruction."),
            "maker_falls": m("yes", "The Futurians who made the Dorats and Ghidorah die: \"Godzilla destroys MOTHER, killing Wilson and Grenchiko.\" (" + GZ + ")"),
            "creation_dies": m("yes", "Mecha-King Ghidorah is destroyed and Godzilla wakes \"over Ghidorah's remains\" (" + GZ + ")."),
            "creation_free": m("yes", "Godzilla, an accidental creation, ends alive and free: \"a still living Godzilla regains consciousness\" (" + GZ + ")."),
        },
        "order": ["being_made", "being_altered", "creation_loose", "creation_used", "creation_harms", "truth_out",
                  "warning_ignored", "turns_on_maker", "project_destroyed", "maker_falls", "creation_dies", "creation_free"],
    },
    {
        "imdb_id": "tt0374455", "title": "Stargate Atlantis", "story": "Tao of Rodney",
        "creations": [
            {"who": "Rodney McKay", "kind": "accidental", "maker": "McKay himself, who powered up the Ancient device"},
            {"who": "the Ancients who used the device in the past", "kind": "on_purpose", "maker": "the Ancients who built and used the device on themselves"},
        ],
        "moves": {
            "warning_ignored": m("no", "Beckett's caution is about letting McKay out, and Weir forbids further use of the device; no warning is overridden."),
            "creation_loose": m("no", "McKay is cleared for duty, not escaping or released."),
            "creation_harms": m("no", "McKay harms no one; he heals Zelenka and Ronon."),
            "turns_on_maker": m("no", "McKay changed himself by accident and harms no one; the Ancients are long gone."),
            "creation_used": m("unsure", "McKay is tested and watched, at his own request, but not exploited: \"Bloodwork, MRI's, X-Rays, the lot.\" (" + TAO + ")"),
            "creation_rejected": m("no", "He is never hunted or cast out."),
            "maker_falls": m("no", "McKay, whose own act changed him, is restored; no other maker acts in the story."),
            "creation_dies": m("yes", "The earlier subjects of the device, told as backstory, mostly died: \"all the Ancients that experimented with that device, they either... ascended or died. Most of them the latter\" (" + TAO + ")."),
            "creation_free": m("yes", "The changed McKay is accepted by his friends and ends restored and among them: \"Weir telling him they all love him\" (" + TAOE + ")."),
        },
        "order": ["creation_dies", "origin_learnt", "cure_sought", "creation_free", "project_destroyed"],
    },
    {
        "imdb_id": "tt1920846", "title": "Another World", "story": "not_applicable",
        "creations": [
            {"who": "the infected (most of humanity)", "kind": "accidental", "maker": "the man who devised the biological weapons experiment, and the programme behind it"},
        ],
        "moves": {
            "warning_ignored": m("unsure", "His superiors would not have approved and he forged signatures to push the experiment through, an overcome objection rather than an explicit warning: \"The head hunches never would have approved it if someone like me hadn't been pulling the strings.\" (" + AW + ")"),
            "creation_loose": m("no", "What got out was the germ; the infected are not shown escaping or being released."),
            "creation_harms": m("yes", "The infected attack and kill the healthy: \"The infected are getting more and more violent and aggressive. If we stop dictating the time and place, they're gonna kill us all.\" (" + AW + ")"),
            "turns_on_maker": m("no", "The man who devised the experiment says the infected spared him: \"The infected didn't attack me. I contracted it, too.\" (" + AW + ")"),
            "creation_used": m("no", "He only hoped to find research subjects at the hospital; no infected person is held or tested."),
            "creation_rejected": m("unsure", "The survivors hunt the infected with traps, but only because the infected attack; the Colonel's hunting of \"freaks\" may predate the infection: \"Then there lure infected and we butcher them.\" / \"Part of my job was to hunt down freaks like him.\" (" + AW + ")"),
            "maker_falls": m("yes", "The man who devised the experiment is infected and dying: \"I contracted it, too.\" / \"I'm dead.\" (" + AW + ")"),
            "creation_dies": m("yes", "The infected man from the hospital is killed, and the infected are butchered in the kill zones: \"It doesn't matter, he's dead.\" (" + AW + ")"),
            "creation_free": m("no", "No infected being is freed or accepted; the survivors only flee to the desert."),
        },
        "order": ["germ_made", "germ_loose", "creation_harms", "cure_sought", "creation_dies", "truth_out", "maker_falls"],
    },
    {
        "imdb_id": "tt1174954", "title": "Resident Evil: Degeneration", "story": "not_applicable",
        "creations": [
            {"who": "the first infected loosed in the airport in the staged outbreak", "kind": "on_purpose", "maker": "Frederic Downing"},
            {"who": "the airport victims bitten into zombies, Greg among them", "kind": "accidental", "maker": "Frederic Downing, whose staged T-virus outbreak spread to them"},
            {"who": "the mutated Curtis Miller", "kind": "on_purpose", "maker": "Curtis Miller himself, manipulated by Downing"},
        ],
        "moves": {
            "warning_ignored": m("yes", "Curtis and TerraSave long opposed WilPharma's research, yet Downing kept and sold the viruses: \"a longtime opponent of the WilPharma research facility\" (works/dossiers/tt1174954.enrichment.md)"),
            "creation_loose": m("unsure", "The outbreak was staged and began with an infected man walking into the airport and an infected passenger on a plane, but the texts do not say the infected were released on purpose: \"un uomo infettato dal Virus-T, scambiato inizialmente per uno dei manifestanti\" (works/sources/tt1174954/wikipedia_it.txt)"),
            "creation_harms": m("yes", "The mutated Curtis kills a squad of army rangers: \"he mutates and kills a squad of army rangers\" (" + RE + ")"),
            "turns_on_maker": m("unsure", "Curtis, his own maker, attacks his sister Angela, his own people: \"Curtis attacks them, seeing Leon as a threat and Angela as a mate\" (" + RE + ")"),
            "creation_used": m("yes", "Tricell recovers G-virus samples from Curtis's corpse: \"recovering G-virus samples from Curtis's corpse\" (" + RE + ")"),
            "creation_rejected": m("no", "Curtis and the zombies are fought only after they attack."),
            "maker_falls": m("yes", "Downing, who staged the outbreaks and supplied the viruses, is arrested: \"he is later arrested by the police for his crimes\" (" + RE + ")"),
            "creation_dies": m("yes", "The mutated Curtis is shot and falls to his death: \"is shot by Leon and falls to his death\" (" + RE + ")"),
            "creation_free": m("no", "No creation ends free; the zombies and Curtis are killed."),
        },
        "order": ["germ_made", "warning_ignored", "being_altered", "germ_loose", "cure_sought", "self_experiment",
                  "creation_harms", "project_destroyed", "creation_dies", "truth_out", "maker_falls", "creation_used"],
    },
    {
        "imdb_id": "tt6045840", "title": "Black Lightning", "story": "Inheritance",
        "creations": [
            {"who": "Jefferson Pierce", "kind": "on_purpose", "maker": "the A.S.A., through its tainted vaccine"},
            {"who": "Anissa Pierce", "kind": "inherited", "maker": "the A.S.A., through the vaccine given to her father"},
            {"who": "Jennifer Pierce", "kind": "inherited", "maker": "the A.S.A., through the vaccine given to her father"},
            {"who": "Tyson Sykes / Gravedigger and the other subjects of the wartime programme", "kind": "on_purpose", "maker": "the US Army's enhanced soldier programme"},
            {"who": "Brandon", "kind": "on_purpose", "maker": "Dr. Helga Jace, who experimented on his pregnant mother"},
            {"who": "the pod children", "kind": "on_purpose", "maker": "the A.S.A."},
        ],
        "moves": {
            "warning_ignored": m("no", "Jefferson objects to Lynn suppressing Jennifer's gene, but the texts do not show the suppression going ahead."),
            "creation_loose": m("no", "No creation escapes or is released in this storyline."),
            "creation_harms": m("yes", "Gravedigger attacks Jennifer when she confronts him: \"he throws her against the perimeter wall\" (" + EP + "tt11725714.md)"),
            "turns_on_maker": m("yes", "Brandon, given powers by Jace's experiment on his pregnant mother, nearly kills her: \"Brandon finds Jace and nearly kills her\" (" + EP + "tt11681620.md)"),
            "creation_used": m("yes", "Gravedigger was one of Jace's subjects, Lynn takes his blood to boost serum production, and the A.S.A. wants Black Lightning \"for research purposes\" (" + EP + "tt7641776.md)"),
            "creation_rejected": m("no", "The A.S.A. pursues the Pierces to study them, which is use; Gravedigger is fought after he attacks."),
            "maker_falls": m("yes", "Jace, who experimented on Brandon's mother, is killed: \"Commander Williams kills Helga Jace\" (" + EP + "tt11725716.md)"),
            "creation_dies": m("yes", "The wartime programme killed its other subjects, and a pod child dies in Jace's test: \"the program killed hundreds\" (" + EP + "tt11725712.md)"),
            "creation_free": m("yes", "The Pierces testify openly as metas, the metas are stabilised, and Gravedigger slips away: \"every meta-human in Freeland has been stabilised\" (" + EP + "tt11725716.md)"),
        },
        "order": ["being_altered", "creation_dies", "creation_used", "origin_learnt", "cure_sought", "blood_tie_tested",
                  "turns_on_maker", "truth_out", "creation_harms", "maker_falls", "project_destroyed", "creation_free"],
    },
    {
        "imdb_id": "tt6045840", "title": "Black Lightning", "story": "Rebuilt Jennifer",
        "creations": [
            {"who": "Jennifer Pierce", "kind": "inherited", "maker": "the A.S.A., through the vaccine given to her father"},
            {"who": "the rebuilt body, \"JJ\", taken over by the ionosphere entity", "kind": "on_purpose", "maker": "Gambi and Lynn"},
        ],
        "moves": {
            "warning_ignored": m("yes", "Gambi and Lynn warn that the untried process could kill her, and it goes ahead: \"may not bring her back alive\" (" + EP + "tt13504388.md)"),
            "creation_loose": m("no", "Nothing escapes or is released."),
            "creation_harms": m("yes", "The entity that took Jennifer's DNA displaced her and left her for dead: \"You stole my life and left me for dead.\" (" + EP + "tt13504404.md)"),
            "turns_on_maker": m("yes", "The rebuilt being harmed the makers' own daughter: \"How? I killed you\" (" + EP + "tt13504404.md)"),
            "creation_used": m("unsure", "The rebuilt Jennifer is tested and watched by the family, but only for her health: \"Gambi's tests, including DNA\" (" + EP + "tt13504390.md)"),
            "creation_rejected": m("unsure", "The police hunt Lightning as a murder suspect and vigilante, partly also as one of the metas the chief calls \"those walking science experiments\": \"Freeland's public enemy number one\" (" + EP + "tt13504388.md)"),
            "maker_falls": m("no", "Gambi and Lynn end well (Lynn's arrest is undone by the end), and the A.S.A. plays no part here."),
            "creation_dies": m("yes", "The real Jennifer absorbs the copy: \"they fight until Lightning absorbs the entity\" (" + EP + "tt13504404.md)"),
            "creation_free": m("yes", "Jennifer, an inherited creation, returns, takes her life back and carries on as Lightning: \"the real Jennifer, in her original body, emerges from the ionosphere\" (" + EP + "tt13504404.md)"),
        },
        "order": ["creation_harms", "turns_on_maker", "warning_ignored", "for_loved_one", "being_made", "blood_tie_tested",
                  "truth_out", "origin_learnt", "creation_dies", "creation_free"],
    },
    {
        "imdb_id": "tt0204993", "title": "Dark Angel", "story": "Freaks in public",
        "creations": [
            {"who": "the Manticore transgenics (Joshua, Isaac, Gem and others)", "kind": "on_purpose", "maker": "Manticore and Sandeman"},
            {"who": "the baby born to the X5 Gem without a barcode", "kind": "inherited", "maker": "Manticore, which engineered her mother"},
        ],
        "moves": {
            "warning_ignored": m("no", "No warning about the plague or the work is reported."),
            "creation_loose": m("yes", "White releases a transgenic to be caught in public: \"deliberately releases a transgenic to be publicly captured\" (" + EP + "tt0554579.md)"),
            "creation_harms": m("yes", "Isaac, Joshua's brother, kills police officers: \"Policemen in Seattle are being killed by an attacker\" (" + EP + "tt0554600.md)"),
            "turns_on_maker": m("unsure", "Joshua beats White, Sandeman's son, but White is the maker's enemy rather than his people: \"Joshua beats White in revenge for Annie\" (" + EP + "tt0554573.md)"),
            "creation_used": m("yes", "White holds a transgenic and infects it as a test: \"Put the snake blood in me and said it would kill me.\" (" + EP + "tt0554579.md)"),
            "creation_rejected": m("yes", "A harmless transgenic is shot on sight, and the public turns on transgenics as a class: \"seeing him holding the child, shoots him dead\" (" + EP + "tt0554592.md)"),
            "maker_falls": m("yes", "Cyril, who made the plague, is killed: \"The scientist is shot dead and White, who was watching, escapes\" (" + EP + "tt0554592.md)"),
            "creation_dies": m("yes", "Joshua kills Isaac; other transgenics are shot: \"then kills him to save her\" (" + EP + "tt0554600.md)"),
            "creation_free": m("yes", "The transgenics hold Terminal City and Gem's baby is born without a barcode: \"Then she's free.\" (" + EP + "tt0554573.md)"),
        },
        "order": ["breeding_plan", "being_made", "creation_used", "creation_loose", "germ_made", "creation_rejected",
                  "germ_loose", "creation_dies", "truth_out", "maker_falls", "project_destroyed", "creation_free",
                  "creation_harms", "character_on_trial", "cure_sought", "blood_tie_tested"],
    },
    {
        "imdb_id": "tt0374455", "title": "Stargate Atlantis", "story": "Michael's hybrids",
        "creations": [
            {"who": "Michael", "kind": "on_purpose", "maker": "the Atlantis team, with Beckett's retrovirus"},
            {"who": "Michael's human-Wraith hybrids, Kanaan among them", "kind": "on_purpose", "maker": "Michael"},
            {"who": "Michael's Iratus-bug creatures", "kind": "on_purpose", "maker": "Michael"},
            {"who": "the Beckett clone", "kind": "on_purpose", "maker": "Michael"},
            {"who": "Teyla, Kanaan and Torren, carriers of Wraith DNA", "kind": "inherited", "maker": "a Wraith scientist who experimented on their ancestors"},
        ],
        "moves": {
            "warning_ignored": m("yes", "Beckett warns that the phage comes from Michael and could harm Sheppard, and the test goes ahead: \"the formula comes from michael, so as far all we know, it could-\" (" + EP + "tt1252209.md)"),
            "creation_loose": m("yes", "Mirellus opens the pods and frees Michael's earliest creatures: \"Mirellus admits he released the creatures\" (" + EP + "tt1252215.md)"),
            "creation_harms": m("yes", "Michael's creatures attack the team and kill Vega: \"Vega is dragged away and killed\" (" + EP + "tt1252215.md)"),
            "turns_on_maker": m("yes", "The Beckett clone kills Michael's guards and aims at Michael: \"kills Teyla's two guards, and aims at Michael but cannot fire\" (" + EP + "tt1173420.md)"),
            "creation_used": m("yes", "The Beckett clone is forced to work for Michael: \"Beckett refused until Michael killed a young woman in front of him\" (" + EP + "tt1173420.md)"),
            "creation_rejected": m("yes", "Michael, a creation of the retrovirus, was cast out by the Wraith for the human in him: \"They sensed the Human in me.\" (" + EP + "tt0937136.md)"),
            "maker_falls": m("yes", "Michael, maker of the hybrids, falls to his death: \"she kicks his hands from the ledge so that he falls to his death\" (" + EP + "tt1252203.md)"),
            "creation_dies": m("yes", "Michael kills the people in his conversion chambers: \"Michael shuts down the conversion process, killing those in the chambers\" (" + EP + "tt1173420.md)"),
            "creation_free": m("yes", "The hybrids are reverted and freed, and the clone leaves to work as a doctor: \"Keller for reverting the human-Wraith hybrids, including Kanaan, to human form\" (" + EP + "tt1252209.md)"),
        },
        "order": ["creation_rejected", "being_altered", "being_made", "creation_used", "creation_harms", "character_on_trial",
                  "self_experiment", "truth_out", "origin_learnt", "turns_on_maker", "creation_dies", "project_destroyed",
                  "creation_free", "cure_sought", "germ_loose", "germ_made", "warning_ignored", "creation_loose", "maker_falls"],
    },
    {
        "imdb_id": "tt11125620", "title": "The Addams Family 2", "story": "not_applicable",
        "creations": [
            {"who": "Uncle Fester", "kind": "on_purpose", "maker": "Wednesday Addams"},
            {"who": "Ophelia and Cyrus's other altered animals", "kind": "on_purpose", "maker": "Cyrus Strange"},
            {"who": "Ophelia made fully human", "kind": "accidental", "maker": "Wednesday's formula, in the fight in Cyrus's lab"},
            {"who": "the hybrid Cyrus", "kind": "accidental", "maker": "the scuffle with Pongo and Lurch that threw Cyrus into his own machine with Wednesday's formula"},
        ],
        "moves": {
            "warning_ignored": m("no", "No warning about the work is given and overridden; Wednesday herself refuses to go on."),
            "creation_loose": m("unsure", "The captured Addams, the altered Fester among them, are freed by Lurch and Pongo, but as a family rather than as creations escaping: \"they decide to free the Addams\" (" + AF + ")"),
            "creation_harms": m("yes", "The hybrid Cyrus tries to kill the family: \"Cyrus tries to kill the family, but is stopped by Fester\" (" + AF + ")"),
            "turns_on_maker": m("unsure", "The hybrid Cyrus turns on Pongo and Lurch, whose fight threw him into the formula, and on Wednesday, whose formula it was, though he partly caused the accident himself: \"So, I think I'll exterminate you. [Lurch and Pongo groan] And your entire... family!\" (" + AFD + ")"),
            "creation_used": m("yes", "Cyrus captures the family, the altered Fester among them, to test his formula on them: \"He captures the family to test on them\" (" + AF + ")"),
            "creation_rejected": m("no", "No creation is hunted or cast out for what it is; the hybrid Cyrus is fought after he attacks."),
            "maker_falls": m("yes", "Cyrus, maker of the altered animals, falls off a cliff (dead in the Spanish and French sources): \"Cyrus cae por un acantilado y muere\" (works/sources/tt11125620/wikipedia_es.txt)"),
            "creation_dies": m("unsure", "The hybrid Cyrus falls off a cliff; the sources disagree on whether he dies: \"sources disagree on whether he dies\" (works/dossiers/tt11125620.md)"),
            "creation_free": m("yes", "Ophelia leaves with the Addams and is accepted, and Fester is restored: \"they return home along with Pongo and Ophelia\" (" + AF + ")"),
        },
        "order": ["being_altered", "blood_tie_tested", "character_on_trial", "creation_used", "creation_harms", "truth_out",
                  "maker_falls", "cure_sought", "origin_learnt", "creation_free"],
    },
]

(HERE / "marks.json").write_text(json.dumps(stories, indent=1, ensure_ascii=False) + "\n")
