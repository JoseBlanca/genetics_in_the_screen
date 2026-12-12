"""Plan stage 3 of the codification study: the check run of the documents revised after stage 2
(curator, 2026-12-12).

A small run, aimed at what the revisions changed, before the documents are used on the rest of
the corpus. All its works were coded in stage 2, so each new coding can be compared with the old
one. The works are chosen by hand, in four groups:

- **target**: works where stage 2 went wrong in a way a revision addresses. The derived value
  differed from the coder's reading, or the site says `mixed` and the derivation did not. All are
  out of sample: no document the agents read names them, with the exceptions marked `ex`.
- **units**: the series with several genetic stories, for the new unit and pooling rules.
- **compliance**: works the revised documents now cite as worked readings, to check that the coders
  apply them (in sample by design).
- **control**: works where stage 2's derived value, the coder's reading and the site agreed, and no
  revision should change them.

Ten out-of-sample works are drawn at random (seeded) for a second coding by B1 and B2: nine target
works and one series coded in units. One pair of
tension analysts reads all the works, then one adjudicator. Writes `stage3/plan.json` and
`stage3/plan.md`.

    uv run agents/codification/study/plan_stage3.py
"""
import json
import random
import re
from pathlib import Path

import plan_stage2 as P

HERE = Path(__file__).resolve().parent
SEED = 20261214
N_RELIABILITY = 10

GROUPS = {
    "target": {
        "tt6078822": "The Escape (2016): one endorsed act made it positive; read neutral; site mixed",
        "tt0660911": "NightMan: a cure framed genetically; derived positive, read neutral (biological agents)",
        "tt0708912": "In the Flesh: a genetic disguise; derived mixed, read neutral",
        "tt0080933": "Island Claws: lab tinkering as one cause; derived negative, read neutral",
        "tt20562862": "Bigfoot vs Krampus: declining to re-clone for love; derived negative, read neutral",
        "tt0500236": "Children of Auron: sympathetic cloning abused by a villain; derived mixed, read positive",
        "tt8589698": "TMNT: Mutant Mayhem: the mutagen gives the heroes life; derived negative, read mixed",
        "tt0275847": "Lilo & Stitch: sympathy for the creature; derived negative, read mixed; site mixed",
        "tt2234222": "Orphan Black: site mixed, derived negative",
        "tt0090293": "Warning Sign: a drug antidote coded as a genetic create; site mixed",
        "tt4981310": "Limitless: investigative steps piled up as -1 (exposing a programme)",
        "tt0130423": "The Third Twin: site mixed, derived negative",
        "tt0708767": "Rightful Heir: one condemned concealment decided; read neutral; site mixed",
    },
    "units": {
        "tt0118480": "Stargate SG-1: two arcs, a season arc and episodes (pooling by unit)",
        "tt0374455": "Stargate Atlantis: arc and episodes; heroes' routine genetic medicine",
        "tt0388629": "One Piece: two arcs, no stand-alone episodes; a good scientist (Egghead)",
    },
    "compliance": {
        "tt6806448": "Hobbs & Shaw: practitioners by their work, not their character",
        "tt9005184": "Dual: an evasion done for another end points 0",
        "tt13721828": "The Witch: Part 2: killing an escaped subject keeps the programme going",
    },
    "control": {
        "tt3967856": "Okja: negative, all agree",
        "tt3847626": "Code of a Killer: positive, all agree",
        "tt0751137": "The X-Files \"Home\": neutral, all agree",
        "tt1334260": "Never Let Me Go: negative, all agree",
    },
}
# short names by which the documents cite works (named_in_docs looks for full titles only)
ALIASES = {"tt6806448": ["Hobbs & Shaw"], "tt9005184": ["Dual"], "tt13721828": ["The Witch: Part 2"],
           "tt0388629": ["One Piece"], "tt0708767": ["Rightful Heir"], "tt0275847": ["Lilo & Stitch"],
           "tt8589698": ["TMNT", "Mutant Mayhem"], "tt0374455": ["Stargate Atlantis"],
           "tt0118480": ["Stargate SG-1", "SG-1"], "tt0500236": ["Children of Auron"],
           "tt4981310": ["Limitless"], "tt0090293": ["Warning Sign"], "tt0130423": ["Third Twin"]}
DOCS = P.DOCS


def cited(i):
    """The documents the agents read that name the work, by full title or a short name."""
    found = set(P.named_in_docs(i))
    for d in DOCS:
        tx = re.sub(r"\s+", " ", (P.COD / d).read_text())
        for k in ALIASES.get(i, []):
            if re.search(r'[*"]' + re.escape(k) + r'[*",;:)]', tx):
                found.add(d)
    return sorted(found)


