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

Literature check, 2026-11-25 by web search and re-done 2026-11-26 against the sources.
Read in full: Volk's paper. Read as abstracts only: the ECCC reports. Not opened: Jukna's
book, Brosenne–Homeister–Waack. Nothing after July 2026 was searched for.

- Superpolynomial lower bounds for general ⊕BP1 are open in the published literature, as
  of Ben Lee Volk, "A Lower Bound for Read-Once Parity Branching Programs",
  arXiv:2607.05944 (7 July 2026). His Theorem 1.2 is the best bound, Ω(n²/log² n). Before
  it, Ω(n^{3/2}/log n) by Nečiporuk's method (attributed to Pudlák, written up in
  Karchmer–Wigderson 1993). My recollection "no bound known" was too strong; "nothing
  superpolynomial" is right.
- The open problem is Jukna's book, Research Problem 16.14. Volk describes it once as
  asking for *exponential* bounds and once as super-polynomial; I have not read Jukna's
  wording. Our bounds are superpolynomial and at best quasipolynomial, so they would not
  meet an "exponential" reading.
- The translation used above is Volk's Claim 2.6: "If f requires syntactically multilinear
  ABPs of size S, then f_bool requires read-once ⊕-BPs of size S" (he also notes the
  converse, so the two sizes agree in his model). His size counts edges, his programs are
  edge-labelled, and his ABP edges carry a constant or a function of one variable. The
  inequality displayed above, with general ABPs, is weaker and follows from his. The
  hierarchy paper's lemma counts vertices; that does not matter for superpolynomial bounds.
- Volk also states the route: superpolynomial ⊕BP1 bounds "would follow from
  super-polynomial lower bounds for syntactically multilinear algebraic branching
  programs" (his Section 5). So Corollary 1 is the implication he names, applied to a new
  claimed input.
- The best lower bound for syntactically multilinear ABPs was almost quadratic,
  Ω(n²/log² n): Alon–Kumar–Volk (proved for circuits, building on Raz–Shpilka–Yehudayoff),
  and still the best according to Fabris–Limaye–Srinivasan–Yehudayoff (ECCC TR26-001).
- Restricted models with exponential bounds: oblivious (Jukna, per Volk); well-structured
  graph-driven ⊕BP1 (Bollig–Waack–Woelfel, ECCC TR01-073); and nondeterministic (OR)
  read-once programs via multipartition communication (Ďuriš–Hromkovič–Jukna–Sauerhoff–
  Schnitger, ECCC TR01-066). Brosenne–Homeister–Waack studied general graph-driven ⊕BP1
  and proved lower bounds in restricted settings; I could not confirm how strong.
- Neither the OpenAI paper nor the Anthropic repository mentions read-once or Boolean
  branching programs (checked by grep).

So: the reduction is Volk's, the route is the one he points to, and the algebraic theorem
is OpenAI's unverified claim. What is ours is noticing that the claim supplies the missing
input (Corollary 1) and the expander calculation (Corollary 2). If the hierarchy paper
holds, Corollary 1 gives the first superpolynomial ⊕BP1 lower bound, and Corollary 2 is the
quantitatively strongest bound I know how to get from its lemmas. Both are small steps.

Also returned, for yesterday's question: no standard notion of "cylinder-intersection
rank over a field" for number-on-forehead protocols turned up, and nothing linking it to
the no-three-way-interaction models of algebraic statistics. Unconfirmed either way.

Links: https://arxiv.org/abs/2607.05944 · https://eccc.weizmann.ac.il/report/2026/001/ ·
https://eccc.weizmann.ac.il/report/2001/066/ · https://eccc.weizmann.ac.il/report/2001/073/
