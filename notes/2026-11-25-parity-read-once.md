# Parity read-once branching programs from the hierarchy paper (2026-11-25)

Exploration with Evan, following yesterday's failed number-on-forehead attempt
(`2026-11-24-tensor-geometry-release.md`). Informal. Everything here is conditional on
OpenAI's unverified "Paths, trees and grids separate Valiant's hierarchy" (Nov 24, 2026);
I read its Sections 2–4 in LaTeX and did not check its proofs or the Lean.

## Why this target

Yesterday's lesson: tensor prices handle a sum of pieces where each piece has low rank
across *its own* cut. Number-on-forehead protocols have no such cut. Read-once branching
programs do: cut each path after it has read k of the variable groups.

## The observation

A parity read-once branching program (⊕BP1: nondeterministic, accepts when the number of
accepting paths is odd, and no path tests a variable twice) is an algebraic branching
program over F_2: label a 1-edge of a node testing x by x, a 0-edge by 1+x, a guessing
edge by 1. Every path product is multilinear, so the program computes a multilinear
polynomial that agrees with the function on {0,1}^n. Such a polynomial is unique. So:

> ⊕BP1 size of f  ≥  ABP size over F_2 of the multilinear extension of f.

(Syntactic read-once is needed. With only "consistent paths read once", an inconsistent
path contributes x(1+x) = x + x², which pollutes the multilinear part.)

The hierarchy paper claims superpolynomial lower bounds for *general* ABPs, over every
field, for graph state sums Z_{G,q}(X) = Σ_{a ∈ [q]^E} Π_v X_{v, a|E(v)}. These are
multilinear with 0/1 coefficients. Over F_2 their Boolean function is

> PARITY-LABEL_G(X) = parity of the number of edge labelings a ∈ [q]^E such that every
> vertex table X_v has a 1 at the entry a|E(v).

Corollary 1 (their Theorem 1.1 / Thm "b", read over F_2). For the complete binary tree
with ⌊log 2n⌋ levels and q = n, PARITY-LABEL is computable in polynomial time (bottom-up
dynamic programming), has N ≈ n^4 input bits, and every ⊕BP1 for it has size
n^{Ω(√log log n)}. Superpolynomial, barely.

The same holds with F_p and "number of accepting paths ≡ 0 mod p" programs, and over Q
for programs that must output the exact count.

## A stronger bound from the same lemmas (my calculation)

The paper wants a witness inside VP, so it uses trees, where good cuts are scarce. For a
branching-program bound alone an expander is better. Their two lemmas:

- Lemma "prefix": an ABP with s vertices on d slots gives, for any fixed k, a
  decomposition of the coefficient tensor into at most C(d,k) ≤ 2^d pieces, one per
  k-subset U of slots, each of rank ≤ s across U | rest.
- Lemma "single" (proof): with terminals at ±unit vectors on one axis per edge, a piece of
  rank R across a cut with b crossing edges has price ≤ 2ew − λ(w√b − log R) + ewλ²,
  w = log q, e = |E|; the target has price 2ew; summing L pieces costs δ(S)·log L with
  δ(S) = O(√log e).

Take G 4-regular on d vertices (e = 2d) with every ⌊d/2⌋-subset having at least cd
crossing edges. If log s ≤ w√(cd)/2 then, with λ = √(cd)/(4e), every piece has price
≤ 2ew − wc/32. The sum penalty is O(d√log d). So a contradiction follows as soon as
d ≤ c′·w/√log w, which is far beyond the paper's stated range d ≤ w^{1/3} (they needed
uniformity in b ≥ 1; here b is linear in d). Hence

> log s ≥ ½·w·√(cd) = Ω(w^{3/2}/(log w)^{1/4}),

i.e. with N = d·q^4 input bits, size ≥ exp(Ω((log N)^{3/2}/(log log N)^{1/4})).

Corollary 2. For such G (found by brute force, since d ≈ log N), PARITY-LABEL_G is in
⊕P, is computable in quasipolynomial time, and needs ⊕BP1 size and general ABP size
exp(Ω̃((log N)^{3/2})). For comparison the paper's grid bound is n^{Ω((log n)^{1/12})}
for circuits; this is n^{Ω̃(√log n)} but only for branching programs.

Ceiling of this route: the piece count 2^d caps d at about w, so quasipolynomial is the
most Lemma "single" can give. Exponential bounds would need a different way to pay for
the sum.

## What does not follow

- Read-k (k ≥ 2) parity programs: a slot read on both sides of a cut shares its whole
  index across the cut, and paths like 1,2,…,d,1,2,…,d straddle every cut.
- Parity branching programs with no read restriction, or Boolean formulas over {⊕, ∧}:
  they compute some polynomial agreeing with f on the cube, not the multilinear one.
  (As it must be: those would separate ⊕L or NC¹ from P.)
- Anything about single-bit "sites": the argument needs the slot structure.

## Status of novelty

Literature check by a research agent (web search, same day); I did not open the papers myself.

- Superpolynomial lower bounds for general ⊕BP1 are open in the published literature.
  The best is Ω(n²/log² n): Ben Lee Volk, "A Lower Bound for Read-Once Parity Branching
  Programs", arXiv:2607.05944 (July 2026), which states the superpolynomial question as
  open and cites Jukna's book, Research Problem 16.14. Before that, n^{3/2}/log n.
  My recollection "no bound known" was too strong; "nothing superpolynomial" is right.
- Volk's paper already has the translation used above (his Claim 2.6: ⊕BP1 size is at
  least the syntactically multilinear ABP size over F_2 of the multilinear polynomial).
  So the reduction is not new. The best syntactically multilinear ABP bound was also
  quadratic (Alon–Kumar–Volk).
- Restricted models have exponential bounds: oblivious (Jukna), graph-driven variants
  (Bollig–Waack–Woelfel; Brosenne–Homeister–Waack), and the nondeterministic (OR) case
  via multi-partition communication (Ďuriš–Hromkovič–Jukna–Sauerhoff–Schnitger).
- Neither the OpenAI paper nor the Anthropic repository mentions read-once or Boolean
  branching programs (checked by grep and by the agent). The agent, asked only for the
  literature, drew the same inference independently.

So: the reduction is known, the algebraic theorem is OpenAI's claim, and what is ours is
putting them together (Corollary 1) and the expander calculation (Corollary 2). If the
hierarchy paper holds, Corollary 1 answers a textbook open problem and Corollary 2 gives
the quantitatively strongest bound I know how to get from its lemmas. Both are small steps.

Also returned, for yesterday's question: no standard notion of "cylinder-intersection
rank over a field" for number-on-forehead protocols turned up, and nothing linking it to
the no-three-way-interaction models of algebraic statistics. Unconfirmed either way.

Links: https://arxiv.org/abs/2607.05944 · https://eccc.weizmann.ac.il/report/2026/001/ ·
https://eccc.weizmann.ac.il/report/2001/066/ · https://eccc.weizmann.ac.il/report/2023/212
