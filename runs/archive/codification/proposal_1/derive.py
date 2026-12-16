"""Parse and validate the test codings in proposal.md and compute derived descriptors.

Usage: uv run agents/codification/proposal_1/derive.py
"""

import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent

V = {
    "time": {"past", "contemporary", "near_future", "far_future", "other_world"},
    "regime": {"natural_only", "clandestine", "exceptional", "normalised"},
    "register": {"dramatic", "comic", "satirical", "didactic"},
    "realism": {"real", "extrapolated", "impossible", "supernatural"},
    "determinism": {"genes_decide", "both", "environment_decides", "not_addressed"},
    "kind": {"human", "animal", "plant", "microbe", "hybrid", "alien", "supernatural",
             "machine", "material", "substance", "record"},
    "collectivity": {"single", "group", "organisation", "population"},
    "origin": {"natural", "assisted", "selected", "cloned", "engineered", "not_shown", "not_applicable"},
    "mark": {"none", "disease_variant", "trait_variant", "copy", "mixed_genome", "altered", "not_applicable"},
    "standing": {"person", "sentient", "non_sentient", "contested", "not_applicable"},
    "age": {"unborn", "child", "adult", "mixed", "not_applicable"},
    "gender": {"female", "male", "mixed", "other", "not_applicable"},
    "affiliation": {"academia", "corporation", "government", "military", "medical", "religious",
                    "criminal", "independent", "other", "unknown", "not_applicable"},
    "expertise": {"life_science", "other_profession", "lay", "not_applicable"},
    "position": {"protagonist", "antagonist", "supporting", "background"},
    "framing": {"hero", "villain", "ambivalent", "neutral", "not_applicable"},
    "relation": {"genetic_parent_of", "rearing_parent_of", "genetic_source_of",
                 "shares_genome_with", "member_of"},
    "agency": {"intentional", "accidental", "nonvolitional", "none"},
    "act": {"create", "prevent", "modify", "transmit", "treat", "extract", "damage", "discover",
            "reveal", "conceal", "classify", "control", "free", "obstruct", "care", "reject"},
    "means": {"natural_reproduction", "assisted_reproduction", "selection", "cloning", "engineering",
              "mutagenesis", "spontaneous", "contagion", "molecular_test", "circumstantial",
              "none", "not_shown"},
    "role": {"affected", "created", "source", "addressee"},
    "consent": {"agreed", "deceived", "coerced", "unaware", "against_will", "proxy", "incapable",
                "not_applicable"},
    "outcome": {"dies", "altered", "harmed", "healed", "spared", "informed", "deceived", "identified",
                "captive", "freed", "excluded", "included", "reproduces", "childless", "none"},
    "welfare": {"+", "-", "±", "0"},
    "purpose": {"heal", "enhance", "extend_life", "reproduce", "revive", "shape_heredity", "fight",
                "govern", "protect", "produce", "know", "identify", "cover_up", "none",
                "not_stated", "not_applicable"},
    "motive": {"gain", "status", "curiosity", "personal_wellbeing", "self_preservation", "drive",
               "attachment", "redress", "cruelty", "compassion", "ideology", "duty",
               "not_stated", "not_applicable"},
    "aim": {"achieved", "partly", "failed", "prevented", "not_shown", "not_applicable"},
}
ACT_BRANCH = {"create": "existence", "prevent": "existence", "modify": "makeup", "transmit": "makeup",
              "treat": "condition", "extract": "condition", "damage": "condition",
              "discover": "information", "reveal": "information", "conceal": "information",
              "classify": "standing", "control": "standing", "free": "standing",
              "obstruct": "standing", "care": "standing", "reject": "standing"}
GENETIC_ACTS = {"create", "prevent", "modify", "transmit", "extract", "classify"}
NO_CONSENT = {"unaware", "deceived", "coerced", "against_will", "incapable", "proxy"}

errors = []


def check(slot, value, where):
    if value not in V[slot]:
        errors.append(f"{where}: '{value}' not in {slot}")


