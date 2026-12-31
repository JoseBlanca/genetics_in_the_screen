"""Print the first characters of the first page of each document. usage: head.py N URL..."""
import re,sys,io
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[4]/"code"))
from webget import get,get_text
import pypdf
n=int(sys.argv[1])
for u in sys.argv[2:]:
    b=get(u)
    t=pypdf.PdfReader(io.BytesIO(b)).pages[0].extract_text() if b[:4]==b"%PDF" else get_text(u)
    print("==",u[-60:],"|",re.sub(r"\s+"," ",t)[:n],"\n")
