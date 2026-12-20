import json
cases=[c for c in json.load(open('runs/plots/coding_gaps/cases.json')) if c['group']=='c1']
for i,c in enumerate(cases):
    d=json.load(open(c['reader_file']))
    if isinstance(d,dict): d=list(d.values()) if not 'imdb_id' in d else [d]
    hit=[e for e in d if isinstance(e,dict) and e.get('imdb_id')==c['imdb_id'] and e.get('story')==c['story']]
    why='?'
    for e in hit:
        m=e.get('moves',{}).get(c['move'])
        if m: why=f"[{m.get('mark')}] {m.get('why')}"
    print(i,c['move'],c['imdb_id'],c['title'],'|',c['story'],'\n   ',why)
