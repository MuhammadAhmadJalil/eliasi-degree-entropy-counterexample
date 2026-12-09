#!/usr/bin/env python3
"""Exact rational certificates for the finite entropy comparisons."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json

M = 30


def series(z):
    assert 0 <= z <= F(1, 3)
    lo = 2 * sum((z**(2*j+1) / (2*j+1) for j in range(M)), F(0))
    tail = 2*z**(2*M+1) / ((2*M+1)*(1-z*z))
    return lo, lo + tail


LN2 = series(F(1, 3))


@lru_cache(maxsize=None)
def log_bounds(x):
    assert x >= 1
    a = 0
    while x >= 2:
        x /= 2
        a += 1
    lo, hi = series((x-1)/(x+1))
    return a*LN2[0]+lo, a*LN2[1]+hi


def entropy(degrees, k):
    weights = [d**k for d in degrees]
    W = sum(weights)
    terms = [(F(w, W), log_bounds(F(W, w))) for w in weights]
    return tuple(sum((p*b[i] for p, b in terms), F(0)) for i in range(2))


def display(bounds, digits=15):
    scale = 10**digits
    lo, hi = bounds
    a = lo.numerator*scale//lo.denominator
    b = -(-hi.numerator*scale//hi.denominator)
    def fmt(v):
        return f'{v//scale}.{v%scale:0{digits}d}'
    return f'[{fmt(a)}, {fmt(b)}]'


def tree_degrees(vertices, edges):
    adj = {v: set() for v in vertices}
    for u, v in edges:
        assert u in adj and v in adj and u != v and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
    assert len(edges) == len(vertices)-1
    seen = {vertices[0]}
    todo = list(seen)
    while todo:
        u = todo.pop()
        for v in adj[u]-seen:
            seen.add(v)
            todo.append(v)
    assert seen == set(vertices)
    return tuple(sorted(map(len, adj.values()), reverse=True))


def degree_sequences(n, total=None, cap=None):
    """All descending positive degree sequences with sum 2(n-1)."""
    if total is None:
        total, cap = 2*(n-1), n-1
    if n == 0:
        if total == 0:
            yield ()
        return
    for d in range(min(cap, total-n+1), 0, -1):
        if n-1 <= total-d <= (n-1)*d:
            for rest in degree_sequences(n-1, total-d, d):
                yield (d,) + rest


def main():
    data = json.loads(Path(__file__).with_name('graphs.json').read_text())
    d = tree_degrees(data['vertices'], data['double_star'])
    r = tree_degrees(data['vertices'], data['proposed_runner_up'])
    assert d == (3,3,1,1,1,1) and r == (3,2,2,1,1,1)
    assert F(2051,61100) < F(1,25)
    assert 125 < 2**7 and LN2[0] > F(1,2)
    print('Explicit trees and elementary proof inequalities verified.')
    print('ln 2:', display(LN2))
    sequences = list(degree_sequences(6))
    assert len(sequences) == 5
    for k in (5, 10):
        values = {s: entropy(s,k) for s in sequences}
        assert values[d][0] > values[r][1]
        print(f'Exponent {k}:')
        ranked = sorted(sequences,key=lambda s:values[s][0],reverse=True)
        assert all(values[a][0] > values[b][1] for a,b in zip(ranked,ranked[1:]))
        for s in ranked:
            print(f'  {s}: {display(values[s])}')
        if k == 10:
            assert values[d][0] > LN2[1] and values[r][1] < LN2[0]
            assert ranked[0] == (2,2,2,2,1,1) and ranked[1] == d
    print('All exact rational interval comparisons passed.')


if __name__ == '__main__':
    main()