def parse_people(field, where, with_role):
    out = []
    if field.strip() == "-":
        return out
    for item in field.split(";"):
        item = item.strip()
        if with_role:
            m = re.fullmatch(r"(\w+):(\w+)/(\w+)>([\w,]+)\(([+\-±0])\)", item)
            if not m:
                errors.append(f"{where}: bad patient '{item}'")
                continue
            pid, role, consent, outs, w = m.groups()
            check("role", role, where)
            check("consent", consent, where)
        else:
            m = re.fullmatch(r"(\w+)>([\w,]+)\(([+\-±0])\)", item)
            if not m:
                errors.append(f"{where}: bad beneficiary '{item}'")
                continue
            pid, outs, w = m.groups()
            role, consent = "beneficiary", "not_applicable"
        for o in outs.split(","):
            check("outcome", o, where)
        check("welfare", w, where)
        out.append(dict(id=pid, role=role, consent=consent, outcomes=outs.split(","), welfare=w))
    return out


def parse(text):
    works = {}
    for m in re.finditer(r"```coding (tt\d+)\n(.*?)```", text, re.S):
        wid, body = m.groups()
        w = dict(facets=None, parts={}, rels=[], acts=[])
        for line in body.strip().splitlines():
            f = [x.strip() for x in line.split("|")]
            where = f"{wid} {f[0]}"
            if line.startswith("F "):
                f[0] = f[0][2:]
                for slot, val in zip(["time", "regime", "register", "realism", "determinism"], f):
                    for v in val.split(","):
                        check(slot, v, where)
                w["facets"] = f
            elif line.startswith("P "):
                pid = f[0][2:]
                slots = ["kind", "collectivity", "origin", "mark", "standing", "age", "gender",
                         "affiliation", "expertise", "position", "framing"]
                for slot, val in zip(slots, f[1:12]):
                    check(slot, val, where)
                w["parts"][pid] = dict(zip(slots + ["name"], f[1:13]))
            elif line.startswith("R "):
                a, rel, b = line[2:].split()
                check("relation", rel, where)
                w["rels"].append((a, rel, b))
            elif line.startswith("A"):
                num, mode, agent, act, instr, pats, bens, purp, mot, aim = f
                agents, agency = agent.rsplit(" ", 1)
                check("agency", agency, where)
                actleaf, _, means = act.partition(":")
                check("act", actleaf, where)
                for mm in (means.split("+") if means else ["none"]):
                    check("means", mm, where)
                for p in purp.split(","):
                    check("purpose", p, where)
                for p in mot.split(","):
                    check("motive", p, where)
                check("aim", aim, where)
                if agency != "intentional" and (purp, mot, aim) != ("not_applicable",) * 3:
                    errors.append(f"{where}: non-intentional agency needs not_applicable purpose/motive/aim")
                a = dict(num=num, mode=mode, agents=agents.split(",") if agents != "none" else [],
                         agency=agency, act=actleaf, means=means,
                         instr=[] if instr == "-" else instr.split(","),
                         patients=parse_people(pats, where, True),
                         bens=parse_people(bens, where, False),
                         purpose=purp.split(","), motive=mot.split(","), aim=aim)
                for pid in a["agents"] + a["instr"] + [p["id"] for p in a["patients"] + a["bens"]]:
                    if pid not in w["parts"]:
                        errors.append(f"{where}: unknown participant {pid}")
                w["acts"].append(a)
        works[wid] = w
    return works


