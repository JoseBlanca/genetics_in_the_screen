"""Blindness check from the agents' tool calls: print every path reference an agent's rules forbid.

    uv run blindness.py <stage folder> <tasks folder>   (the stage folder holds agents.json: agent ->
                                                          task id; the transcripts are <tasks folder>/<id>.output)
Stage 3 agents must also not read the stage 2 codings of the same works.
"""
import json, re, sys
from pathlib import Path
S = Path(sys.argv[1]); TASKS = Path(sys.argv[2]); stage = S.name; agents = json.loads((S / "agents.json").read_text())
CODER_BAN = ["5_prototypes", "6_tensions", "atom_ideas", "4_analysis", "tension_sheet", "tension_rules", "tension_format", "compute_tensions"]
ALL_BAN = ["data/titles", "source_data", "round2", "prototype_test", "proposal_", "codification_draft3", "study/stage1/", "study/stage1b", "stage2_stopped"]
ALL_BAN += [f"study/{s}" for s in ("stage2/", "stage2\"", "stage2'") if not stage.startswith("stage2")] + ["curator_reading"]
TJ_BAN = ["1_foundations", "2_facts", "3_judgements", "rulings.md", "pilot/format.md", "5_prototypes", "6_tensions", "atom_ideas", "tension_rules", "compute_tensions"]
def inputs(aid):
    for line in open(TASKS / f"{aid}.output"):
        try: d = json.loads(line)
        except Exception: continue
        m = d.get("message")
        if isinstance(m, dict) and isinstance(m.get("content"), list):
            for x in m["content"]:
                if isinstance(x, dict) and x.get("type") == "tool_use":
                    yield x["name"], json.dumps(x["input"])
for ag, aid in agents.items():
    hits = set(); n = 0
    if ag.startswith("J"):
        batch = ag.split("-b")[1] if "-b" in ag else None
        allowed_dirs = {ag} | ({f"T1-b{batch}", f"T2-b{batch}"} if batch else {"T1", "T2"})
    else:
        allowed_dirs = {ag}
    for name, txt in inputs(aid):
        n += 1
        bans = ALL_BAN + (CODER_BAN if ag[0] in "AB" else TJ_BAN)
        for b in bans:
            if b in txt: hits.add(f"{name}: {b} :: {txt[:160]}")
        for other in re.findall(stage + r"/([A-Z][\w-]*)/", txt):
            if other not in allowed_dirs: hits.add(f"{name}: other folder {other} :: {txt[:160]}")
        for sp in re.findall(r"scratchpad/([A-Za-z0-9_.*-]+)", txt):
            if sp != ag: hits.add(f"{name}: scratchpad/{sp} :: {txt[:160]}")
        if re.search(r"(grep|find|ls|rg)\b[^|;]*agents/codification/?(\s|\"|$)", txt): hits.add(f"{name}: broad command :: {txt[:200]}")
    print(f"## {ag}: {n} tool calls, {len(hits)} flags")
    for h in sorted(hits): print("  -", h)
