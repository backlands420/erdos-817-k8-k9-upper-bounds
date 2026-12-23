# Erdős #817: smaller exponential upper bounds for g_8(n) and g_9(n)

`g_k(n)` is the least `N` such that some `n`-element set `A ⊆ {1,…,N}` has a subset-sum set free of non-constant `k`-term arithmetic progressions (Erdős–Sárközy, Erdős Problem #817).

## Result

| k | block (M; C) | new bound for limsup g_k(n)^{1/n} | previous bound (Korsky) | exact comparison |
|---|---|---|---|---|
| 8 | 65; {9, 9, 14, 23, 32, 32, 32, 32, 32} | 65^{2/13} ≈ 1.9007 | 7^{1/3} ≈ 1.9129 | 65^6 < 7^13 |
| 9 | 115; {26, 26, 26, 31, 52, 57, 57, 57, 57, 57, 83} | 115^{1/8} ≈ 1.8096 | 11^{1/4} ≈ 1.8212 | 115 < 121 |

Both follow from a block lemma. Let `C` be a finite multiset of positive integers, with `m` elements counted with multiplicity and `s` distinct values, and let `S(C)` be its set of sub-multiset sums. If

1. distinct elements of `S(C)` stay distinct mod `M`, and
2. `S(C) mod M` contains no progression `a, a+d, …, a+(k−1)d (mod M)` with `d ≢ 0 (mod M)`,

then `limsup g_k(n)^{1/n} ≤ M^{2/(m+s)}`. The proof is in `PROOF.md`.

## What was known, and what is new

- **Previous bounds.** S. Korsky, [arXiv:2606.24139](https://arxiv.org/abs/2606.24139), proved `limsup g_k(n)^{1/n} ≤ min_{p ≥ 3 prime} p^{2/(min(p,k)−1)}`. His nearly-regular graph construction is the case `M = p`, `C = {1,…,1}` of the lemma; the idea of splitting repeated digits along the edges of a graph is his.
- **k = 4, 5, 6 are not new.** [KokunoYumeto/erdos-problem-817-workbench](https://github.com/KokunoYumeto/erdos-problem-817-workbench) (September 2026) already has `19^{1/3}` for `k = 4`, as the exact value of the limit and credited there to an anonymous Reddit contributor, and `97^{1/6}` and `93^{1/6}` for `k = 5, 6`. That repository also proves that composite moduli and blocks of distinct integers suffice to determine the limit for every `k`. Its search for `k = 7,…,12` covers moduli up to 80 and distinct weights only; its best recorded values for `k = 8` and `k = 9` are `49^{1/6} ≈ 1.9129` and `77^{1/7} ≈ 1.8599`.
- **New here:** the two bounds in the table, from blocks that combine composite moduli with repeated values. We found no smaller published value for `k = 8` or `k = 9` (arXiv, GitHub and Zenodo searched on 23 December 2026). This is a search, not a priority guarantee.
- This does not settle #817, and it does not change Korsky's asymptotic bound for large `k`.

## How to check (Python 3, standard library, seconds)

    python3 verify_blocks.py blocks.json          # conditions (1), (2) and the rates
    python3 check_structure.py                    # the explicit sets A for several numbers of levels
    python3 build_and_check.py blocks.json 3 2    # brute force on a small test case (k=4, n=9)
    python3 build_and_check.py blocks.json 3 3    # brute force on a test case with repeated values (k=6, n=15)

The explicit sets for `k = 8, 9` have at least 39 elements, so their subset sums are not brute-forced; there the result rests on the finite block check and the proof.

## Status and limits

- Not formalised in Lean and not reviewed by a human mathematician.
- The blocks come from a heuristic search and are not claimed to be optimal.
- Claude Opus (Anthropic) found the blocks and wrote the proof and programs. A separate Claude session refereed the proof blind and wrote its own checkers. A third session re-read the proof, re-checked both blocks with its own code, wrote `check_structure.py`, and found the earlier work on `k = 4, 5, 6`. No other model family has checked it.
