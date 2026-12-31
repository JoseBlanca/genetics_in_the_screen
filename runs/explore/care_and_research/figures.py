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
start(851,'Research and care on screen','Percentages refer to works with a judgement of the activity. A work can contribute to more than one row.')
txt(30,120,'A    How often is the portrayal negative?',21,ink,700)
for x,t,col in [(650,'Care',blue),(806,'Research',orange)]:
    txt(x,120,t,17,col,700)
for t in range(0,101,20):
    x=203+5*t;rect(x,160,1,243,'#D6E0E7');txt(x,151,str(t)+'%',14,muted,400,'middle')
for j,(name,rs) in enumerate(pairs.items()):
    y=189+j*61;txt(30,y+6,name,18,ink,700)
    for i,r in enumerate(rs):
        v=counts(r);n=sum(v);p=v[0]/n;z=1.96;d=1+z*z/n;m=(p+z*z/(2*n))/d;h=z*sqrt(p*(1-p)/n+z*z/(4*n*n))/d
        c=[blue,orange][i];yy=y-10+i*20;x=203+p*500
        rect(203+(m-h)*500,yy-1,1000*h,2,c)
        if i:rect(x-6,yy-6,12,12,c)
        else:a.append(f'<circle cx="{x}" cy="{yy}" r="6" fill="{c}"/>')
        txt(735,yy+5,f'{p:.0%}   ({v[0]}/{n})',16,c,700)
        data.append(['A',name+[' care',' research'][i],n,*v])
txt(30,434,'Points show the share of negative portrayals with 95% Wilson intervals. Research includes experiments',16,muted)
txt(30,456,'in psychology and psychiatry. The genetic research estimate covers works assessed separately for research.',16,muted)
rect(30,478,975,1,'#C4D0DC')
txt(30,518,'B    How do stories portray care?',21,ink,700);barhead(559)
for j,(name,rs) in enumerate(pairs.items()):bar('B',599+46*j,name,rs[0])
txt(30,786,'Care excludes imposed care in psychology and psychiatry. Clinical medicine uses the clinical field rating.',16,muted)
txt(30,811,'Definitions and sampling differ across fields. Small segments are unlabelled. Percentages are rounded.',16,muted)
save('research_and_care')
start(727,'When genetic treatment helps, who pays the price?','Patient outcomes and the story’s judgement of treatment are coded separately.')
txt(30,119,'A    Two uses of genetics in the same 87 works',21,ink,700);barhead(155)
for i,(k,label) in enumerate([('therapy','Genetic therapy'),('other applications','Other uses')]):
    bar('Genetic uses',192+i*44,label,g['both judged: '+k])
txt(30,285,'In 21 works, therapy was positive and other uses negative. No work showed the reverse.',17,ink,700)
rect(30,309,975,1,'#C4D0DC')
txt(30,350,'B    How the story judges therapy, by patient outcome in 106 works',21,ink,700);barhead(387)
for i,(key,label) in enumerate([('helps','Benefit without harm'),('both','Benefit and harm'),('harms','Harm without benefit'),('no_effect','No effect or stopped'),('not_told','Outcome unknown')]):
    bar('Patient outcome',425+45*i,label,g['result: '+key])
txt(30,660,'Harm here means notable harm to patients. Benefits and harms may occur in different patients in one work.',16,muted)
txt(30,686,'The story may also judge how a treatment was obtained and its effects on others. Percentages are rounded.',16,muted)
save('therapy_outcomes')
with (out/'counts.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['panel','row','works',*cats]);w.writerows(data)
