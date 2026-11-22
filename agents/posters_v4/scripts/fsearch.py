from tools import *
import sys
for site in sys.argv[2].split(","):
    for q in sys.argv[1].split("|"):
        try:
            hits = search(site, q, ns="6", limit=15)
        except Exception as e:
            print(site, q, "ERR", e); continue
        print("==", site, q)
        for h in hits: print("   ", h)
