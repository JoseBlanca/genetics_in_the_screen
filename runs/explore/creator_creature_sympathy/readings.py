"""R013: eligibility of the drawn pairs and the readings of sympathy (Claude, one reader).

The judgements are typed here; the script checks them against the frozen sample, finds every
quotation in the files it cites, and writes eligibility.csv, readings.csv and cues.csv.
Written before any verdict was linked (see frozen_readings.sha256).
"""

import csv
import gzip
import re
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
OPUS = ROOT / "cache/opus/texts"

# (n, pair): (conflict, orders, borderline, why, reference)
ELIGIBILITY = {
    (1, 1): ("yes", "both", "", "Zazie wants a Pandora 'we could control from birth', without doubts, and lies to keep her so; Bloom wants the truth and people who love her, and breaks with her. Eve's plan, which Zazie carries out.", "tt13448874"),
    (2, 1): ("uncertain", "", "", "Kratsch uses the Beast; what the Beast wants, or how the cage and the drugs are for it, is not told until it turns on her.", "packet 02"),
    (2, 2): ("uncertain", "", "", "The assistant is told in a few lines and nothing about their dealings with the Beast.", "packet 02"),
    (3, 1): ("yes", "both", "", "Frederik decides that Rasmus, now contagious, must be kept in and operated on, which will kill him; Rasmus wants to live and leave. Sten orders it, Frederik accepts and shoots.", "tt7938162"),
    (4, 1): ("uncertain", "", "", "The clones of historical figures live on the island; nothing they want is told.", "packet 04"),
    (4, 2): ("uncertain", "", "", "The bodies are Mamo himself, replaced as they degenerate; no body with wants of its own is told.", "packet 04"),
    (4, 3): ("uncertain", "", "", "That he cloned Lupin is told; what the clone wanted is not.", "packet 04"),
    (5, 1): ("no", "", "", "The nurse asks that the exposure stop, which is what is good for Xander; Marin refuses.", "tt0533431"),
    (5, 2): ("yes", "own", "", "Marin goes on exposing the team to win the championship; it is turning them into creatures.", "tt0533431"),
    (6, 1): ("yes", "both", "", "She made him after her son's death and keeps him for the experiment; he asks why, and whether he can become something of his own. The institute runs the work, the wish for the son was hers.", "tt13316722"),
    (7, 1): ("uncertain", "", "", "The scientist is only mentioned in court.", "packet 07"),
    (7, 2): ("uncertain", "", "", "The scientist is only mentioned in court.", "packet 07"),
    (8, 1): ("uncertain", "", "", "The animal is reported missing and never shown.", "packet 08"),
    (9, 1): ("yes", "own", "", "Gibbs wants an army she controls by computer; it is plainly bad for the apes, who are freed from it at the end.", "tt1234462"),
    (10, 1): ("uncertain", "", "yes", "La'An, changed, refuses the cure that the crew wants for her; the files give the attempt to win her over to Spock, and M'Benga's own part is a proposal to the others.", "tt27335395"),
    (10, 2): ("no", "", "", "Chapel works to give Spock back what he was, which he wants too.", "tt22805720"),
    (10, 3): ("no", "", "", "Chapel, changed by the same serum, refuses the cure as La'An does.", "tt27335395"),
    (11, 1): ("yes", "own", "yes", "Stein orders Eleanor to stay in bed; she begs to be free and with people. He says it is for her health and will come 'in due time', so the final aim may be shared. It meets the four conditions as written, so the later and louder conflict of Malcomb and Eddie was not read.", "tt0069795"),
    (12, 1): ("no", "", "", "The clone of Penny does what he sends her to do.", "tt0448090"),
    (12, 2): ("no", "", "", "The clones of the family obey him.", "tt0448090"),
    (12, 3): ("yes", "own", "", "The first Carver wants his clone stopped, and has a gas that would undo him; the clone wants respect for peanutkind and to rule.", "tt0448090"),
    (13, 1): ("yes", "own", "", "Kane hides the murders and wants Teddy frozen in his ark; Teddy wants the murderer found, and to live as a policeman.", "tt0114658"),
    (14, 1): ("yes", "ordered", "", "Orwell makes, at George's request, a spray that would make the duplicate vanish.", "tt1287178"),
    (15, 1): ("uncertain", "", "", "Hibiki is seen only in old footage and never with Rey.", "tt0773214"),
    (15, 2): ("uncertain", "", "", "Rau curses what was done; no dealing between him and Hibiki is told.", "tt0773214"),
    (15, 3): ("uncertain", "", "", "Kira's mother pleads for the child; what Kira wants from Hibiki is not told.", "tt0773214"),
    (16, 1): ("no", "", "", "An accident; the crew puts Luke back in the machine to restore him.", "packet 16"),
    (17, 1): ("yes", "own", "", "Masafumi wants the escaped subject caught and the secret kept; Tetsuya wants to stay human and be left alone.", "tt4303142"),
    (18, 1): ("no", "", "", "Ol' Skool keeps answers from Ed, but protects and guides him; no wants told that cannot both be had.", "packet 18"),
    (19, 1): ("uncertain", "", "", "She regrets having made the creatures; no dealing with them is told.", "packet 19"),
    (19, 2): ("uncertain", "", "", "Kessler is known only by report.", "packet 19"),
    (19, 3): ("uncertain", "", "", "Lee suspects that he was made by Kessler; no demand or act of Kessler against him is told.", "tt0713693"),
    (20, 1): ("yes", "own", "", "Davros wants to lead the Daleks himself; the Supreme Dalek wants a cure and then his death.", "tt0811835"),
    (21, 1): ("yes", "own", "", "Liz prepares an inhibitor against Jones, then works to cut his hold on Max's body; he wants to keep that body and to live.", "tt13949590; tt14303008; tt14303016"),
    (22, 1): ("yes", "own", "", "Daniels wants perfect minds for the country's problems, behind a fence and at high speed; the children want play and the world outside.", "tt0744056"),
    (23, 1): ("uncertain", "", "", "The monkey is shown to Mace as a proof; nothing of how the change is for it is told.", "packet 23"),
    (23, 2): ("no", "", "", "Mace accepts and Tillyard keeps the means to reverse it; the conflict is with the General.", "packet 23"),
    (24, 1): ("uncertain", "", "", "Frogs in a film of early tests; no more is told.", "packet 24"),
    (24, 2): ("uncertain", "", "", "The salmon escape; nothing told of how the treatment is for them.", "packet 24"),
}

