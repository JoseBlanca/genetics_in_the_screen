"""Section 4, descriptive counts. Run python3 prometheus.py from any directory."""
from pathlib import Path
from collections import Counter
import csv
from html import escape
from xml.etree import ElementTree
out=Path(__file__).resolve().parent
v=out.parents[2]/'results/why_they_fear_us/v1'
def read(p):
    with p.open() as f:return list(csv.DictReader(f))
rows=[r for r in read(v/'inputs/harm_cells.csv') if r['counted']=='yes' and r['cell']=='genetic_technology']
therapy={r['imdb_id'] for r in read(out.parent/'genetic_therapy/settled.csv') if r['therapy']!='not_shown'}
assert len(rows)==len({(r['imdb_id'],r['unit']) for r in rows})==665 and len(therapy)==106
summary=[]
for label,sub in [('All',rows),('Without therapy works',[r for r in rows if r['imdb_id'] not in therapy])]:
    c=Counter()
    for r in sub:
        h=set(r['harm'].split('|'))
        s='sought' in h
        u=bool(h & {'accepted','unforeseen'})
        c.update({'sought':s,'not_sought':u,'both':s and u,'neither':not(s or u)})
    summary.append([label,len({r['imdb_id'] for r in sub}),len(sub),*[c[k] for k in ('sought','not_sought','both','neither')]])
print(summary)
with (out/'prometheus_counts.csv').open('w',newline='') as f:
    csv.writer(f).writerows([['sample','works','storylines','intended','not_sought','both','neither'],*summary])
totals={r['kind']:int(r['n_stories_with']) for r in read(v/'harm_problems/harm_counts.csv') if r['cell']=='genetic_technology' and r['harm_counted']=='harm'}
assert summary[0][3:5]==[totals['sought'],totals['not_sought']]
checks={(r['problem'],r['kind']):int(r['n_stories_with']) for r in read(v/'harm_problems/problem_counts.csv') if r['cell']=='genetic_technology'}
marks=[dict(x.split(':') for x in r['problems'].split('|') if ':' in x) for r in rows]
ink='#182E46';grey='#425D72';blue='#376B9D';red='#B24C32';pale='#CBD6E1'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="885" viewBox="0 0 1040 885"><title>Harm and warnings in 665 storylines involving genetic applications</title>']
def box(x,y,w,h,col):svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/>')
def text(x,y,s,size=18,b=400,col=ink):svg.append(f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="{b}" fill="{col}">{escape(s)}</text>')
box(0,0,1040,885,'white')
text(30,46,'What can go wrong when genetic knowledge is put to use?',28,700)
text(30,81,'665 storylines from 509 works. Bars show the share of storylines in each category.',18,400,grey)
text(30,134,'A    Was harm to people intended?',22,700)
for j,(label,n,col) in enumerate([('Harm not sought',totals['not_sought'],blue),('Intended harm',totals['sought'],red)]):
    y=160+48*j;text(30,y+22,label,19);box(320,y,560,30,'#EFF3F6');box(320,y,n/665*560,30,col);text(900,y+22,f'{n/665:.0%} ({n})',18,700)
text(30,273,f"Both occurred in {summary[0][5]} storylines. Harm not sought includes unforeseen harm and harm accepted as a cost.",16,400,grey)
box(30,302,975,1,pale)
text(30,343,'Selected warnings and the harm linked to them',22,700)
for x,col,label in [(30,blue,'Harm not sought'),(290,red,'Intended harm'),(555,pale,'No clear attribution')]:
    box(x,367,16,16,col);text(x+24,381,label,17)
for y,heading,items in [(433,'B    Dangers of losing control',[('A5','People turned into monsters'),('A6','Flawed or untested interventions'),('A7','Creations turning on their makers')]),(627,'C    Dangers of exercising control',[('B3','Living beings made into weapons'),('B4','Beings as property or spare parts'),('B1','People bred to serve the powerful')])]:
    text(30,y,heading,21,700)
    for j,(k,label) in enumerate(items):
        t=y+20+j*44; x=365; freq=Counter(m[k] for m in marks if k in m)
        vals=[freq['unforeseen']+freq['accepted'],freq['sought'],freq['no_kind']]
        n=sum(vals)
        assert [*vals,n]==[checks[k,h] for h in ('not_sought','sought','no_kind','any')]
        text(30,t+20,label)
        for z,col in zip(vals,[blue,red,pale]):
            w=z/665*2600;box(x,t,w,27,col);x+=w
        text(900,t+20,f'{n/665:.1%} ({n})',17,700)
text(30,805,'B and C use an expanded scale. Each warning counts once per storyline. Where several harms occur, the',16,400,grey)
text(30,829,'most deliberate determines the colour. Grey includes warnings voiced without any corresponding harm shown.',16,400,grey)
text(30,853,'Warnings can overlap. Their grouping reflects our interpretation of the stories.',16,400,grey)
p=out/'prometheus.svg';p.write_text('\n'.join(svg+['</svg>']));ElementTree.parse(p)
