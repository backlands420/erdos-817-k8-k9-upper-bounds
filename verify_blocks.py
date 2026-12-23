#!/usr/bin/env python3
"""Independent check of the base blocks for Erdos #817 (k >= 4).
For each record (k, M, C): C is a multiset of positive integers.
 S = set of integer sub-multiset sums of C.
 (1) injective: distinct elements of S stay distinct mod M.
 (2) S mod M contains no k-term progression a, a+d, ..., a+(k-1)d (mod M) with d != 0 mod M.
Then rate = M^(2/(m+s)), m = |C| with multiplicity, s = number of distinct values."""
import json, sys
from itertools import product
def sums(C):
    S = {0}
    for c in C: S |= {x + c for x in S}
    return S
def check(k, M, C):
    S = sums(C); R = {x % M for x in S}
    assert len(R) == len(S), "not injective mod M"
    for d in range(1, M):
        for a in R:
            if all((a + j * d) % M in R for j in range(k)):
                raise AssertionError(f"{k}-AP mod M: a={a} d={d}")
    m, s = len(C), len(set(C))
    return M ** (2 / (m + s)), m, s
def korsky(k):
    ps = [p for p in range(3, 200) if all(p % q for q in range(2, p))]
    return min(p ** (2 / (min(p, k) - 1)) for p in ps)
if __name__ == "__main__":
    data = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "blocks.json"))
    for r in data:
        rate, m, s = check(r["k"], r["M"], r["C"])
        print(f"k={r['k']:2d} M={r['M']:4d} m={m:2d} s={s:2d} rate={rate:.5f}  Korsky U_k={korsky(r['k']):.5f}  better={rate < korsky(r['k'])}")