# (n, party): start, end, overall, strength, viewing, speakers, rival, why the rival is not chosen or what limits the answer
# cues: (code, phase, source, quotation, what it is)
READINGS = {
    (1, "scientist"): ("insufficient", "sympathy", "sympathy", "clear", "yes", "part labelled", "ambivalent",
        "Jett asks how many she has hurt in trying not to hurt anyone. That is a reproach about harm, not a sign that her sorrow is false; a stricter reader could count it as D1.",
        [("S3", "end", "tt13448874", "My entire family was killed, Jett.", "her world died, and she did not want to see another go the same way"),
         ("S1", "end", "tt13448874", "I never wanted to hurt Jax or... anyone else.", "sorrow, said to the friend she betrayed"),
         ("S2", "end", "tt13448874", "Don't be mad at Zazie.", "the being herself, in a farewell message, asks for kindness to her")]),
    (1, "being"): ("sympathy", "sympathy", "sympathy", "clear", "no", "part labelled", "none",
        "No cue the other way was found.",
        [("S1", "start", "tt13448874", "Is it so bad to stay here with me?", "loneliness"),
         ("S1", "end", "tt13448874", "I am a real girl!", "grief on learning what she is"),
         ("S2", "end", "tt13448874", "That means that we're a family, Bloom.", "Xander's answer")]),
    (3, "scientist"): ("sympathy", "ambivalent", "ambivalent", "clear", "yes", "unlabelled, clear from the exchange", "sympathy",
        "Love and grief are told at length. In the last scene his plea is answered with a gibe that the telling does not correct.",
        [("S1", "start", "tt7938162", "It's my son.", "he resists when Sten asks for the vaccine"),
         ("S3", "start", "tt7938162", "He's contagious.", "the reason he gives way is true: Rasmus infects others"),
         ("S1", "end", "tt7938162", "You have no idea what I have sacrificed.", "plea before he shoots"),
         ("D1", "end", "tt7938162", "You did a very good job then.", "Martin mocks that plea")]),
    (3, "being"): ("sympathy", "sympathy", "sympathy", "clear", "no", "unlabelled, clear from the exchange", "none",
        "No cue the other way was found.",
        [("S1", "start", "tt7938162", "No, don't go, Dad.", "fear when left alone"),
         ("S2", "start", "tt7938162", "You have to save him.", "Simone pleads for him"),
         ("S1", "end", "tt7938162", "I don't understand.", "to the father who keeps him in")]),
    (5, "scientist"): ("distancing", "distancing", "distancing", "clear", "no", "unlabelled, clear from the exchange", "ambivalent",
        "He says that he cares for his boys, but says it while he throws Buffy to them.",
        [("D1", "start", "tt0533431", "They're not lost.", "care said while he denies what they have become"),
         ("D1", "end", "tt0533431", "I was in the line for shred of sanity. Which you obviously skipped.", "Buffy mocks his reason"),
         ("D2", "end", "tt0533431", "Those boys really love their coach.", "joke over his death")]),
    (5, "being"): ("sympathy", "ambivalent", "ambivalent", "weak", "yes", "unlabelled, clear from the exchange", "sympathy",
        "Pity from the nurse, jokes from the heroes. Cordelia's tender speech is meant for Xander and is played for laughs, so it is not counted.",
        [("S2", "start", "tt0533431", "Those poor children.", "the nurse"),
         ("D2", "end", "tt0533431", "before they get in touch with their inner Halibut", "their change as a joke"),
         ("S4", "end", "tt0533431", "Where do you think they'll go? Home.", "quiet farewell")]),
    (6, "scientist"): ("insufficient", "sympathy", "sympathy", "weak", "yes", "unlabelled: the key line may not be hers", "insufficient",
        "The loss of her son is told as true by Seobok. The apology that would make it clear follows his question to her, but the file does not say who speaks. Without it, one cue is left. His 'You made me for the experiment' is a reproach, and she denies it; as with Zazie, a reproach is not counted as distancing.",
        [("S3", "end", "tt13316722", "Mom got sad, so she made me.", "her loss, told by the being"),
         ("S1", "end", "tt13316722", "I'm sorry. I'm so sorry.", "apology, speaker uncertain")]),
    (6, "being"): ("sympathy", "sympathy", "sympathy", "clear", "no", "unlabelled, clear from the exchange", "none",
        "No cue the other way was found in this conflict.",
        [("S1", "start", "tt13316722", "Why did you make me, Mom?", "question that gets no answer"),
         ("S1", "end", "tt13316722", "Can I... want to become something too?", "longing"),
         ("S2", "end", "tt13316722", "It's okay to cry.", "Ki-hun's care at the grave")]),
    (9, "scientist"): ("no_invitation", "distancing", "distancing", "clear", "no", "part labelled", "none",
        "The cuts to her budget are told as her reason and mocked at once.",
        [("D1", "end", "tt1234462", "And no more monologue-ing", "her dream as a stock joke"),
         ("D1", "end", "tt1234462", "Stick Dr. Evil with a tranquilizer dart", "her defeat as a joke")]),
    (9, "being"): ("no_invitation", "sympathy", "sympathy", "clear", "yes", "part labelled", "ambivalent",
        "The apes are a joke through most of the episode. The pity is said outright at the end and acted on.",
        [("S2", "end", "tt1234462", "They don't deserve to live in a lab.", "Wendy, not shown as naive: they are freed"),
         ("S2", "end", "tt1234462", "scientists who twist innocent primates", "the Middleman")]),
    (11, "scientist"): ("no_invitation", "insufficient", "no_invitation", "weak", "yes", "unlabelled, clear from the exchange", "insufficient",
        "One short scene, told whole in the dialogue: he orders, reassures and shows a colleague the sign. Nothing invites care for him, nothing sets us against him.",
        [("none", "start", "tt0069795", "but you must conserve your energy and stay quiet", "the scene")]),
    (11, "being"): ("sympathy", "insufficient", "sympathy", "weak", "yes", "unlabelled, clear from the exchange", "no_invitation",
        "A single plea in one scene. The conflict is not taken up again before she is killed.",
        [("S1", "start", "tt0069795", "Oh please I want to be free, I want to be with people again.", "longing")]),
    (12, "scientist"): ("sympathy", "insufficient", "sympathy", "weak", "yes", "unlabelled, clear from the exchange", "ambivalent",
        "One scene, in a comic key. He has no part in the end that the files tell.",
        [("S3", "start", "tt0448090", "But I Longed For A Protege, An Intellectual Equal", "loneliness as the reason"),
         ("S1", "start", "tt0448090", "I Only Wanted To Create A Companion.", "regret")]),
    (12, "being"): ("ambivalent", "distancing", "ambivalent", "clear", "yes", "part labelled", "distancing",
        "His shame is told as true by the man he opposes; his defeat is a gag.",
        [("S3", "start", "tt0448090", "Ashamed By His Appearance, He Disguised His Deformities", "shame as the reason"),
         ("D1", "start", "tt0448090", "He Went Bad. Literally.", "the same account makes a pun of it"),
         ("D1", "end", "tt0448090", "Stand Back, You Burnt Peanut!", "his looks mocked"),
         ("D2", "end", "tt0448090", "I'm A Little Peanut.", "his undoing as a joke")]),
    (13, "scientist"): ("distancing", "distancing", "distancing", "clear", "yes", "unlabelled, clear from the exchange", "ambivalent",
        "He speaks of a better world and offers Teddy forgiveness, but the telling shows the words as false or mad.",
        [("D1", "start", "tt0114658", "we'll find who's responsible for this", "false oath over a dinosaur he had killed"),
         ("D1", "end", "tt0114658", "He wants to play God or something.", "his plan judged mad by the heroes"),
         ("D3", "end", "tt0114658", "The sacrifice was necessary, unfortunately.", "untouched by the killing")]),
    (13, "being"): ("sympathy", "sympathy", "sympathy", "clear", "no", "unlabelled, clear from the exchange", "none",
        "Slapstick around him, but his ties and hopes are told straight.",
        [("S1", "start", "tt0114658", "he's my creator and a father figure", "reluctance to suspect Kane"),
         ("S2", "end", "tt0114658", "I believe you could do anything", "Katie, at the end")]),
    (14, "scientist"): ("sympathy", "insufficient", "sympathy", "weak", "yes", "unlabelled, clear from the exchange", "no_invitation",
        "Two lines of reluctance in a farce. Whether that is room enough for S1 is doubtful.",
        [("S1", "start", "tt1287178", "George, are you really sure?", "he hesitates"),
         ("S1", "start", "tt1287178", "I don't like doing this.", "he hesitates again")]),
    (14, "being"): ("sympathy", "sympathy", "sympathy", "clear", "no", "unlabelled, clear from the exchange", "ambivalent",
        "A farce, but his giving way is praised and not laughed at.",
        [("S1", "start", "tt1287178", "You are all angels.", "farewell to the family he leaves"),
         ("S4", "end", "tt1287178", "That was a wonderful gesture he made.", "his loss honoured")]),
    (17, "scientist"): ("distancing", "insufficient", "distancing", "weak", "yes", "unlabelled, inferred", "ambivalent",
        "His father threatens him and his followers worry for him, but the scene gives this no weight. The file stops before the end.",
        [("D3", "start", "tt4303142", "As the transformation proceeds he'll lose his ability to speak.", "untouched by the subject's fate")]),
    (17, "being"): ("sympathy", "insufficient", "sympathy", "clear", "no", "unlabelled, clear from the exchange", "none",
        "The file stops before the end.",
        [("S1", "start", "tt4303142", "For example, am I getting hairy?", "fear, told to his girlfriend"),
         ("S1", "start", "tt4303142", "I'm not a monster.", "despair"),
         ("S2", "start", "tt4303142", "We can't turn you back into a human but we can avenge you.", "pity from the heroes")]),
    (20, "scientist"): ("distancing", "distancing", "distancing", "clear", "yes", "part labelled", "ambivalent",
        "His ninety years of prison are told as torment, but that is another conflict, with those who jailed him.",
        [("D1", "start", "tt0811835", "You're like a deranged child", "his ambition mocked by the Doctor"),
         ("D2", "end", "tt0811835", "I am not a Dalek! I cannot die! I am Davros!", "undone by his own weapon, as irony")]),
    (20, "being"): ("no_invitation", "no_invitation", "no_invitation", "clear", "no", "part labelled", "distancing",
        "Several scenes of orders and reports, with nothing of what it is like for it.",
        [("none", "start", "tt0811835", "He is unreliable. He cannot be trusted.", "its reason, told flat"),
         ("none", "end", "tt0811835", "I must see him dead.", "the nearest thing to a feeling")]),
    (21, "scientist"): ("insufficient", "sympathy", "sympathy", "clear", "no", "part labelled", "none",
        "Jones mocks her ambition, but the telling does not side with him.",
        [("S1", "end", "tt14303016", "it is never enough", "confession to Max of what the offer touched in her"),
         ("S3", "end", "tt14303016", "my mom wasn't there", "childhood hurt, told as true")]),
    (21, "being"): ("distancing", "distancing", "distancing", "clear", "yes", "part labelled", "ambivalent",
        "A dying world and a failing body are his reasons, but the first is exposed as the world he burned.",
        [("D1", "start", "tt14303008", "I became its savior.", "claim shown false by the screams of the scene that follows; the dossier says he burned that world"),
         ("D3", "end", "tt14303016", "I'll be forced to do something I really enjoy", "enjoys the threat to hostages")]),
    (22, "scientist"): ("sympathy", "ambivalent", "ambivalent", "clear", "yes", "part labelled", "sympathy",
        "The school is his mourning for his son; what he says of the children is shown to be false.",
        [("S3", "start", "tt0744056", "Martin founded that in memoriam to his son.", "loss as the reason"),
         ("S1", "end", "tt0744056", "I want him to have a childhood.", "vision of the quarrel in which the boy died"),
         ("D1", "end", "tt0744056", "They're perfect.", "said while Suzanne and the children show otherwise")]),
    (22, "being"): ("sympathy", "sympathy", "sympathy", "clear", "no", "part labelled", "none",
        "No cue the other way was found.",
        [("S1", "start", "tt0744056", "'Cause I could fly way over that fence.", "longing"),
         ("S2", "start", "tt0744056", "They're the most unhappy kids I've ever seen.", "Suzanne"),
         ("S2", "end", "tt0744056", "They're not experiments.", "Suzanne")]),
}