def stage2_values(i):
    """Stage 2 derived values and readings for the work, by coder."""
    out = {}
    for f in sorted((HERE / "stage2").glob(f"[AB]*/{i}.judgements.json")):
        j = json.loads(f.read_text())
        out[f.parent.name] = {"derived": j["derived"].get("overall_portrayal"),
                              "reading": (j.get("analyst_reading") or {}).get("value")}
    return out


def main():
    works = [i for g in GROUPS.values() for i in g]
    assert len(works) == len(set(works))
    group = {i: g for g, d in GROUPS.items() for i in d}
    named = {i: cited(i) for i in works}
    # out-of-sample target works, and one series coded in units (two would overload B1 and B2)
    pool = sorted(i for i in works if not named[i] and group[i] == "target")
    upool = sorted(i for i in works if not named[i] and group[i] == "units")
    rng = random.Random(SEED)
    reliability = rng.sample(pool, N_RELIABILITY - 1) + rng.sample(upool, 1)
    reliability = sorted(reliability, key=lambda i: (P.title_rec(i)["year"], i))

    # three A coders; the series with units are heavy, one to each coder
    a = P.deal(works, 3)
    for k, b in enumerate(a):
        units = [i for i in b if group[i] == "units"]
        if len(units) > 1:
            for i in units[1:]:
                tgt = next(x for x in a if not any(group[y] == "units" for y in x))
                b.remove(i)
                tgt.append(i)
    coders = {f"A{k + 1}": sorted(b, key=lambda i: (P.title_rec(i)["year"], i)) for k, b in enumerate(a)}
    half = (len(reliability) + 1) // 2
    coders["B1"], coders["B2"] = reliability[:half], reliability[half:]
    tension = {"b1": {"analysts": ["T1", "T2"], "adjudicator": "J",
                      "works": sorted(works, key=lambda i: (P.title_rec(i)["year"], i))}}

    plan = {"seed": SEED, "works": len(works), "frozen_documents": {
                "1_foundations.md": "Units revised after stage 2", "2_facts.md": "draft 13",
                "3_judgements.md": "draft 10", "6_tensions.md": "draft 13",
                "pilot/tension_sheet.md": "revised after stage 2"},
            "groups": {i: group[i] for i in works}, "why": {i: GROUPS[group[i]][i] for i in works},
            "reliability": reliability, "named_in_documents": {i: d for i, d in named.items() if d},
            "origin": {i: group[i] for i in works}, "stage2": {i: stage2_values(i) for i in works},
            "coders": coders, "tension_batches": tension}
    out = HERE / "stage3"
    out.mkdir(exist_ok=True)
    (out / "plan.json").write_text(json.dumps(plan, indent=1, ensure_ascii=False))

    L = ["# Stage 3 plan: the check run of the documents revised after stage 2", "",
         f"Made by `plan_stage3.py` (seed {SEED}). {len(works)} works, all coded in stage 2, in four "
         "groups (target, units, compliance, control: see the script). Each is coded once by A1, A2 "
         f"or A3; {len(reliability)} out-of-sample works are coded again by B1 and B2. T1 and T2 read "
         "all of them; J adjudicates.", "",
         "Marks: **R** reliability · **ex** named in a document the agents read (not out of sample).", ""]

    def row(i):
        s2 = "; ".join(f"{k} {v['derived']}/{v['reading']}" for k, v in stage2_values(i).items())
        m = ", ".join(x for x in ("R" if i in reliability else "", "ex" if named[i] else "") if x)
        return f"| {i} | {P.label(i)} | {P.title_rec(i)['year']} | {group[i]} | {s2} | {m} |"

    L += ["## Works", "", "| IMDb | Work | Year | Group | Stage 2 derived/reading | Marks |",
          "|---|---|---|---|---|---|"] + [row(i) for i in sorted(works, key=lambda i: (group[i], i))] + [""]
    L += ["## Why each work", ""] + [f"- {i} ({group[i]}): {GROUPS[group[i]][i]}" for i in works] + [""]
    L += ["## Coders", ""]
    for ag, ids in coders.items():
        L += [f"- **{ag}** ({len(ids)}): " + ", ".join(f"{P.label(i)} ({i})" for i in ids)]
    L += ["", "## Tensions", "", f"T1 and T2 read all {len(works)} works; J adjudicates.", ""]
    (out / "plan.md").write_text("\n".join(L) + "\n")
    print(f"{len(works)} works; coders " + ", ".join(f"{k} {len(v)}" for k, v in coders.items())
          + f"; reliability pool {len(pool)}; named {sum(1 for d in named.values() if d)}")


if __name__ == "__main__":
    main()
