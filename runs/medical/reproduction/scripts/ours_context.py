"""Sentences on assisted reproduction in our own entries and dossiers -> work/ours_context.jsonl"""
import json,glob,re
from pathlib import Path
R=Path(__file__).resolve().parents[4]; O=Path(__file__).resolve().parents[1]/"work"
strong=re.compile(r"in[- ]vitro|\bivf\b|test[- ]tube (?:bab|child|birth|hum)|inseminat|\bsperm|egg (?:don|bank)|donor[- ]conce|surroga(?:cy|te (?:moth|pregn|birth|womb))|surrogates?\b|(?:artificial|synthetic|mechanical) (?:womb|uter|gestat)|embryo|ectogen|fertility|fertili[sz](?:ed|ation|ing)|incubat(?:or|ion)|gestat|\bwombs?\b|decant|grown in (?:tanks|vats)|\bvats?\b|birthing",re.I)
n=0
with open(O/"ours_context.jsonl","w") as out:
    for p in sorted((R/"works/entries").glob("*.json")):
        e=json.load(open(p)); i=e["imdb_id"]
        def g(k):
            v=e.get(k); 
            return v["en"]["text"] if isinstance(v,dict) and isinstance(v.get("en"),dict) else ""
        text=g("plot")+"\n"+g("genetics_summary")
        dos=""
        for d in (R/f"works/dossiers/{i}.md",R/f"works/dossiers/{i}.enrichment.md"):
            if d.exists(): dos+=d.read_text()+"\n"
        th=e["themes"]["values"] if isinstance(e["themes"],dict) and isinstance(e["themes"].get("values"),list) else []
        def sents(t): return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n",t) if strong.search(s)]
        a,b=sents(text),sents(dos)
        if a or b or "donor_conception" in th:
            n+=1
            out.write(json.dumps({"id":i,"title":e["title"]["en"],"year":e["year"],"type":e["type"],"dc":"donor_conception" in th,"entry":a,"dossier":b},ensure_ascii=False)+"\n")
print(n)
