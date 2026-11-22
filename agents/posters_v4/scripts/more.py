from tools import *
import sys
pages = sys.argv[1].split("|")
site = sys.argv[2] if len(sys.argv) > 2 else "en"
for t in pages:
    try:
        fs = page_files(site, t)
    except Exception as e:
        print(t, "ERR", e); continue
    print("==", t)
    for f in fs:
        if f[0].lower().endswith(".svg") and f[1] < 200: continue
        if any(k in f[0] for k in ("Commons-logo", "Wikiquote", "Symbol_", "Ambox", "Question_book", "Edit-clear", "Crystal_Clear", "Folder_Hexagonal", "Nuvola", "Wiktionary", "Padlock", "Increase", "Decrease", "Steady", "Flag_of")): continue
        print("   %.2f %dx%d %s" % (f[2]/f[1], f[1], f[2], f[0][:90]))
