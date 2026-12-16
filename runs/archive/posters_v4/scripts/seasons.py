import json
from tools import *
T = ["Doctor Who season 12","Doctor Who season 18","Doctor Who season 21","Doctor Who season 22","Doctor Who series 1","Doctor Who series 2","Doctor Who series 3","Doctor Who series 4","Doctor Who series 12",
"Genesis of the Daleks","The Two Doctors","The Leisure Hive","Resurrection of the Daleks",
"Red Dwarf III","Red Dwarf IV","Red Dwarf VI","Red Dwarf XI",
"Star Trek: The Next Generation season 2","Star Trek: The Next Generation season 3","Star Trek: The Next Generation season 4","Star Trek: The Next Generation season 6","Star Trek: The Next Generation season 7",
"Star Trek: Deep Space Nine season 1","Star Trek: Deep Space Nine season 2","Star Trek: Deep Space Nine season 4",
"Star Trek: Voyager season 2","Star Trek: Voyager season 3","Star Trek: Voyager season 6","Star Trek: The Original Series season 1",
"Stargate SG-1 season 5","Stargate SG-1 season 6","Stargate SG-1 season 7","Stargate Atlantis season 1","Stargate Atlantis season 2","Stargate Atlantis season 3",
"Fringe season 1","Fringe season 3","Fringe season 4","Fringe season 5","Family Guy season 8","Family Guy season 9","Futurama season 4",
"South Park season 1","South Park season 5","The Simpsons season 25","Smallville season 10","Angel season 5","Adventure Time season 4","Gravity Falls season 1",
"Black Mirror series 7","Ugly Americans","Batman: The Animated Series","Captain Scarlet and the Mysterons","Rite of Passage (Stargate SG-1)","Metamorphosis (Stargate SG-1)",
"Conviction (Angel)","Midnight (Fringe)","The Hot Zone (TV series)"]
res = {}
for i in range(0, len(T), 50):
    chunk = T[i:i+50]
    data = api("en", {"action": "query", "redirects": "1", "prop": "pageimages", "piprop": "thumbnail|name", "pithumbsize": "500", "pilicense": "any", "titles": "|".join(chunk)})
    q = data["query"]; final = {t: t for t in chunk}
    for key in ("normalized", "redirects"):
        for m in q.get(key, []):
            for t, cur in final.items():
                if cur == m["from"]: final[t] = m["to"]
    byt = {p["title"]: p for p in q["pages"]}
    for t in chunk:
        p = byt.get(final[t], {})
        th = p.get("thumbnail")
        print(t, "->", final[t], "|", ("MISSING" if p.get("missing") else ""), (p.get("pageimage"), th["width"], th["height"]) if th else None)
