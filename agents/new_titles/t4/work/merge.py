import json, sys, glob
from pathlib import Path
folder = Path('/Users/jose/analyses/film_and_genetics/agents/new_titles/t4')
def src(id):
    line = open(f'/Users/jose/analyses/film_and_genetics/data/dossiers/{id}.md').readline()
    return [u.strip() for u in line.split('sources:')[1].replace('-->','').split(',') if u.strip()]
T, E = {}, {}
for f in sorted(glob.glob(str(folder/'work'/'b*.json'))):
    batch = json.load(open(f))
    for id, b in batch.items():
        s = src(id)
        ps = b.get('psrc', s); gs = b.get('gsrc', s)
        for u in ps+gs: assert u in s, (id,u)
        T[id] = {"plot.en": {"text": b['plot'], "origin":"ai","reviewed":"no","sources": ps},
                 "genetics_summary.en": {"text": b['gen'], "origin":"ai","reviewed":"no","sources": gs}}
        if 'title_en' in b: T[id]['title.en'] = b['title_en']
        e = b['eval']; e.setdefault('sources', s)
        if 'practitioners' in e: e.setdefault('amendments', [])
        E[id] = e
        print(id, len(b['plot'].split()), len(b['gen'].split()))
json.dump(T, open(folder/'texts_patch.json','w'), indent=1, ensure_ascii=False)
json.dump(E, open(folder/'evaluation.json','w'), indent=1, ensure_ascii=False)
inp = [t['id'] for t in json.load(open(folder/'input.json'))]
print(len(T), len(E), 'missing', [i for i in inp if i not in E])
