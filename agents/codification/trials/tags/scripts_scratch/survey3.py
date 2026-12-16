import json
w = json.load(open('agents/codification/trials/judgements/works.json'))
ids = w['anchors'] + w['round1'] + w['round2']
for i in ids:
    f = json.load(open(w['works'][i]['facts']))
    P = {p['id']: p for p in f['participants']}
    print('==', i, w['works'][i]['title'])
    for p in f['participants']:
        if 'microbe' in p.get('kind',[]) or p.get('genetic_status',['none']) not in (['none'], ['not_applicable']) or p.get('variant_origin','not_applicable') not in ('not_applicable',):
            print('  P', p['id'], p['name'], p.get('kind'), p.get('origin'), p.get('genetic_status'), p.get('variant_origin'), p.get('collectivity'))
    for a in f['actions']:
        g = a['act'] in ('create','modify','transmit','prevent') or a['by_heredity']=='yes' or set(a['technique']) - {'not_applicable','none'} or set(a['trait'])-{'none'}
        if g:
            print('  A', a['order'], a['agents'], a['agency'], a['act'], a['technique'], a['trait'], 'byH' if a['by_heredity']=='yes' else '', a['purpose'], [(p['id'], p['role']) for p in a['patients']], '|', a['evidence'][:110])
