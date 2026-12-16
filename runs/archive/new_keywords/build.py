import json
from pathlib import Path
R=Path('/Users/jose/analyses/film_and_genetics')
cand=json.load(open(R/'agents/new_keywords/candidates.json'))
added={
'bioweapon':"""tt0059678 tt0067525 tt0069895 tt0074292 tt0078087 tt0080768 tt0082910 tt0090293 tt0094761 tt0096804 tt0097444 tt0101962
tt0103644 tt0106521 tt0108941 tt0110263 tt0114069 tt0114137 tt0114746 tt0115123 tt0120755 tt0120804 tt0169501 tt0190641 tt0213338
tt0218080 tt0271946 tt0275847 tt0318627 tt0318819 tt0320482 tt0348124 tt0359013 tt0364774 tt0369610 tt0370032 tt0432021
tt0455407 tt0457993 tt0460411 tt0466391 tt0489018 tt0497532 tt0562872 tt0708500 tt0708501 tt0708634 tt0708824 tt0708864
tt0709227 tt0813715 tt0827559 tt0912597 tt0960890 tt1029231 tt10545296 tt1077258 tt1082868 tt11535228 tt1174954 tt11815960
tt1183732 tt1190634 tt11917942 tt1220634 tt12844910 tt13159924 tt13173144 tt13399406 tt13654226 tt1390443 tt1446714 tt15865914
tt1619880 tt1635944 tt1641384 tt1699231 tt1725795 tt1753496 tt1831804 tt1855325 tt2063011 tt2173024 tt2231461 tt2316204
tt2382320 tt2384811 tt2592614 tt26674627 tt28541577 tt2975590 tt29899148 tt3062096 tt31173249 tt3148266 tt3230854 tt3381008
tt34385135 tt3743126 tt3843168 tt4131818 tt4881806 tt5033290 tt5776052 tt5776208 tt6708668 tt6806448 tt6920084 tt8856470
tt9660182 tt9820556""",
'donor_conception':"""tt0017621 tt0052765 tt0096320 tt0107478 tt0110216 tt0582444 tt0842926 tt14113682 tt1617661 tt1756750 tt19704638
tt2387559 tt3077818 tt7049682""",
'regeneration':"""tt0084745 tt0101988 tt0114070 tt0114508 tt0286716 tt0460411 tt0562988 tt0813715 tt0948470 tt1151928 tt1408101
tt18072316 tt1835955 tt2015381 tt3104304 tt34385135 tt34812090 tt4209174 tt5776052 tt7556122 tt9361046"""}
added={k:v.split() for k,v in added.items()}
dec={}
for k,ids in added.items():
    cids=[c['id'] for c in cand[k]]
    bad=set(ids)-set(cids); assert not bad,(k,bad)
    assert len(ids)==len(set(ids)),k
    dec[k]={'added':[i for i in cids if i in ids],'rejected':[i for i in cids if i not in ids]}
json.dump(dec,open(R/'agents/new_keywords/decisions.json','w'),indent=1)
patch={}
for k in added:
    for i in dec[k]['added']:
        th=json.load(open(R/f'data/titles/{i}.json'))['themes']
        if th=='pending':
            print('themes pending, skipped:',k,i); continue
        if i not in patch:
            patch[i]=list(th['values'])
        if k not in patch[i]: patch[i].append(k)
patch={i:{'themes.values':v} for i,v in patch.items()}
json.dump(patch,open(R/'agents/new_keywords/patch.json','w'),indent=1,ensure_ascii=False)
print({k:len(v['added']) for k,v in dec.items()}, len(patch))
