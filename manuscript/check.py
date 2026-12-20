"""Enumerate Nadler's profiles and test the finite-depth formulas."""
from collections import Counter
from math import comb
from itertools import combinations, accumulate

def profiles(m):
    for n in range(m+1):
        for p in combinations(range(m),n):
            yield p
            if p and p != tuple(range(n)):
                yield p+(next(i for i in range(n) if i not in p),)

def children(p,m):
    inc=tuple(d+1 for d in p)
    for j in range(len(p)):
        t=inc[:j]+(0,) if j else (0,)+inc
        yield t[:t.index(m)] if m in t else t

def check(m):
    states=list(profiles(m))
    assert len(set(states))==len(states)==2**(m+1)-m-1
    graph={p:list(children(p,m)) for p in states}
    assert all(len(c)==len(set(c)) for c in graph.values())
    counts={p:(1,) for p in states}
    live={p:tuple(sum(v<b for v in accumulate(p,max)) for b in range(m,0,-1)) for p in states}
    sizes=[]
    trees={p:0 for p in states}
    for k in range(1,m+1):
        counts={p:v+(sum(counts[y][-1] for y in graph[p]),) for p,v in counts.items()}
        relation=sorted(set((live[p][:k],counts[p]) for p in states))
        assert all(a<c and b<d for (a,b),(c,d) in zip(relation,relation[1:]))
        assert len(relation)==(m-k+2)*(2**k-1)-k+1
        sizes.append(len(relation))
        q=m-k+1
        freq=Counter(counts.values())
        for p in states:
            a=live[p][k-1]
            size=comb(q,a) if a<len(p) else (comb(q+1,a)-1 if a else 1)
            assert freq[counts[p]]==size
        shapes={p:tuple(trees[y] for y in graph[p]) for p in states}
        ids={s:i for i,s in enumerate(sorted(set(shapes.values())))}
        trees={p:ids[s] for p,s in shapes.items()}
        assert len(ids)==len(set((counts[p],trees[p]) for p in states))==len(relation)
        if k==1:
            x,y=(),(m-1,)
        else:
            x,y=(m-k+1,),(m-k,)
        assert counts[x][:-1]==counts[y][:-1] and counts[y][-1]-counts[x][-1]==1
        if m<=5:
            def words(p,t):
                if not t:
                    yield ()
                else:
                    for j,z in enumerate(graph[p]):
                        for w in words(z,t-1):
                            yield (j,)+w
            histories={p:set(words(p,k)) for p in states}
            for p,q in combinations(states,2):
                if counts[p][:-1]!=counts[q][:-1]:
                    continue
                if counts[p][-1]>counts[q][-1]:
                    p,q=q,p
                assert histories[p]<=histories[q]
                if counts[p][-1]!=counts[q][-1]:
                    w=(0,)*(k-1)+(k-1+live[p][k-1],)
                    assert w in histories[q]-histories[p]
    a=counts[(1,) if m>1 else ()]
    b=counts[(0,)]
    assert a[:-1]==b[:-1] and a[-1]<b[-1]
    print(m,len(states),sum(map(len,graph.values())),sizes)

print("m states edges classes_at_horizons_1_to_m")
for m in range(1,14):
    check(m)