def derive(wid, w):
    parts = w["parts"]
    name = lambda pid: parts[pid]["name"]
    victims, victimisers, punished = set(), set(), set()
    for a in w["acts"]:
        if a["agency"] != "intentional":
            continue
        for p in a["patients"]:
            if p["welfare"] == "-" and p["consent"] in NO_CONSENT and p["id"] not in a["agents"]:
                # a patient the story frames as villain is "punished", not a victim
                if parts[p["id"]]["framing"] == "villain":
                    punished.add(p["id"])
                    continue
                victims.add(p["id"])
                victimisers.update(a["agents"])
    # beings made or remade by a genetic act: created by create, or affected by modify
    made = {p["id"] for a in w["acts"] for p in a["patients"]
            if (a["act"] == "create" and p["role"] == "created")
            or (a["act"] == "modify" and p["role"] == "affected")}
    vv = sorted(v for v in victims & victimisers if v in made)
    creators = {ag for a in w["acts"] if a["act"] in {"create", "modify"} and a["agency"] == "intentional"
                and a["aim"] in {"achieved", "partly"} for ag in a["agents"]}
    backfire = sorted({c for c in creators for a in w["acts"] if a["agency"] == "intentional"
                       and set(a["agents"]) & made for p in a["patients"]
                       if p["id"] == c and p["welfare"] == "-"})
    gen_pats = [p for a in w["acts"] if a["agency"] == "intentional" and a["act"] in GENETIC_ACTS
                for p in a["patients"] if p["role"] in {"affected", "source"}
                and parts[p["id"]]["standing"] in {"person", "sentient", "contested"}]
    missing = sum(p["consent"] != "agreed" for p in gen_pats)
    why = set()
    for a in w["acts"]:
        losses = any(p["welfare"] == "-" for p in a["patients"])
        if a["agency"] == "accidental":
            why.add("accident")
        if a["agency"] != "intentional" or not losses:
            continue
        vic = any(p["consent"] in NO_CONSENT and p["welfare"] == "-"
                  and parts[p["id"]]["framing"] != "villain" for p in a["patients"])
        if "cruelty" in a["motive"] or ("fight" in a["purpose"] and vic):
            why.add("malice")
        orgs = [g for g in a["agents"]
                if parts[g]["affiliation"] in {"corporation", "military", "government"}]
        if orgs and set(a["purpose"]) & {"produce", "govern", "fight"} and vic:
            why.add("power_and_abuse")
    for a in w["acts"]:
        if a["act"] in {"create", "modify"} and set(a["motive"]) & {"curiosity", "status"} \
                and a["aim"] in {"achieved", "partly"}:
            later = w["acts"][w["acts"].index(a) + 1:]
            if any(any(p["welfare"] == "-" for p in b["patients"]) and
                   (b["agency"] == "accidental" or set(b["agents"]) & made) for b in later):
                why.add("hubris")
    pays = Counter(parts[v]["kind"] + "/" + parts[v]["origin"] for v in victims)
    gains = sorted({b["id"] for a in w["acts"] for b in a["bens"] + a["patients"] if b["welfare"] == "+"})
    branches = Counter(ACT_BRANCH[a["act"]] for a in w["acts"])
    print(f"\n{wid}  {len(w['acts'])} actions  branches {dict(branches)}")
    print("  victims:          ", ", ".join(name(v) for v in sorted(victims)) or "none")
    print("  punished villains:", ", ".join(name(v) for v in sorted(punished)) or "none")
    print("  victimisers:      ", ", ".join(name(v) for v in sorted(victimisers)) or "none")
    print("  created victim-victimiser:", ", ".join(name(v) for v in vv) or "none")
    print("  creator backfire: ", ", ".join(name(v) for v in backfire) or "none")
    print(f"  consent missing in genetic acts: {missing}/{len(gen_pats)}")
    print("  who pays (kind/origin):", dict(pays))
    print("  who gains:        ", ", ".join(name(g) for g in gains) or "none")
    print("  why things go wrong:", ", ".join(sorted(why)) or "nothing")
    return dict(victims=len(victims), missing=missing, gen=len(gen_pats), why=why)


def main():
    works = parse((HERE / "proposal.md").read_text())
    if errors:
        print("VALIDATION ERRORS:")
        for e in errors:
            print("  ", e)
    else:
        print(f"validated {len(works)} works, {sum(len(w['acts']) for w in works.values())} actions, "
              f"{sum(len(w['parts']) for w in works.values())} participants: all values in vocabulary")
    totals = [derive(wid, w) for wid, w in works.items()]
    leaf = Counter(a["act"] for w in works.values() for a in w["acts"])
    agency = Counter(a["agency"] for w in works.values() for a in w["acts"])
    cons = Counter(p["consent"] for w in works.values() for a in w["acts"] for p in a["patients"])
    print("\nact leaves:", dict(leaf.most_common()))
    print("agency:", dict(agency))
    print("consent:", dict(cons.most_common()))
    m = sum(t["missing"] for t in totals)
    g = sum(t["gen"] for t in totals)
    print(f"consent missing overall in genetic acts: {m}/{g}")
    print("why things go wrong:", dict(Counter(x for t in totals for x in t["why"])))
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
