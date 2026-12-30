"""R005: works read one by one, and what the objection (or approval) in each is about. ONE reader (Claude, this session) who knew the portrayals and the
question: a reading aid, not a coding. Works of R002's sample are left out. Writes cases_read.csv. Run: uv run runs/explore/knowledge_itself/cases_read.py

target: asking (seeking or finding out) | holding (that a dangerous discovery exists) | telling | means | making (creating, altering, treating) | later_use | none | unclear
stance: story | character (the story leaves it open) | rejected (voiced and answered or mocked) | silent
approval: explicit (the work or somebody it backs values finding out) | shown (finding out is rewarded by the plot) | no"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
# group ; id ; targets ; stance ; approval ; passage ; what is missing or doubtful
TEXT = """
residual;tt1622894;means|making;story;no;Murdoch: "Where is the line between human and animal? And what's to stop it from being crossed?"; "theft and animal cruelty";animals only, so no harm to people is coded
residual;tt0096063;making|means;character;no;"Them scientist are playing God up there"; "the price of your country's illegal experiments";an army weapon; the infected town is not tied to the research act in the coding
residual;tt0075035;means;story;no;"we were well aware of the risks ... but we still had to carry out the experiment";CODING GAP: the accident turns the scientist into a killer, and neither harm is tied to the experiment
residual;tt0020549;making;story;no;no line; summary only: a child bred "to prove his theories", and the plan collapses;silent film era source, one encyclopedia page; no dialogue
residual;tt2397461;means|later_use;story;no;"let's start sequencing its DNA"; "Whatever made this dog grow could make our food grow";the test was stopped; the objection is to the seizure and the profit
residual;tt0078404;means;story;no;"I can't stop the research just like that!" / "they want a normal boy";CODING GAP: a child held behind a one-way mirror, but consent is "not stated"
residual;tt0393183;making;story;no;"only alphas may beget alphas"; experts set a man against an engineered one;satire of a class society made by genetics
residual;tt0359013;making;story;no;"We've been porting the vampire gene into other species";villains' work, ridiculed
residual;tt12637626;making;story;no;"I have full confidence that the experiment will be successful", before the ape rampages;CODING GAP: the rampage through the city has no harmed people coded
residual;tt0519112;making;rejected;no;the scientist guesses the thought: "We're tampering with nature, invading God's domain, hmm?" "No.";the danger is the culture that gets out; it proves harmless
order_B;tt0063549;making;story;no;the professor's warning: an untested serum "unleashes" the worst instincts;none
order_B;tt0742251;making;story;no;"Man does not create life";none
order_B;tt1270096;making;story;no;"There were places we weren't meant to go, things we weren't meant to see";the seeing is spying while invisible; the line is NOT in the coders' files
order_B;tt17219484;making|means;story;no;her defence, that she is natural as she is (coder's reason);a treatment trial
order_B;tt0099173;making;story;no;"you give yourself the power to alter another human being's reality";none
order_B;tt0434694;making;story;no;"likely for no other reason than because it could be done";said of making a child, not of finding out
order_B;tt20565150;making|means;story;no;"You played God, and we were your creations";the question asked (nature or nurture) is not itself attacked
order_B;tt1137996;making;story;no;"We are tampering with evolution"; she burns her documentation;destroying the notes may also mean that the knowledge is dangerous
contrast;tt0080859;unclear;character;no;tagline: "Some things should just be left alone";thin sources, no dialogue, ending unknown: the best title for an objection to research, and it cannot be settled
contrast;tt4073682;making|asking;story;shown;"You're still looking for a proof?"; "every time we meddled with nature";the search is valued, proof as the way to know is not
contrast;tt14821144;holding|later_use;story;explicit;"a dark side and a bright side"; "in the wrong hands";none
contrast;tt1798194;none;silent;no;a scientific meeting in the background;none
contrast;tt10365998;none;silent;no;"trying to reproduce the process in the lab";none
contrast;tt0065842;none;silent;no;"the experiment was a failure from the beginning";none
contrast;tt0314111;none;silent;no;"It triggered something in MechaGodzilla";diagnosis of a machine
contrast;tt0631314;none;silent;no;a blood sample analysed;none
contrast;tt1021759;none;silent;no;"just scientific curiosity", said as a pretext;none
contrast;tt19899752;none;story;explicit;"She was right all along";inquiry against a government that hides the truth
contrast;tt2903538;making;story;explicit;"We're not improving on nature, but rather we're trying to understand the basic laws that determine who we are";the only work found that draws the line itself
contrast;tt0119279;none;story;shown;"God, this is fascinating";detection
contrast;tt0834714;none;story;shown;the inquiry replaces "Alien DNA" with a true explanation;diagnosis
contrast;tt8908432;making;rejected;explicit;"I see the Frankenstein future here" / "We couldn't have left our cave without a risk";genes are edited in butterflies to learn what they do
contrast;tt1181919;none;story;shown;"If I live, mankind wins!";she tries the vaccine on herself
contrast;tt13944642;none;story;explicit;"Science doesn't lie";thin
contrast;tt0819018;none;story;shown;"the clue to the whole mystery";diagnosis
contrast;tt27331322;none;story;shown;"It's nobody's fault";agreed test, a diagnosis
contrast;tt1408101;none;story;explicit;"and I want to know why";a hero's curiosity
candidate;tt0386741;holding|later_use|means;story;no;"I've been hiding my discovery ... for 40 years to save us from hell. Without death, life has no meaning";children also died in the trials; the hero kills the woman who found it again
candidate;tt0088590;holding|later_use;story;shown;the discoverer: "I know that was a mistake"; "Worse than all the atom bombs!";the search is admired for most of the serial
candidate;tt1920846;asking;character;no;"If it wasn't for the geeky obsessions of people like you with the truth, and how and the why, we wouldn't be here";one angry survivor; the disaster is a weapon that got out
candidate;tt1008150;telling;story;no;a study told parents that their son "had the criminal gene": "the damage had been done";the finding is false, so this is not an objection to knowledge
candidate;tt0063442;means;story;explicit;"How can scientific truth be heresy?";inquiry is upheld and the surgery on captives condemned, in the same film
candidate;tt0130423;none;story;explicit;the heroine is dismissed for her study and vindicated;it is a study of a "criminal gene"
"""


def main():
    with (ROOT / "runs/explore/why_research_negative/cases.csv").open(encoding="utf-8") as h:
        known = {r["imdb_id"]: r for r in csv.DictReader(h)}
    with (ROOT / "runs/portrayals/private/sample.csv").open(encoding="utf-8") as h:
        held = {r["imdb_id"] for r in csv.DictReader(h)}
    out = []
    for line in TEXT.strip().splitlines():
        group, i, targets, stance, approval, rest = line.split(";", 5)
        passage, missing = rest.rsplit(";", 1)
        assert i not in held, i
        assert set(targets.split("|")) <= {"asking", "holding", "telling", "means", "making", "later_use", "none", "unclear"}, line
        assert stance in {"story", "character", "rejected", "silent"} and approval in {"explicit", "shown", "no"}, line
        r = known[i]
        out.append({"group": group, "imdb_id": i, "title": r["title"], "field": r["field"], "portrayal": r["portrayal"], "targets": targets, "stance": stance, "approval": approval, "passage": passage, "missing_or_doubtful": missing})
    with (HERE / "cases_read.csv").open("w", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, list(out[0]), lineterminator="\n"); w.writeheader(); w.writerows(out)
    for g in ("residual", "order_B", "contrast", "candidate"):
        here = [r for r in out if r["group"] == g]
        print(g, len(here), {t: sum(t in r["targets"].split("|") for r in here) for t in ("asking", "holding", "telling", "means", "making", "later_use", "none", "unclear")}, {a: sum(r["approval"] == a for r in here) for a in ("explicit", "shown", "no")})


if __name__ == "__main__":
    main()
