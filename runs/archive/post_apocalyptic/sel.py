import json,re
d=json.load(open('agents/post_apocalyptic/candidates.json'))
add=[7,11,20,21,32,40,44,48,55,81,82,93,108,111,112,117,118,124,126,142,171,176,184,185,187,193,195,201,209,212,216,224,227,236,240,251,254,255,257,261,265,267,268,271,281,282,285,292,299,303,308,309,311,315,336,342,346,348,357,360]
json.dump(add,open('agents/post_apocalyptic/add_idx.json','w'))
pat=re.compile(r'(?i)(post-apocalyp|apocalyp|wasteland|nuclear war|ruined|ruins|survivors|after the (war|collapse|fall)|uninhabitable|devastated|wiped out|killed most|destroyed (the )?earth)')
for i,x in enumerate(d):
    if i in add: continue
    t=x['plot']+' '+x['genetics_summary']
    ms=[t[max(0,m.start()-80):m.end()+60] for m in pat.finditer(t)][:2]
    if ms: print(i,x['title'],'||',' | '.join(ms).replace('\n',' '))
