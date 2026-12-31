"""Run with python3 act_ii.py to build three working figures."""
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
start(784,'Research and applications on screen','The colours show how each work portrays the activity. A work may appear in several rows.')
barhead(120)
for j,(heading,rows) in enumerate([
('Natural history',[('Study of nature',fields['Natural history']),('Practical applications',fields['Applied knowledge of nature'])]),
('Medicine',[('Research',fields['Medical research']),('Clinical practice',fields['Clinical medicine'])]),
('Psychology and psychiatry',[('Experiments',combine('experiment')),('Care',combine('care'))]),
('Genetics',[('Research',fields['Genetic research']),('All applications',fields['Genetic applications']),('Therapy',g['genetic therapy'])])]):
    y=163+130*j;txt(30,y,heading,19,ink,700)
    for i,(label,r) in enumerate(rows):bar(heading,y+36+42*i,label,r)
txt(30,727,'The pooled care row excludes imposed care. Genetic therapy was assessed separately in a dedicated sample.',16,muted)
txt(30,753,'Each row uses the works rated for that activity. Small segments are unlabelled. Percentages are rounded.',16,muted)
save('fields_overview')
sample=read('../../research_views/private/main/settled.csv')
frame={r['imdb_id'] for r in read('../why_research_negative/cases.csv') if r['no_act']=='no'}
done={r['imdb_id'] for r in sample}
assert len(frame)==414 and len(done)==len(sample)==100 and done<=frame
print('Eligible, coded, remaining:',len(frame),len(done),len(frame-done))
print(collections.Counter((r['finding_out_objection_voiced'],r['finding_out_objection_backed']) for r in sample))
c=collections.Counter(r['main_objection'] for r in sample)
start(1165,'The Faustian bargain','What do stories object to when they portray research?')
txt(30,119,'A    Principal objection in a blind reading of 100 works',21,ink,700)
items=[('means','How knowledge is acquired'),('later_use','How findings are used'),('making','What is made or changed'),('hiding','Concealing knowledge'),('method_limits','Limits of the method'),('finding_out','Discovery itself'),('none','No objection'),('unsettled','Unresolved')]
assert sum(c[k] for k,_ in items)==len(sample)
for j,(k,label) in enumerate(items):
    y=154+30*j
    txt(30,y+5,label,17,ink,700 if k=='finding_out' else 400)
    rect(302,y-10,640,20,'#F0F3F7')
    if c[k]:rect(302,y-10,12.8*c[k],20,blue if j<6 else '#91A6B8')
    txt(985,y+5,c[k],17,ink,700,'end')
txt(30,408,'Unweighted counts. An objection voiced by a character may be rejected by the story.',16,muted)
a.append('<g transform="translate(0 300)">')
txt(30,159,'B    How genetic research is portrayed, by activity',21,ink,700)
barhead(193)
for j,(k,label) in enumerate([('only_finding','Discovery alone'),('other','Testing, use or treatment'),('making','Creation or modification')]):
    v=collections.Counter(r['portrayal'] for r in read('../knowledge_itself/act_kinds.csv') if r['field']=='genetic' and r['group']==k)
    bar('Genetic research',225+j*48,label,dict(v,works=sum(v.values())))
txt(30,372,'Exploratory grouping of 292 works. Discovery includes diagnostic and investigative tests. The middle group',16,muted)
txt(30,395,'includes further uses of knowledge without creating or changing a living being.',16,muted)
rect(30,448,975,1,'#C4D0DC')
txt(30,490,'C    How often is research portrayed negatively when subjects are harmed or consent is violated?',20,ink,700)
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
a.append('</g>')
save('bargain')
start(915,'How stories judge successful treatments','The two panels examine individual treatments and whole stories, respectively.')
txt(30,120,'A    How often does the story endorse a treatment that helps the patient?',21,ink,700)
txt(30,154,'Treatments that benefited patients without harming them, including imposed treatment',17,muted)
for i,r in enumerate(read('../comparable_care/ladder.csv')[:4]):
    assert r['conditions']=='helped, not harmed'
    y=202+i*46
    txt(30,y+6,r['field'].title(),18,ink,700)
    txt(210,y+6,r['works']+' works',16,muted,400,'end')
    rect(236,y-12,638,24,'#E7EDF2');rect(236,y-12,6.38*int(r['pct_endorsed']),24,colors[3])
    txt(901,y+6,r['pct_endorsed']+'%',18,ink,700)
txt(30,393,'Each work has equal weight. Where several treatments qualified, we averaged their judgements within the work.',16,muted)
rect(30,430,975,1,'#C4D0DC')
txt(30,472,'B    Genetic therapy when the patient benefits without notable harm',21,ink,700)
txt(30,504,'A separate reading identified 39 works by considering patients’ health independently of costs to others.',17,muted)
barhead(544);bar('Direct',583,'All 39 works',g['result: helps'])
for i,r in enumerate(read('../treatment_outcomes/payers_blind.csv')[:4]):
    bar('Costs',650+46*i,['Taken from others','Freely given','Unclear','No one else pays'][i],r)
txt(30,848,'In seven of the eight negative portrayals, treatment depended on taking something from someone else.',17,ink,700)
txt(30,880,'Panel B rates therapy across a whole work. Its percentages cannot be compared directly with those in panel A.',16,muted)
save('dracula')
