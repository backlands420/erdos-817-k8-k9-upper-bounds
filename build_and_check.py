#!/usr/bin/env python3
"""Build an explicit set A from a base block (k, M, C) with r digit levels and check
by brute force that the subset sums H(A) contain no non-constant k-term AP.
Vertex elements: v*M^i for each distinct value v of C and each level i.
Edge elements:   v*M^i + w*M^j along a circulant graph of degree D = |C| - #distinct(C);
the labels at level i are the extra copies of repeated values of C.
Usage: build_and_check.py blocks.json r [index]"""
import json, sys
from collections import Counter
def build(M, C, r):
    cnt = Counter(C); vals = sorted(cnt)
    extra = [v for v in vals for _ in range(cnt[v] - 1)]; D = len(extra)
    A = [v * M**i for i in range(r) for v in vals]
    if D:
        assert r > D and (D % 2 == 0 or r % 2 == 0), "need r > D (and r even if D odd)"
        steps = list(range(1, D // 2 + 1))
        edges = [(i, (i + s) % r) for s in steps for i in range(r)]
        if D % 2: edges += [(i, i + r // 2) for i in range(r // 2)]
        used = [0] * r; lab = {}
        for e in edges:
            for x in e: lab[(e, x)] = extra[used[x]]; used[x] += 1
        assert all(u == D for u in used)
        A += [lab[(e, e[0])] * M**e[0] + lab[(e, e[1])] * M**e[1] for e in edges]
    return A
def apfree(A, k):
    H = 1
    for a in A: H |= H << a
    top = sum(A)
    for d in range(1, top // (k - 1) + 1):
        c = H
        for j in range(1, k):
            c &= H >> (j * d)
            if not c: break
        if c: return False, d
    return True, None
if __name__ == "__main__":
    data = json.load(open(sys.argv[1])); r = int(sys.argv[2])
    idx = [int(sys.argv[3])] if len(sys.argv) > 3 else range(len(data))
    for t in idx:
        b = data[t]; A = build(b["M"], b["C"], r)
        assert len(set(A)) == len(A) and min(A) > 0
        ok, d = apfree(A, b["k"])
        print(f"k={b['k']} M={b['M']} r={r}: n={len(A)} max={max(A)} max^(1/n)={max(A)**(1/len(A)):.4f} H(A) {b['k']}-AP-free: {ok}")
