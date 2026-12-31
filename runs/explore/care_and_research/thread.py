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
start(895,'Research and care on screen','Percentages refer to works with a judgement of the activity. A work can contribute to more than one row.')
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
txt(30,518,'B    When does research receive a negative portrayal?',21,ink,700)
txt(30,550,'Share of works portraying research negatively, by what happens to research subjects',17,muted)
cases=read('../why_research_negative/cases.csv')
for j,(h,v) in enumerate([('no','no'),('no','yes'),('yes','no'),('yes','yes')]):
    x=240+191*j
    txt(x+92,591,['Neither recorded','Violation only','Harm only','Both recorded'][j],16,ink,700,'middle')
    for i,k in enumerate(['medical','psychological','psychiatric','genetic','films']):
        y=603+i*39
        if not j:txt(30,y+23,['Medicine','Psychology','Psychiatry','Genetics','Genetics, films only'][i],16,ink,700 if i!=4 else 400)
        sub=[r for r in cases if r['field']==('genetic' if k=='films' else k) and (k!='films' or r['medium']=='film') and r['no_act']=='no' and r['harm_subject']==h and r['violated']==v]
        n=len(sub);neg=sum(r['portrayal']=='negative' for r in sub)
        rect(x,y,184,35,'#f1f3f5')
        if n>=10:rect(x,y,184*neg/n,35,'#f6c6b8')
        txt(x+92,y+23,(f'{neg/n:.0%}   ' if n>=10 else '')+f'{neg}/{n}',16,ink,600,'middle')
txt(30,831,'A violation includes coercion, deception or failure to inform. Missing evidence does not establish safety or consent.',16,muted)
txt(30,858,'Two genetic works lack an eligible research act. Cells with fewer than ten works show counts only.',16,muted)
save('faust')
start(915,'When treatment helps, who pays the price?','Each bar shows the story’s judgement of care. The panels use different definitions of patient outcome.')
txt(30,120,'A    Care when the recorded outcome is benefit without harm',21,ink,700);barhead(158)
rows=[r for r in read('../treatment_outcomes/outcomes.csv') if r['basis']=='derived' and r['patient_outcome']=='helps' and r['kind']=='care']
assert len(rows)==4
for i,r in enumerate(rows):bar('Common measure',195+46*i,r['field'].title(),r)
txt(30,383,'The same method infers outcomes from treatment records in each field. It sometimes counts harm to donors',16,muted)
txt(30,405,'as harm to patients. Medicine is rated as a field. In the other samples, the rating concerns treatment itself.',16,muted)
rect(30,430,975,1,'#C4D0DC')
txt(30,472,'B    Genetic therapy when the patient benefits without notable harm',21,ink,700)
txt(30,504,'A separate reading identified 39 works by considering patients’ health independently of costs to others.',17,muted)
barhead(544);bar('Direct',583,'All 39 works',g['result: helps'])
for i,r in enumerate(read('../treatment_outcomes/payers_blind.csv')[:4]):
    bar('Costs',650+46*i,['Taken from others','Freely given','Unclear','No one else pays'][i],r)
txt(30,848,'In seven of the eight negative portrayals, treatment depended on taking something from someone else.',17,ink,700)
txt(30,880,'Small groups are shown for description. The 39 works include some of the same works as panel A.',16,muted)
save('care_costs')
