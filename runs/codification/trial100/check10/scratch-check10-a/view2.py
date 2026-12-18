import json, sys
root='/Users/jose/analyses/film_and_genetics/runs/codification/trial100/'
iid, fdir, cdir, jdir = sys.argv[1:5]
f=json.load(open(f'{root}facts/{fdir}/{iid}.facts.json'))
print('CENTRAL:', f['central_conflict'])
for p in f['participants']:
    print('P',p['id'], p['name'], '|', p.get('kind'), p.get('origin'), p.get('expertise'), p.get('narrative_role'), 'end:', p.get('story_end'), 'units', p.get('units'))
for a in f['actions']:
    pats=[(x['id'], x.get('role'), x.get('consent'), [(o['domain'],o['valence']) for o in x.get('outcomes',[])]) for x in a['patients']]
    print('A',a['order'], a.get('unit',''), a['agents'], a['act'], pats, a.get('technique'), a.get('purpose'), a.get('motive'), '|', a['evidence'][:160])
for d in f.get('doubts',[]): print('FD', json.dumps(d)[:350])
d=json.load(open(f'{root}conflicts/B/{cdir}/{iid}.conflicts.json'))
for e in d['entries']:
  print('E',e['code'],'|',e['conflict'],'|',e['centrality'],'| viol',e['violator'],'victims',e['victims'],'acts',e['acts'],'answer',e['answer'],'borne',e['borne_out'],'mode',e['mode'])
  for p in e['poles']: print('   pole',p['value'],p['whose'],p['at_stake'],p['bearers'],p['acts'])
  print('   other', json.dumps({k:v for k,v in e['other'].items() if k not in ('cites','pole_cites')}))
for k in ('doubts','adjudication','revision','recheck'):
  for x in d.get(k,[]): print('C-'+k, json.dumps(x)[:600])
j=json.load(open(f'{root}batch2/{jdir}/{iid}.judgements.json'))
for x in j['judgements']:
    print('J',x['element'], x['ref'], x.get('unit'), x['value'], x['source'], 'carried:'+str(x.get('carried_value')), 'clash:'+x.get('clash',''), '|', x.get('reason','')[:250])
for x in j['directions']: print('DIR',x['ref'],x.get('unit'),x['direction'],x['reason'][:150])
for x in j['fates']: print('FATE',x['participant'],x.get('unit'),x['ending_action'],x['fate_earned'],x['fate_just'])
print('CHANGES',j['changes'])
for s in j['scientists']: print('SCI',s['participant'],s.get('unit'),s['expertise'],s['weighs_people_first'],s['turn_after'],'\n   ',s.get('description',''))
print('IO',j['intervention_outcome']); print('PORT',j['portrayal'])
for x in j['doubts']: print('DOUBT',x)
for a in j.get('adjudication',[]): print('ADJ',a['ref'],a['issue'],'|',a['analyst_1'],'|',a['analyst_2'],'|',a['decision'],'|',a['reason'][:200])
for a in j.get('revision',[]): print('REV',a['ref'],a['change'],a['before'],'->',a['after'],'|',a['reason'][:200])
dv=json.load(open(f'{root}derived_b2/j/{iid}.derived.json'))
print('DERIVED', json.dumps({k:dv[k] for k in dv if k not in ('working',)})[:3000])
t=json.load(open(f'{root}derived_b2/tags_settled/{iid}.tags.json'))
print('TAGS yes:', [k for k,v in t['tags'].items() if v=='yes'])
for k,v in t['evidence'].items(): print('  ',k,':',v)
for x in t['doubts']: print('TDOUBT',x)
for x in t.get('settled',[]): print('SETTLED',json.dumps(x))
