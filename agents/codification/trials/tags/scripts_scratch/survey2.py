import json
w = json.load(open('agents/codification/trials/judgements/works.json'))
ids = w['anchors'] + w['round1'] + w['round2']
for i in ids:
    f = json.load(open(w['works'][i]['facts']))
    P = {p['id']: p for p in f['participants']}
    A = {a['order']: a for a in f['actions']}
    c = json.load(open(f'agents/codification/trials/judgements/conflicts/{i}.conflicts.json'))
    print(i, w['works'][i]['title'], [e['code'] for e in c['entries']])
    for e in c['entries']:
        if e['code'] in ('MV-dignity', 'MV-welfare'):
            vs = [(v, P.get(v, {}).get('kind'), P.get(v, {}).get('mind')) for v in e['victims']]
            print('   ', e['code'], e['conflict'], vs)
            for o in e['acts']:
                a = A.get(o)
                if a: print('      act', o, a['act'], a['technique'], a['purpose'], [(p['id'], p['role'], p['consent']) for p in a['patients']])
