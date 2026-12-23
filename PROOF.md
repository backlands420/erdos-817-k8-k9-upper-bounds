# Proof of the block lemma (Erdős #817)

**Notation.** For a finite set `A ⊂ ℤ_{>0}`, `H(A) = {Σ_{a∈B} a : B ⊆ A}`. `g_k(n)` is the least `N` such that some
`A ⊆ [N]` with `|A| = n` has `H(A)` free of non-constant `k`-term APs. A subset of a valid set is valid, so `g_k` is
non-decreasing in `n`.

For a multiset `C` of positive integers write `m` for its size (with multiplicity), `s` for the number of distinct values,
`D = m − s`, and `S(C)` for the set of integer sub-multiset sums of `C` (so `0 ∈ S(C)`).

**Theorem.** Let `k ≥ 3`, `M ≥ 2` and suppose

1. the reduction map `S(C) → ℤ/Mℤ` is injective, and
2. `S(C) mod M` contains no `a, a+d, …, a+(k−1)d` (mod `M`) with `d ≢ 0 (mod M)`.

Then `limsup_{n→∞} g_k(n)^{1/n} ≤ M^{2/(m+s)}`.

(Hypothesis (1) implies no element of `C` is divisible by `M`, since such an element would collide with the empty sum.)

## Lemma 1 (digit sets)

For `r ≥ 0` let `X_r = {Σ_{i=0}^{r−1} M^i h_i : h_i ∈ S(C)}`. Then (a) `φ(h_0,…,h_{r−1}) = Σ M^i h_i` is injective on
`S(C)^r`, and (b) `X_r` contains no non-constant `k`-term AP.

*Proof.* Induction on `r`; `X_0 = {0}`. (a) If `φ(h) = φ(h')` then `h_0 ≡ h'_0 (mod M)`, so `h_0 = h'_0` by (1); cancel,
divide by `M` and apply the induction hypothesis. (b) Let `x_j = φ(h^{(j)})`, `j = 0,…,k−1`, be an AP with difference
`e ≠ 0`. Then `x_j ≡ h_0^{(j)} (mod M)` exactly (whatever the size of `h_0^{(j)}`), so the residues `h_0^{(j)} mod M`
equal `a + je (mod M)` and lie in `S(C) mod M`. By (2), `e ≡ 0 (mod M)`; then all `h_0^{(j)}` are congruent mod `M`,
hence equal to one `h_0` by (1). The numbers `(x_j − h_0)/M` lie in `X_{r−1}` and form an AP with difference
`e/M ≠ 0`, contradicting the induction hypothesis. ∎

Note that (2) must allow repeated terms (when the order of `e` mod `M` is below `k`): the reduced sequence can repeat.

## Lemma 2 (the set A)

Let `r > D`, with `r` even if `D` is odd. Let `G` be the circulant graph on `ℤ/rℤ` with offsets `1,…,⌊D/2⌋` and, if `D`
is odd, also `r/2`; it is simple and `D`-regular. List the extra copies of `C` (each value `v` of multiplicity `t_v`
contributes `t_v − 1` copies of `v`) as `L = (ℓ_1,…,ℓ_D)` and, at each vertex `i`, assign these labels bijectively to the
`D` edges at `i`; write `λ(e,i)` for the label of edge `e` at `i`. Put

    A = { v·M^i : v a distinct value of C, 0 ≤ i < r }  ∪  { λ(e,i)·M^i + λ(e,j)·M^j : e = {i,j} ∈ E(G) }.

Each formal element is `φ` of a vector in `S(C)^r` (one or two non-zero entries, each an element of `C`); different
formal elements give different vectors (different supports, or same support `{i}` with different values; `G` is simple),
so by Lemma 1(a) they are distinct positive integers and `|A| = rs + rD/2 = r(m+s)/2`.

For `B ⊆ A`, group the contributions by level: at level `i` the elements of `B` contribute labels from the multiset
"distinct values of `C`" ⊎ `L`, which is `C` itself; hence `Σ B = φ(h)` with `h_i ∈ S(C)`. So `H(A) ⊆ X_r`, and by
Lemma 1(b) `H(A)` has no non-constant `k`-AP. Finally `max A ≤ max(C)(M^{r−1} + M^{r−2}) ≤ 2 max(C) M^{r−1}`.

## Conclusion

For `n_r = r(m+s)/2` (over the admissible `r`, which have gaps at most 2), `g_k(n_r) ≤ 2 max(C) M^{r−1}`, so
`g_k(n_r)^{1/n_r} → M^{2/(m+s)}`; monotonicity of `g_k` handles the other `n`. ∎

## Certificates

`verify_blocks.py` checks (1) and (2) directly for each block of `blocks.json` (all `d = 1,…,M−1`, all start points):

* `k = 8`: `M = 65`, `C = {9,9,14,23,32,32,32,32,32}`, `m = 9`, `s = 4`, rate `65^{2/13}`. As `65^6 < 7^13`, this is below `7^{1/3}`.
* `k = 9`: `M = 115`, `C = {26,26,26,31,52,57,57,57,57,57,83}`, `m = 11`, `s = 5`, rate `115^{1/8}`. As `115 < 121 = 11^2`, this is below `11^{1/4}`.

The other two blocks (`k = 4` and `k = 6`) are only small test cases for the brute-force checker.
