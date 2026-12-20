import json,sys
iid=sys.argv[1]; unit=sys.argv[2] if len(sys.argv)>2 else None
f=json.load(open(f'works/codings/{iid}/facts.json'))
print('UNITS',[u['label'] for u in f['units']])
for p in f['participants']:
    if unit and unit not in p.get('units',[]) and 'not_applicable' not in p.get('units',[]): continue
    if 'abstract' in p: print('  P',p['id'],p['name'],p['abstract'],p.get('claim'),p.get('borne_out'),p.get('built_to_test'));continue
    print('  P',p['id'],p['name'],p['kind'],p['collectivity'],p['origin'],p['genetic_status'],'ko=',p['knows_origin'],'end=',p['story_end'])
for a in f['actions']:
    if unit and a['unit']!=unit: continue
    pats=';'.join(f"{x['id']}:{x['role']}:{x.get('consent')}:"+','.join(f"{o['domain']}/{o['valence']}/{o['foresight'][:4]}" for o in x['outcomes']) for x in a['patients'])
    print(f"#{a['order']} cb={a['caused_by']} {a['agents']} {a['agency']} {a['act']} tech={a['technique']} tr={a['trait']} bh={a['by_heredity']} def={a['defies']} exp={a['experimental']} pur={a['purpose']} succ={a['success']} [{pats}] | {a['evidence'][:200]}")
for r in f['relations']:
    if r['relation'] not in ('member_of','works_under'): print('  R',r['a'],r['relation'],r['b'],r['known_at_start'],r['revealed_late'])
