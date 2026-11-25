# Sanity check: the tensor of minors of (C tensor I_l), C Vandermonde, grouped into 3 sites,
# has no three-way interaction on its support (all "cube ratios" equal 1),
# i.e. it is a product of pairwise functions of the site indices times a support indicator.
import itertools, random
from fractions import Fraction
from sympy import Matrix

def run(d, q, l, b, seed):
    random.seed(seed)
    N = d*q
    ts = random.sample(range(2, 40), N)
    C = [[Fraction(t)**r for t in ts] for r in range(b)]          # b x N Vandermonde
    cols = [(i, c) for i in range(N) for c in range(l)]           # column (i, copy)
    def entry(r, rc, i, c):                                        # (C tensor I_l)[(r,rc),(i,c)]
        return C[r][i] if rc == c else 0
    rows = [(r, rc) for r in range(b) for rc in range(l)]
    site_cols = [[k for k,(i,c) in enumerate(cols) if i//q == s] for s in range(d)]
    # site index = subset of that site's columns
    site_idx = [list(itertools.chain.from_iterable(itertools.combinations(sc, m) for m in range(len(sc)+1))) for sc in site_cols]
    T = {}
    for combo in itertools.product(*site_idx):
        chosen = sorted(itertools.chain.from_iterable(combo))
        if len(chosen) != b*l: continue
        M = Matrix([[entry(r, rc, *cols[k]) for k in chosen] for (r, rc) in rows])
        v = M.det()
        if v != 0: T[combo] = v
    # cube-ratio test over the first three sites, other sites fixed
    bad = tested = 0
    keys = list(T)
    byrest = {}
    for k in keys: byrest.setdefault(k[3:], []).append(k[:3])
    for rest, trip in byrest.items():
        A = sorted(set(x[0] for x in trip)); B = sorted(set(x[1] for x in trip)); Cc = sorted(set(x[2] for x in trip))
        g = lambda a,b_,c: T.get((a,b_,c)+rest)
        for a,a2 in itertools.combinations(A,2):
            for b1,b2 in itertools.combinations(B,2):
                for c1,c2 in itertools.combinations(Cc,2):
                    vs = [g(a,b1,c1),g(a,b2,c2),g(a2,b1,c2),g(a2,b2,c1),g(a2,b2,c2),g(a2,b1,c1),g(a,b2,c1),g(a,b1,c2)]
                    if any(v is None for v in vs): continue
                    tested += 1
                    if vs[0]*vs[1]*vs[2]*vs[3] != vs[4]*vs[5]*vs[6]*vs[7]: bad += 1
    return len(T), tested, bad

for (d,q,l,b) in [(3,2,1,3),(3,2,2,3),(3,3,1,4),(4,2,1,4),(3,1,3,1)]:
    print((d,q,l,b), "support, cubes tested, violations:", run(d,q,l,b,1))
