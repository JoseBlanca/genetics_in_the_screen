"""Move the settled `other` warnings with the two shared sentences to F3 and F4 (runs/medical/decisions.md, 19).

    uv run runs/nature_applied/move_nature_warnings.py

The curator made both dangers warnings of their own on 2026-12-29, after `run_p` and `run_q` were settled with the
sentences under `other`, word for word. Only the code and its free sentence change. Settling those runs again would undo
it: then run this again. Stops, with nothing written, if the entries found are not the 26 expected.
"""

import json
from pathlib import Path

CODINGS = Path(__file__).resolve().parents[1] / "shared/codings"
CODES = {
    "What people release, grow or disturb in nature will get out of hand, and it will harm or kill": "F3",
    "The way the land is worked, or the remedy against pests, will poison or exhaust the land and harm those who live "
    "from it": "F4",
}
EXPECTED = {"F3": 14, "F4": 12}  # counted in the settled files of both runs, 2026-12-29


def main() -> None:
    moved = dict.fromkeys(EXPECTED, 0)
    changed = {}
    for path in sorted(CODINGS.glob("*/warnings.json")):
        coding = json.loads(path.read_text(encoding="utf-8"))
        for entry in coding["entries"]:
            code = CODES.get(entry["other_warning"].rstrip("."))
            if code is None:
                continue
            if "nature_practice" not in entry["field"]:
                msg = f"{path}: {code} on an entry that is not of nature_practice"
                raise ValueError(msg)
            entry |= {"warning": code, "other_warning": "not_applicable"}
            moved[code] += 1
            changed[path] = coding
    if moved != EXPECTED:
        msg = f"expected {EXPECTED}, found {moved}"
        raise ValueError(msg)
    for path, coding in changed.items():
        path.write_text(json.dumps(coding, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"moved {moved} in {len(changed)} works")


if __name__ == "__main__":
    main()
