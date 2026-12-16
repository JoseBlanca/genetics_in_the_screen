"""List images on given articles: site|Title;site|Title ..."""
import sys
from tools import *
for spec in sys.argv[1].split(";"):
    site, t = spec.split("|", 1)
    try:
        fs = page_files(site, t)
    except Exception as e:
        print("ERR", spec, e); continue
    print("==", spec, len(fs))
    for f in fs:
        print("   %.2f %dx%d %s" % (f[2]/f[1], f[1], f[2], f[0]))