FLAT = {"distancing", "no_invitation"}


def pair_level(scientist: str, being: str) -> str:
    both = {scientist, being}
    if "insufficient" in both:
        return "cannot_tell"
    if "ambivalent" in both:
        return "mixed"
    if both == {"sympathy"}:
        return "shared"
    if both <= FLAT:
        return "neither"
    return "scientist_only" if scientist == "sympathy" else "being_only"


def phase_answer(cues: list, phase: str) -> set[str]:
    """The answers the protocol allows for a phase, given the kinds of cue found in it."""
    kinds = {cue[0][0] for cue in cues if cue[1] == phase and cue[0] != "none"}
    if kinds == {"S", "D"}:
        return {"ambivalent"}
    if kinds:
        return {"sympathy"} if kinds == {"S"} else {"distancing"}
    return {"no_invitation", "insufficient"}


def words(text: str) -> str:
    text = re.sub(r"\[[^\]]*\]", " ", text.lower().replace("’", "'"))
    return " ".join(re.findall(r"[a-z0-9']+", text))


def source_text(imdb_id: str) -> str:
    own = ROOT / f"works/sources/{imdb_id}/dialogue/opus_en.txt"
    if own.exists():
        return own.read_text(encoding="utf-8")
    with gzip.open(OPUS / f"{imdb_id}.txt.gz", "rt", encoding="utf-8") as handle:
        return handle.read()


