"""How many works of the psychologists' list have a psychologist, psychoanalyst, counsellor or therapist doing the psychology, per layer:
uv run runs/mind/count_professions.py (from the project root). It changes nothing."""

import sys,json
sys.path.insert(0,'runs/mind')
import mind_list as m
from collections import Counter
reading,rows,answers,orders,states,likely=m.load()
k='psychological'; OWN={'psychologist','psychoanalyst','counsellor','therapist_only'}
L=json.load(open('runs/mind/lists.json'))
pr=lambda i:set(m.get_people(answers[i],k)['professions'])
for p,o in orders.items():
  for lay,q in m.LAYERS[p].items():
    l=[w for w in L['psychologists'] if (w['period'],w['layer'])==(p,lay)]
    own=sum(bool(set(w['professions'])&OWN) for w in l)
    tot=sum(states[k][i]==lay and bool(pr(i)&OWN) for i in o)
    op=sum(states[k][i]==m.OPEN and bool(pr(i)&OWN) for i in o)
    print(p,lay,'goal',q,'in list with own profession',own,'| found in all looked at',tot,'| undecided',op)
c=Counter()
for w in L['psychologists']:
  s=set(w['professions']); c['own' if s&OWN else 'psychiatrist' if s&m.OF_THE_MIND else 'nobody']+=1
print(c, [w['title'] for w in L['psychologists'] if set(w['professions'])&OWN=={'therapist_only'}])
for w in L['psychologists']:
  s=set(w['professions'])
  if not s&OWN and s&m.OF_THE_MIND: print('-',w['title'],w['year'],w['layer'],w['in_both'],'|',m.get_content(answers[w['imdb_id']],k,w['layer'])[:220])
