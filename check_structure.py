#!/usr/bin/env python3
"""Structural check of the explicit sets for k = 8 and k = 9 (Erdos #817).
Builds A with r digit levels and checks, in exact integers, that
 (a) A has r(m+s)/2 distinct positive elements and max A <= 2 max(C) M^(r-1);
 (b) at every level the labels used by the elements of A form exactly the multiset C;
 (c) random subset sums of A decode, digit by digit, to elements of S(C).
Together with verify_blocks.py and Lemma 1 of PROOF.md this gives the bound."""
import json, random
from collections import Counter
from verify_blocks import sums
random.seed(817)
def build(M, C, r):
    cnt = Counter(C); vals = sorted(cnt); L = [v for v in vals for _ in range(cnt[v] - 1)]; D = len(L)
    assert r > D and (D % 2 == 0 or r % 2 == 0)
    E = [(i, (i + s) % r) for s in range(1, D // 2 + 1) for i in range(r)]
    if D % 2: E += [(i, i + r // 2) for i in range(r // 2)]
    assert len({frozenset(e) for e in E}) == len(E) == r * D // 2
    used = [0] * r; els = [{i: v} for i in range(r) for v in vals]
    for i, j in E:
        els.append({i: L[used[i]], j: L[used[j]]}); used[i] += 1; used[j] += 1
    assert used == [D] * r
    return els
for b in json.load(open("blocks.json")):
    M, C, k = b["M"], b["C"], b["k"]; D = len(C) - len(set(C)); S = sums(C); dec = {x % M: x for x in S}
    assert len(dec) == len(S)
    for r in range(D + 1, D + 8):
        if D % 2 and r % 2: continue
        els = build(M, C, r); A = [sum(v * M**i for i, v in e.items()) for e in els]
        assert len(set(A)) == len(A) == r * (len(C) + len(set(C))) // 2 and min(A) > 0
        assert max(A) <= 2 * max(C) * M ** (r - 1)
        for i in range(r): assert Counter(e[i] for e in els if i in e) == Counter(C)
        for _ in range(300):
            x = sum(a for a in A if random.random() < .5)
            for _ in range(r):
                h = dec[x % M]; x = (x - h) // M
            assert x == 0
    print(f"k={k} M={M}: structure OK for r={D+1}..{D+7}")
print("ALL PASS")
