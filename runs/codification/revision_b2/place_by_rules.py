import csv
from collections import Counter,defaultdict
S='/private/tmp/claude-501/s/106368934642/scratchpad/rg/'
def rd(f):
    d=defaultdict(dict)
    for r in csv.DictReader(open(f)): d[r['imdb_id'],r['story']][r['move']]=r['mark']
    return d
A=rd('results/plots/story_moves.csv'); B=rd(S+'story_moves.csv')
G={(r['imdb_id'],r['story']):r['group'] for r in csv.DictReader(open('results/plots/groups/members.csv'))}
def dist(a,b):
    ms=[m for m in a if a[m]!='unsure' and b[m]!='unsure']
    y=sum(a[m]=='yes' or b[m]=='yes' for m in ms); i=sum(a[m]==b[m]=='yes' for m in ms); return 1-i/y if y else 0
def near(k,X,excl_work=True):
    ds=defaultdict(list)
    for o in G:
        if o[0]!=k[0]: ds[G[o]].append(dist(X[k],A[o]))
    return min(ds,key=lambda g:sum(ds[g])/len(ds[g]))
for n,X in (('readers marks',A),('rule marks',B)):
    T=Counter((G[k],near(k,X)) for k in G); print(n,'same group',sum(v for (a,b),v in T.items() if a==b),len(G))
    for g in '1234': print('  ',g,[T[g,h] for h in '1234'])
