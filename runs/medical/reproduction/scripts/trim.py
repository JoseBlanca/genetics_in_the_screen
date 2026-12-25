"""Drop figurative "surrogate father/figure" lines and infobox noise from wiki_works.txt. Usage: trim.py DIR"""
import re, sys
from pathlib import Path
D = Path(sys.argv[1]); keep = []; fig = []
real = re.compile(r"surrogacy|surrogate pregn|inseminat|vitro|\bIVF\b|sperm|donor|donation|fertility|tube|womb|uterus|embryo|ectogen|clinic|carry|impregnat|hire", re.I)
for l in (D / "wiki_works.txt").read_text().split("\n"):
    head, _, body = l.partition("| [")
    parts = [p for p in ("[" + body).split(" ¶ ") if not re.match(r"(\[\w+\] )?\|? ?(name|image|caption|title\d*|native_name|alt|Surrogacy|\*Surrogacy)\b.*=", p.strip())]
    b = " ¶ ".join(parts)
    langs = set(re.findall(r"\[(\w\w)\] ", b))
    if langs <= {"en"} and "surrog" in b.lower() and not real.search(re.sub(r"surrogate", "", b)):
        fig.append(head + "| " + b[:160]); continue
    keep.append(head + "| " + b)
(D / "keep.txt").write_text("\n".join(keep)); (D / "fig.txt").write_text("\n".join(fig))
print(len(keep), len(fig))
