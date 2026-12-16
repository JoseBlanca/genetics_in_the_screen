import json, collections
w = json.load(open('agents/codification/trials/judgements/works.json'))
ids = w['anchors'] + w['round1'] + w['round2']
keys = collections.Counter()
for i in ids:
    f = json.load(open(w['works'][i]['facts']))
    keys.update(f.keys())
    acts = f['actions']
    tech = collections.Counter(t for a in acts for t in (a.get('technique') if isinstance(a.get('technique'), list) else [a.get('technique')]))
    trait = collections.Counter(t for a in acts for t in (a.get('trait') if isinstance(a.get('trait'), list) else [a.get('trait')]))
    purp = collections.Counter(t for a in acts for t in (a.get('purpose') if isinstance(a.get('purpose'), list) else [a.get('purpose')]))
    acts_c = collections.Counter(a.get('act') for a in acts)
    bh = sum(a.get('by_heredity') == 'yes' for a in acts)
    c = f['context']
    print(i, w['works'][i]['title'], '| basis', f.get('coding_basis'))
    print('  ctx', {k: c.get(k) for k in ('based_on_real_events','time','regime','access','audience','social_axis')})
    print('  acts', dict(acts_c), 'by_her', bh)
    print('  tech', dict(tech)); print('  trait', dict(trait)); print('  purp', dict(purp))
    print('  extra action keys', set(k for a in acts for k in a) - set(acts[0].keys()))
print(keys)
