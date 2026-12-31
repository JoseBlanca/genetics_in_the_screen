"""Rebuild draft panels with python3 figures.py. Counts are unweighted works."""
from pathlib import Path
from html import escape
from math import sqrt
import csv, collections, xml.etree.ElementTree as ET
out=Path(__file__).resolve().parent
def read(path):
    with (out/path).open() as f: return list(csv.DictReader(f))
def keyed(path,key): return {r[key].strip():r for r in read(path)}
fields={r['bar']:r for r in read('../cross_field/figure_counts.csv') if r['figure']=='fields'}
g=keyed('../genetic_therapy/counts.csv','works')
pairs={'Medicine':(fields['Clinical medicine'],fields['Medical research'])}
for name in ['Psychology','Psychiatry']:
    s=keyed('../../'+name.lower()+'_split/private/results/counts.csv','group')
    pairs[name]=s['care'],s['experiment']
pairs['Genetics']=g['genetic therapy'],fields['Genetic research']
cats=['negative','mixed','neutral','positive']
def counts(r):
    v=[int(r[k]) for k in cats]
    assert sum(v)==int(r.get('n',r.get('works')))
    return v
raw=read('../genetic_therapy/settled.csv')
for k,r in g.items():
    if k.startswith('result: '):
        c=collections.Counter(w['therapy'] for w in raw if w['result']==k.split()[-1])
        assert counts(r)==[c[t] for t in cats]
ink='#182E46'; muted='#496174'; blue='#2465A4'; orange='#A44422'
colors=['#AE4035','#F1BC5D','#D8E1E9','#10766B']
def rect(x,y,w,h,c): a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
def txt(x,y,s,size=17,c=ink,b=400,align='start'):
    a.append(f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" fill="{c}" font-weight="{b}" text-anchor="{align}">{escape(str(s))}</text>')
def start(h,title,sub):
    global a
    a=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="{h}" viewBox="0 0 1040 {h}"><title>{escape(title)}</title>']
    rect(0,0,1040,h,'white');txt(30,43,title,29,ink,700);txt(30,74,sub,17,muted)
def save(file):
    s='\n'.join(a+['</svg>']);ET.fromstring(s);(out/(file+'.svg')).write_text(s)
def legend(y):
    for j,k in enumerate(cats):
        x=285+161*j; rect(x,y-13,15,15,colors[j]);txt(x+22,y,k.title(),16)
data=[]
def bar(group,y,label,r):
    v=counts(r);n=sum(v);data.append([group,label,n,*v])
    txt(30,y+6,label,17);txt(262,y+6,n,16,muted,400,'end')
    x=285
    for j,k in enumerate(v):
        w=720*k/n
        rect(x,y-16,w,32,colors[j])
        if w>=43:txt(x+w/2,y+6,f'{k/n:.0%}',16,'white' if j in [0,3] else ink,700,'middle')
        x+=w
def barhead(y):
    txt(262,y,'n',16,muted,700,'end');legend(y)
def combine(key):
    vals={}
    for f in ['psychology','psychiatry']:
        for r in read('../../'+f+'_split/private/results/settled.csv'):
            if r[key] in cats:
                assert vals.setdefault(r['imdb_id'],r[key])==r[key]
    return dict(collections.Counter(vals.values()),works=len(vals))
pairs={'Medicine':pairs['Medicine'],'Psychology and psychiatry':(combine('care'),combine('experiment')),'Genetics':pairs['Genetics']}
start(865,'Research and therapeutic applications on screen','Each activity is rated separately. A work can appear in both groups.')
txt(30,119,'A    How often is the portrayal negative?',21,ink,700)
for x,t,col in [(615,'Therapeutic use',blue),(830,'Research',orange)]:txt(x,119,t,17,col,700)
for t in range(0,101,20):
    x=285+4.6*t;rect(x,160,1,206,'#D6E0E7');txt(x,151,str(t)+'%',14,muted,400,'middle')
for j,(name,rs) in enumerate(pairs.items()):
    y=191+j*71;txt(30,y+6,name,17,ink,700)
    for i,r in enumerate(rs):
        v=counts(r);n=sum(v);p=v[0]/n;z=1.96;d=1+z*z/n;m=(p+z*z/(2*n))/d;h=z*sqrt(p*(1-p)/n+z*z/(4*n*n))/d
        c=[blue,orange][i];yy=y-12+i*24;x=285+p*460
        rect(285+(m-h)*460,yy-1,920*h,2,c)
        if i:rect(x-6,yy-6,12,12,c)
        else:a.append(f'<circle cx="{x}" cy="{yy}" r="6" fill="{c}"/>')
        txt(780,yy+5,f'{p:.0%}   ({v[0]}/{n})',17,c,700)
txt(30,399,'Lines show 95% Wilson intervals. Psychology and psychiatry include experiments and care assessed separately',16,muted)
txt(30,422,'from imposed treatment. One shared work is counted once for care. No work appears in both experiment samples.',16,muted)
rect(30,448,975,1,'#C4D0DC')
txt(30,490,'B    How often is research portrayed negatively when subjects are harmed or consent is violated?',20,ink,700)
txt(30,524,'Each column describes what the story shows about research subjects.',17,muted)
cases=read('../why_research_negative/cases.csv')
for j,(h,v) in enumerate([('yes','no'),('no','yes'),('yes','yes'),('no','no')]):
    x=276+184*j
    txt(x+88,573,['Harm','Consent violation','Both','Neither'][j],16,ink,700,'middle')
    for i,k in enumerate(['medical','mental','genetic','films']):
        y=594+i*44
        if not j:txt(30,y+24,['Medicine','Psychology and psychiatry','Genetics','Genetics, films only'][i],17,ink,700 if i!=3 else 400)
        group={'mental':['psychological','psychiatric'],'films':['genetic']}.get(k,[k])
        sub=[r for r in cases if r['field'] in group and (k!='films' or r['medium']=='film') and r['no_act']=='no' and r['harm_subject']==h and r['violated']==v]
        n=len(sub);neg=sum(r['portrayal']=='negative' for r in sub)
        rect(x,y,176,37,'#f1f3f5')
        if n>=10:rect(x,y,176*neg/n,37,'#f6c6b8')
        txt(x+88,y+25,(f'{neg/n:.0%}   ' if n>=10 else '')+f'{neg}/{n}',17,ink,600,'middle')
txt(30,799,'Consent violations include coercion, deception or failure to inform. “Neither” includes missing evidence.',16,muted)
txt(30,825,'Two genetic works lack an eligible research act. Cells with fewer than ten works show counts only.',16,muted)
save('research_applications')
