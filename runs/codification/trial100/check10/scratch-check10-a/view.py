import json, sys, glob
root='/Users/jose/analyses/film_and_genetics/runs/codification/trial100/'
iid, fdir, jdir = sys.argv[1:4]
f=json.load(open(f'{root}facts/{fdir}/{iid}.facts.json'))
print('CENTRAL:', f['central_conflict'])
print('== PARTICIPANTS')
names={}
for p in f['participants']:
    names[p['id']]=p['name']
    print(p['id'], p['name'], '|', p.get('kind'), p.get('origin'), p.get('expertise'), p.get('narrative_role'), 'end:', p.get('story_end'))
print('== ACTIONS')
for a in f['actions']:
    pats=[(x['id'], x.get('role'), x.get('consent'), [(o['domain'],o['valence']) for o in x.get('outcomes',[])]) for x in a['patients']]
    print(a['order'], a['agents'], a['act'], pats, a.get('technique'), a.get('purpose'), a.get('motive'), '|', a['evidence'][:200])
print('== FACT DOUBTS')
for d in f.get('doubts',[]): print('-', json.dumps(d)[:400])
j=json.load(open(f'{root}batch2/{jdir}/{iid}.judgements.json'))
print('== JUDGEMENTS keys', list(j.keys()))
for x in j['judgements']:
    print(x['element'], x['ref'], x.get('unit'), x['value'], x['source'], 'carried:'+str(x.get('carried_value')), 'clash:'+x.get('clash',''), '|', x.get('reason','')[:300])
for k in j:
    if k in ('judgements','imdb_id','analyst'): continue
    print('==', k)
    print(json.dumps(j[k], indent=1)[:6000])
print('== DERIVED')
print(open(f'{root}derived_b2/j/{iid}.derived.json').read())
print('== TAGS')
print(open(f'{root}derived_b2/tags_settled/{iid}.tags.json').read())
