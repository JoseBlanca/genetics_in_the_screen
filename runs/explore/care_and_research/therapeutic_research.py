"""Exploratory subset of R003. Count subjects only on acts explicitly aimed at healing or relief."""
import sys,csv,json
from collections import Counter
from pathlib import Path
out=Path(__file__).resolve().parent
src=out.parent/'why_research_negative'
sys.path.insert(0,str(src))
from problems import describe
rows=[]
for r in csv.DictReader((src/'cases.csv').open()):
    field=r['field']
    if field not in ('genetic','medical') or r['no_act']=='yes':continue
    base=out.parents[2]/('works' if field=='genetic' else 'runs/shared')/'codings'/r['imdb_id']
    files=[json.loads((base/(k+'.json')).read_text()) for k in ('facts','conflicts','warnings')]
    research=set(map(int,r['research_acts'].split('|')))
    full=describe(*files,research)
    assert all(full[k]==(r[k]=='yes') for k in ('harm_subject','violated'))
    chosen=[a['order'] for a in files[0]['actions'] if a['order'] in research and a['success']!='stopped' and set(a['purpose']) & {'heal','relieve'}]
    if chosen:
        d=describe(*files,chosen)
        rows.append((field,r['imdb_id'],'|'.join(map(str,chosen)),d['harm_subject'],d['violated']))
with (out/'therapeutic_research.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['field','id','acts','harm_subject','violated']);w.writerows(rows)
print(Counter((a,d,e) for a,b,c,d,e in rows))