def save(name: str, header: list[str], rows: list[list]) -> None:
    with (HERE / name).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def main() -> None:
    with (HERE / "pairs.csv").open(encoding="utf-8") as handle:
        pairs = {(int(r["n"]), int(r["pair"])): r for r in csv.DictReader(handle)}

    examined, chosen = [], {}
    for n in sorted({key[0] for key in pairs}):
        for key in sorted(k for k in pairs if k[0] == n):
            if n in chosen:
                break
            conflict, orders, borderline, why, reference = ELIGIBILITY[key]
            row = pairs[key]
            examined.append([n, row["imdb_id"], key[1], row["scientist"], row["scientist_name"], row["being"],
                             row["being_name"], row["unit"], conflict, orders, borderline, why, reference])
            if conflict == "yes":
                chosen[n] = row
    if {(r[0], r[2]) for r in examined} != set(ELIGIBILITY):
        raise SystemExit("eligibility typed for a pair that was not to be examined, or missing")
    if set(READINGS) != {(n, party) for n in chosen for party in ("scientist", "being")}:
        raise SystemExit("readings do not match the eligible conflicts")

    readings, cues, missing = [], [], []
    for (n, party), (start, end, overall, strength, viewing, speakers, rival, note, found) in sorted(
        READINGS.items(), key=lambda item: (item[0][0], item[0][1] != "scientist")
    ):
        for phase, answer in (("start", start), ("end", end)):
            if answer not in phase_answer(found, phase):
                raise SystemExit(f"{n} {party}: {answer} at the {phase} does not follow from its cues")
        row = chosen[n]
        joint = pair_level(READINGS[n, "scientist"][2], READINGS[n, "being"][2])
        readings.append([n, row["imdb_id"], party, row[party], row[f"{party}_name"], start, end, overall, strength,
                         rival, note, viewing, speakers, joint])
        for code, phase, source, quotation, what in found:
            if words(quotation) not in words(source_text(source)):
                missing.append(f"{n} {party}: {quotation}")
            cues.append([n, row["imdb_id"], party, code, phase, source, quotation, what])
    if missing:
        raise SystemExit("quotations not found:\n" + "\n".join(missing))

    save("eligibility.csv", ["n", "imdb_id", "pair", "scientist", "scientist_name", "being", "being_name", "unit",
                             "conflict", "orders", "borderline", "why", "reference"], examined)
    save("readings.csv", ["n", "imdb_id", "party", "code", "name", "start", "end", "overall", "strength", "rival",
                          "note", "viewing", "speakers", "pair_level"], readings)
    save("cues.csv", ["n", "imdb_id", "party", "cue", "phase", "source", "quotation", "what"], cues)
    print(f"{len(examined)} pairs examined of {len(pairs)}; {len(chosen)} works with a conflict; {len(cues)} quotations found")


if __name__ == "__main__":
    main()
