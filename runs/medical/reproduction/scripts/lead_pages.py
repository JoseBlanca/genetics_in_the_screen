"""Read single Wikipedia pages of doubtful titles. Usage: lead_pages.py LIST OUT ; LIST lines: id|page title|lang.

Prints the sentences with a word on conception, or the start of the page when none has one.
"""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path.insert(0, str(R / "code"))
from webget import get  # noqa: E402
RX = re.compile(r"vitro|vitro|insemin|besamung|befruchtung|surroga|mère porteuse|porteuse|leihm|loués?|barriga|vientre|alquil|lloguer|embri|embry|éprouvette|probeta|proveta|retort|provetta|tüp|tabung|سترون|رحم|אינוויטרו|הפרי|пробір|сурогат|суррог|ЭКО|steril|stéril|infertil|unfruchtb|concei|zwanger|fertili|hamil|mandul|taşıyıcı|sperm|donneur|utero|womb|clon", re.I)
out = open(sys.argv[2], "w")
for line in Path(sys.argv[1]).read_text().splitlines():
    if not line.strip(): continue
    i, t, l = line.split("|"); l = l.split("/")[0]
    try:
        d = json.loads(get(f"https://{l}.wikipedia.org/w/api.php", {"action": "query", "format": "json", "formatversion": 2, "prop": "extracts", "explaintext": 1, "redirects": 1, "titles": t}))
        x = d["query"]["pages"][0].get("extract", "MISSING")
    except Exception as e: x = "ERROR " + repr(e)[:100]
    ss = [s.strip() for s in re.split(r"(?<=[.!?؟])\s+|\n", x) if RX.search(s)]
    out.write(f"## {i}|{t}|{l}\n" + (" / ".join(s[:330] for s in ss[:7]) if ss else "-- " + x[:500].replace("\n", " ")) + "\n")
