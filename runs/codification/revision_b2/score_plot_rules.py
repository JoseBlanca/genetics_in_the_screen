"""Score plot_moves' rules against the readers' marks. usage: score.py CODINGS [half]"""
import sys,csv,importlib.util,json
from pathlib import Path
from collections import Counter
R=Path('/Users/jose/analyses/film_and_genetics')
src=Path(sys.argv[2]) if len(sys.argv)>2 else R/'code/analysis/plot_moves.py'
sp=importlib.util.spec_from_file_location('pm',src); pm=importlib.util.module_from_spec(sp); sys.modules['pm']=pm; sp.loader.exec_module(pm)
half=sys.argv[3] if len(sys.argv)>3 else 'all'
marks={(r['imdb_id'],r['story'],r['move']):r['mark'] for r in csv.DictReader(open(R/'results/plots/story_moves.csv'))}
works={w.imdb_id:w for w in pm.read_works(Path(sys.argv[1]),R/'results/codings/works.csv')}
import hashlib
side=lambda i:'dev' if int(hashlib.md5(i.encode()).hexdigest(),16)%2 else 'test'
T=Counter();tot=Counter()
st=sorted({k[:2] for k in marks if half in('all',side(k[0]))})
for i,u in st:
  f=pm.find_moves(works[i],u)
  for m in {k[2] for k in marks}:
    k=marks[i,u,m]
    if k=='unsure' : continue
    T[m,k=='yes',m in f]+=1
order=list(pm.Move)+[m for m in {k[2] for k in marks} if m not in set(pm.Move)]
print(len(st),'stories'); 
for m in order:
  a,b,c=T[m,True,True],T[m,True,False],T[m,False,True]; tot['a']+=a;tot['b']+=b;tot['c']+=c
  print(f"{m:22} yes {a+b:3} found {a:3} missed {b:3} extra {c:3}")
a,b,c=tot['a'],tot['b'],tot['c']; print(f"ALL recall {a/(a+b):.2f} precision {a/(a+c):.2f}")
