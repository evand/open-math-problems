# Session notes, 2026-11-24: the "tensor geometry" release (ω = 9/4 and friends)

**Read the three correction sections first** ("Corrections to the above", "RH correction" and "Navier–Stokes correction", all near the end). Earlier sections are left as written during the session and contain statements later found wrong (the release was nine manuscripts, not seven; the two labs' VP ≠ VNP papers were hours apart; RH does have an AI-written guide).

Informal notes from a conversation with Evan. Reactions and context, not audits.
Nothing here is verified: I read LaTeX sources (intros, key sections, READMEs, the
Lean scope docs), not proofs and not Lean code. "Claimed" is implied everywhere.

## How the conversation went

1. Evan asked, cold: which is the bigger deal, circuit lower bounds in general or the
   matrix multiplication exponent? I said circuit lower bounds by a wide margin, that
   most people expect ω = 2, that a superlinear general-circuit lower bound "would be a
   shock", and that ω > 2 would outrank ω = 2 because it is itself a lower bound.
2. He then linked "The matrix multiplication exponent is nine fourths" (openai/math,
   Nov 24) and pointed at the abstract's last line: a smaller exponent "would compress
   tensor networks enough to violate a lower bound for testing whether the entries in
   each of several independent lists are distinct."
3. That lower bound is a superlinear bound for an easy explicit function, cited to two
   same-day companions. Following them turned up a seven-paper release on one framework.

Score on my own prior: importance ordering right; direction of ω wrong (I'd have bet
on 2); "shock" was the correct word for what was sitting behind the last line.

## What was released on Nov 24 (all citing one geometry paper)

| Paper | Claim | Lean (per scope docs 379/107/130/109) |
|---|---|---|
| Euclidean geometry in the asymptotic spectrum of tensors | Over every field, tensors with indices placed in Hilbert space get "prices" (logs of Strassen spectral points): a binary wire costs its Euclidean length; a label shared among sites S costs the mean width of conv(S) | finite-dimensional case yes; Hilbert-space extension no |
| Paths, trees and grids separate Valiant's hierarchy | VF ⊊ VBP ⊊ VP ⊊ VNP over every field; n×n grid state sum needs n^{Ω((log n)^{1/12})} | three strict inclusions yes; the explicit exponent no |
| Circuit lower bounds for Hamiltonian cycle and the permanent | exp(c log²N/(log log N)²), border model; 2^{N^ε} in characteristics that "admit ports" | superpolynomial exact bound yes; quantitative/border no |
| The matrix multiplication exponent is nine fourths | ω_F = 9/4 over every field; ⌈n^{9/4}/2⌉ nonscalar gates at every n ≥ 2; rectangular formula; α = 1/2 (paper text says 1/2 ≤ α ≤ 2/3, scope doc says = 1/2); refutes Strassen's tight-tensor conjecture | exponent yes; per-n gate bound no |
| Logarithmic exponent of finite Fourier transforms | DFT / Walsh–Hadamard cost N(log N)^{1/2+o(1)} linear gates, both directions | both bounds yes; polynomial-multiplication lower bound no |
| Logarithmic exponent of integer multiplication on tapes | multitape TM in n(log n)^{1/2+o(1)}; Ω(n√log n) under "Weak ETH" (no 2^{O(v^{1-η})} 3-SAT) | yes; division and square root no |
| An exponential bound for sunflowers | more than B_r^k sets of size ≤ k contain an r-sunflower | existence of some base C_r yes; the explicit B_r no |

Upstream of these: Oct 2 "ω ≤ 9/4" (so "the upper bound was known" = known for seven
weeks; extended to all fields by Amanov–van den Berg–Zuiddam, arXiv 2610.30054) and
Oct 25 "The Exponential Time Hypothesis is False". Also cited: "Claude (Anthropic),
A 2^{o(n)} time algorithm for 3-SAT", Hexagon preprint 2610.00577, Oct 27; and
Khoruzhii, "Crossing decomposition for subquadratic noncommutative circuits"
(Lemmata, Nov 2–4). The geometry paper says its crossing identity builds on the last two.

## ETH and how it connects

- Oct 25 claim: deterministic #k-SAT in 2^{n/(log n)^{1/2+o(1)}}, polynomial space
  (2^{O(n/√log n)} at bounded clause density). Refutes ETH, SETH, Gap-ETH, NSETH, #ETH.
  Corollaries stated there: 2^{o(v)} counting of colorings / independent sets, perfect
  matchings in 2^{o(v+e)}, and E^NP needs > c·n·√(log n) gates infinitely often (via
  Williams 2013 + Žák + Jahanjou–Miles–Viola local reductions).
- Engine: an Alman–Williams-style polynomial that matches (−1)^j on a short interval,
  turned into "replacement forms" so a sum over shared variables factors into groups
  after fixing a few measurements. The appendix redoes it as tensor-network contraction.
- The savings is the bound. Williams's argument turns "SAT for size-s circuits in
  2^{n/a(n)}" into "E^NP not in size n·a(n)". So 2^{n/√log n} and n√log n are the same
  fact seen from two sides.
- November is the other half: (a) the compression identities become a tool inside
  diagonal arguments (hypothetical small network → evaluate it on yourself → Z = Z + 1);
  (b) matching lower bounds say the √log saving is all there is, for linear circuits
  and (conditionally) tapes; (c) the hypothesis retreats to "Weak ETH", which sits
  exactly beyond what the October algorithm reaches.
- ETH is false "barely". 2^{n/√log n} changes no practical SAT instance. What it kills
  is the foundation of fine-grained complexity: SETH-based hardness (edit distance, LCS,
  Fréchet, diameter) now rests on OVC or unbounded-width CNF-SAT hardness, neither refuted.
- The tape-multiplication lower bound is a fine-grained reduction run backwards with
  √log precision: fast multiplication ⇒ better compression ⇒ too-fast SAT.

## The √log pattern

Where it shows up: SAT exponent n/√log n; E^NP bound n√log n; DFT N√log N; polynomial
and integer multiplication n√log n; routing bound Ω(r√log q) in the no-ports case;
Fourier robustness budget 2^{√log N/8} sparse errors per row; the d/√log d transport
saving behind the permanent bound.

One phenomenon, two faces:
- Algorithm side = central limit theorem. A transform on m = log N binary coordinates
  is a product of m commuting sign operators; the product is the parity of a count; over
  a batch the count is binomial and lives in a window of width ~√(m log m); a polynomial
  of that degree matches parity on the window; repair the rare misses exactly.
  (Alman–Williams 2017 used exactly this to show Walsh–Hadamard is not rigid.)
- Lower-bound side = the geometry is Euclidean. Wire cost is ℓ2 distance, so
  independent directions add in quadrature: character table at a 1×L rectangle costs
  (L + √(1+L²))·log N against (L+1)·log N for a permutation; the gap ½L²·log N is
  visible at L ≈ 1/√log N. Shared labels cost mean width, a Gaussian maximum.
- An ℓ1 or tree geometry would give log N (one layer per coordinate, i.e. the FFT).
  ℓ2 gives √log N. The theorem says the truth is ℓ2.
- Analogy I like (mine, not the papers'): Leighton–Rao (flows/LP, log n) versus
  Arora–Rao–Vazirani (ℓ2² metrics/SDP, √log n), with expanders as the extremal objects
  in both stories. The network coding conjecture is the "flow is optimal" belief.
- Where it is absent: 9/4 itself (exponent-level, from a tripod: perimeter 6 over
  shared-label rate 8/3), and the hierarchy's (log n)^{1/12}.

## The "single point of failure"

Everything cites the geometry paper, but it is three layers, not one lemma:
1. Algebra ⇒ geometry: prices of any spectral point satisfy the triangle inequality,
   are convex along geodesics, and are CAT(0). If a Euclidean flat exists, the price of
   a shared label on it is forced to be mean width.
2. Flats exist in every dimension over every field. Proved by contradiction: a largest
   flat ⇒ cube exclusion ⇒ expander "port graphs" ⇒ compression ⇒ a universal
   computation that simulates itself and returns Ẑ + I.
3. Non-Euclidean input per application: Euclidean flats alone give only ω ≥ 2 ("a
   different geometry is needed to reach 9/4"); the permanent bound needs the
   ports / no-ports dichotomy (Mendel–Naor-type nonlinear Poincaré inequalities).

Reading: it is the unlocking idea (a rank-like measure that is additive on direct sums
and so survives sums of alternatives, which is where flattening-rank methods die), and
the risk is correlated rather than single. Hierarchy, Fourier and sunflowers lean on
layers 1–2; matmul and the permanent also on 3; the diagonal template is shared with
the VNP "with expansion" branch. The foundation is also the most formalized layer.
Strassen 1988 already said such functionals exist and jointly decide asymptotic rank;
what was missing for 38 years was a way to name enough of them.

Oddest feature: a statement in multilinear algebra / metric geometry proved by
diagonalization. Nearest precedent in spirit is MIP* = RE ⇒ Connes embedding fails.

## Historical placement

Statements a 1980 complexity theorist would recognize instantly: all of them.
Ingredients available in the 20th century: Strassen's division elimination (1973) and
asymptotic spectrum (1986–91); Bini/Schönhage border rank; Batcher and Beneš networks;
Valiant's rigidity and VP/VNP (1977–79); Morgenstern's bounded-coefficient FFT bound
(1973); hierarchy theorems, Žák; GapP; Cartier operator; Alexandrov/CAT(0) geometry,
ultralimits.
Genuinely 21st-century dependencies: Williams's algorithms-to-lower-bounds method
(2010–13); the polynomial method in algorithms and Alman–Williams non-rigidity (2014–17);
ETH/SETH/sparsification (2001); Mendel–Naor nonlinear spectral calculus and expanders
with respect to Hadamard spaces (2014–15); quantum functionals (2018); GCT/border
complexity; Harvey–van der Hoeven (2019); proof assistants.

Shape: diagonalization (dead for general circuits since Baker–Gill–Solovay 1975) and
combinatorial measures (dead since Razborov–Rudich 1994) appear as the two arms of one
win–win. Williams 2010 was the first hybrid; this is the hybrid with a far stronger
algorithmic engine and a measure that is not a rank.

Multiplication history rhymes: Kolmogorov's n² conjecture (1960) fell to Karatsuba in a
week; Schönhage–Strassen's n log n conjecture (1971) was reached in 2019 and is now
claimed not optimal; the FFT's n log n stood 61 years. For matrices the surprise runs
the other way: the "natural" guess ω = 2 is the one that fails.

Not touched: Boolean P vs NP. Boolean-side bounds are n·polylog or n^{1+δ}.

## Against the list's pre-registrations

- #78 (Aug): "astronomically far from the superpolynomial bounds VP ≠ VNP needs." Three months.
- #2: "we can't even prove weak circuit lower bounds" is the clause now claimed false; P vs NP itself stands.
- #74 was posed as "ω = 2?". Resolves no. October's "axis blind to direction" flaw again, but here the refutation is the more valuable direction (opposite of Hadwiger).
- "Scan for quantitative distance" (graded wrong in October) does well: ω, sunflower #60, VP vs VNP.
- Off-list: ETH/SETH, FFT optimality, integer multiplication, Strassen's tight-tensor conjecture.

## Tier reading, and predictions to grade later (written Nov 24, release day)

Evan's summary: not named A tier; B headline, something more buried in the details.
My version: B headline (#78, #74, #60, plus off-list ETH), with an S-tier graze in the
details (#2's "can't even prove weak circuit lower bounds" clause), analogous to
quasi-RH against #1. The list deliberately has no slot for techniques apart from the
theorems they prove, because theorems are harder to fool ourselves about. So the
technique judgment is cashed out as theorem predictions:

- Expect to fall via this framework: VNP versus quasi-polynomial size in every
  characteristic (so far 2^{N^ε} only in "port" characteristics); more explicit
  asymptotic-rank / exponent values.
- Expect NOT to fall without a new idea: any quadratic Boolean circuit lower bound for
  an explicit function; rigidity of an explicit matrix in Valiant's regime (the Fourier
  bound stops at 2^{√log N} errors per row, where Alman–Williams non-rigidity begins).
- Speculative, low confidence: a number-on-forehead communication lower bound strong
  enough for new small-depth modular-gate (ACC-type) circuit bounds.
- If the first group stalls or the second falls quickly, my read of the technique was wrong.

Grading caveat: seven results from one idea are not seven independent hits. Counting
settlements per tier overstates the evidence if the framework is wrong and understates
the event if it is right.

## Earlier sessions (recovered from chat logs; no notes were written at the time)

- **Oct 27, ETH.** Read the OpenAI paper's overview. Verdicts
  then: ETH should have been on the list at B tier next to Unique Games (a coverage
  miss, not to be added retroactively); the algorithm is galactic (beats PPSZ around
  n ≈ e^(2,000,000) by rough arithmetic); Impagliazzo's five worlds unaffected, the
  milestone that would matter is 2^{n^{o(1)}}. Context recorded: a working group led by
  Impagliazzo, Paturi and Ryan Williams was to examine it; Manifold ETH went 82% → 2%.
  Offered README annotations were never written.
- **Nov 24 early morning, VP ≠ VNP.** Read
  anthropics/formal-math `vp-vnp/`: "VP ≠ VNP over every field" by "Claude (Anthropic)",
  merged Nov 23, 2^{Ω((log m)^{4/3})} for Hamiltonian cycle and the permanent, border
  version included, Lean statement file, no human check. Proof shape noted then: prices
  from Strassen spectral points, a crossing-wires identity forcing CAT(0), a "flat"
  versus "contracting" dichotomy the paper cannot decide, and an indirect
  diagonalization V = 1 + V in the contracting case. Verdict then: biggest lower bound
  complexity theory has had; still B tier on the "what a solution buys" axis; ETH
  ranked above it. The sibling `eth/` folder (Claude's 3-SAT paper, Oct 27) was not read.
- **Nov 21:** timeline context (July Jacobian counterexample, August
  Astra batch, Oct 6 openai/math release of 722 manuscripts, Nov 20 Lean-only RH).

## Putting the two labs side by side (the part I had not connected before today)

- Anthropic's VP ≠ VNP (Nov 23) and OpenAI's (Nov 24) have the same skeleton: prices,
  CAT(0) via a crossing identity, a geometric dichotomy nobody can decide, and a
  self-simulation contradiction in one arm. One day apart.
- OpenAI's Nov 24 papers do not cite the Anthropic VP ≠ VNP paper (checked the three
  bibliographies). They do cite Claude's 3-SAT paper, Appendix B, plus Khoruzhii, as the
  source of the crossing decomposition, and their own ETH paper for compression.
- So the visible lineage is: OpenAI ETH (Oct 25) → Claude 3-SAT with the crossing
  decomposition (Oct 27) → Khoruzhii (Nov 2–4) → both VP ≠ VNP proofs (Nov 23, 24).
- Differences: OpenAI's bound is stronger (log²/(log log)² in the exponent versus
  (log)^{4/3}); OpenAI claims flats exist in every dimension, which looks like it bears
  on the "flat or contracting?" question the Anthropic paper left open, though its own
  ports dichotomy remains; and OpenAI pushes the framework sideways into ω, Fourier,
  multiplication and sunflowers. Not checked: whether the two dichotomies are the same.
- Open question worth a future session: read Claude's 3-SAT paper (never read in any
  session) and compare its Appendix B with the OpenAI geometry paper's curvature section.

## Corrections to the above (from the list-update agent's survey, same day)

- The Nov 24 release was nine manuscripts, not seven: the other two (Lean scope 380) are
  strongly polynomial linear programming (Smale's 9th) and a refutation of the polynomial
  Hirsch conjecture. They do not use the tensor framework.
- OpenAI also posted its own "VP and VNP are different" on Nov 23 (exp(Ω((log n)^{5/4})),
  said to date from Nov 6), about 3.5 hours after Anthropic's merge. So the two labs'
  separations are hours apart, not a day; the Nov 24 papers subsume OpenAI's first one.
- Missed entirely above: OpenAI's Oct 25 local-smoothing paper (Kakeya in every dimension,
  #44), the K3 withdrawal affecting #5/#6, and the Nov 20 Lean-only RH (Alpöge with Claude).
- The agent could not find "#ETH" in the ETH paper; I did read it there (the related-work
  section says the algorithm "therefore refutes #ETH"). Left as written.

## Exploration: can prices give number-on-forehead (NOF) lower bounds?

Evan suggested exploring this as an open-ended question. Pre-stated guess before starting
(said in chat, not written down first, so discount it): most likely outcome is a quick
obstruction. That is what happened, and the obstruction is informative.

### Setup (mine; standard ingredients)

- k players, x_j in [N], N = 2^n. T_f = the k-party tensor of f, local dimension N.
- A c-bit NOF protocol writes T_f as a sum of at most 2^c cylinder intersections
  C(x) = prod_i g_i(x_{-i}), g_i ignoring coordinate i.
- More generally call C a *cylinder product* when the g_i are field-valued. By the usual
  Håstad–Goldmann argument plus characters, SYM∘AND_{k-1} circuits with s terms give T_f
  as a sum of s+1 cylinder products (and MOD_m∘AND_{k-1} gives m of them). So a lower
  bound on "cylinder rank" for k = polylog(n) is an ACC-type bound.
- Cylinder products with k = 3 are exactly the tensors with no three-way interaction
  (the toric variety of the hierarchical model whose facets are all (k-1)-subsets);
  cylinder rank is rank with respect to that variety. Counting gives generic cylinder
  rank at least N/k, so this relaxation has no built-in 2^{-k} loss. (For GIP it is weak
  for a different reason: over F_2 GIP is a sum of n rank-one terms.)
- Price bound: by the ordinary-sum inequality, for any placement x of the k legs,
  c ≥ (H(T_f; x) − sup_C H(C; x)) / δ(S). Since any f is a sum of 2N cylinder
  intersections, sup_C H(C) ≥ max_T H(T) − δ(S)·(n+1): the window is one "shared label"
  wide. Best conceivable outcome at a symmetric Euclidean placement: c ≥ Ω(n/√log k).
- Upper bound for everything: send all legs to a center, H(T; x) ≤ n·Σ_j d(x_j, c)
  (the "star" bound). The natural supply scheme for a cylinder product (put each g_i at
  an auxiliary site, share each x_j among X_j and the k−1 auxiliary sites) is minimized
  at the centroid and gives the same star bound, so no saving is visible from above.

### The obstruction

- GIP and disjointness are dead on arrival: as ±1 (resp. 0/1) tensors they are n-th
  tensor powers of a rank-2 tensor, locally equivalent to the diagonal Δ_S(N), whose
  price δ(S)·n is also attained by a cylinder intersection (equality). Any explicit
  candidate must be an XOR/AND-composition of a gadget with at least 3 values per player.
- The real problem: the circuits paper's own near-extremal tensors are cylinder products.
  Its "Exterior near-star estimate" (Thm ext:star) says tensors of minors of
  (C ⊗ I_ℓ), C an (N/2)×N Vandermonde matrix, reach the star bound up to an additive
  C_0·M·(1 + N/q²)·log N at unit sites with barycenter at the tip of any Hadamard cone
  with homogeneous prices (Hilbert placements included).
- A minor of C ⊗ I_ℓ factors over the ℓ copies; each factor is a Vandermonde minor
  ∏_{i<j}(t_j − t_i), a product of *pairwise* functions of the columns; the reordering
  sign is pairwise too. So, grouped by site, the tensor is (support indicator) ×
  (product of two-site functions). The per-copy weight constraint is a sum of N+1
  rank-one terms by characters, costing δ·ℓ·log(N+1), negligible against δ·n once
  q ≫ log N.
- Hence at centered unit placements cylinder products (indeed pairwise-interaction
  tensors) come within o(δ·n) of the maximum price of any tensor of that format, so
  H(T_f) − sup_C H(C) = o(δ n) and the method gives nothing.
- Numerical sanity check (`scratch/check_minors.py`, exact arithmetic, small cases
  up to 3 sites × 3 columns and 2 copies): zero violations of the no-three-way-interaction
  "cube ratio" identity among 372 testable cubes. This checks my algebra, not their theorem.

### What it means

Prices detect bottlenecks (few bits crossing some cut, the easy class in the circuit
proofs), not interaction order. NOF protocols have no bottleneck: every piece of a
protocol sees all but one input. A pairwise "free-fermion" tensor is already as expensive
as anything, so k-wise versus (k−1)-wise structure is invisible to star-saturation.

Caveats: relies on my reading of an unformalized, unverified theorem (ext:star) and of
"exterior value" as a price of the sector tensor; says nothing about non-centered or
non-unit placements (no reason for hope there, but not excluded); does not touch the
other arm of the framework (compression + diagonalization), which is how Williams got
ACC bounds in the first place.

### Where I'd look next

1. Communication over a network topology (players at nodes of a graph, cost counted per
   edge; Chattopadhyay–Radhakrishnan–Rudra and successors). That problem is literally
   "wires cost distance", is bottleneck-shaped, and its known lower bounds lose log
   factors through ℓ1 embeddings. Needs: which graph metrics occur as spectral spaces.
2. The algebraic reformulation on its own: explicit equations for secant varieties of
   the no-k-way-interaction toric variety would give NOF/ACC bounds with no price at all.
   Probably hard and possibly known under another name; worth a literature check.
3. The compression arm for ACC-type classes.

## RH correction (Evan, same evening)

Evan pointed out that RH does have a claimed human-readable write-up, AI-written and
not human-read. Checked: Michael Rubinstein (Waterloo) hosts a 265-page "working guide"
for the zeta case (v2, Nov 22; v1 was 164 pages), written with Claude, Codex and Gemini.
By its own description it is not a proof: it reduces RH to thirteen numbered hypotheses
and takes the rest from the Lean development. The same page reports his full machine
check finishing Nov 21 with no errors, and links independent checks by Sutherland and
Arledge. The list-update agent's "no human-readable proof exists" and "one partial outside
check" came from a single notes file in the community repo and were both stale; README and
TODO now say what the Rubinstein page says. My own "17 million lines with no human-readable
proof" line in chat was wrong in the same way.

## Navier–Stokes correction (Evan, same evening) and tier tally

Evan asked whether we had caught Navier–Stokes "in multiple forms", unforced as well as
forced. We had not: the list's October note at #7 said "no regularity and no blowup ...
the Millennium problem is untouched", which was wrong when written.
- Forced: OpenAI, Sept 8, blowup with smooth forcing (Clay alternatives C and D), Lean.
  Read only via an NYU Shanghai write-up, not the primary announcement.
  (Nov 26: primary sources read. OpenAI's post, the paper's Theorem 1.1 and the Lean
  repository openai/NavierStokesAndEuler support the README's description; the Lean hedge
  was dropped. arXiv 2610.08144 finds places where the Lean proves weaker intermediate
  estimates than the paper states, and claims no error in the theorem. The "porous-medium"
  item came only from the write-up and was removed.)
- Unforced: Alpöge–Buckmaster, Nov 20, tristanbuckmaster/navier-stokes. Primary README read.
  Lean is conditional: profile ⇒ breakdown, certificate ⇒ profile; the certificate and the
  interval-arithmetic check are not released; package patched on release day, not rebuilt.
- Also added: #20 Lindelöf is a corollary of the claimed RH.

Tally of claims as of Nov 24 (claimed, unverified; my classification of "progress"):
- S (3): 1 claimed proved (#1 RH, with GRH for Dirichlet L-functions only); 2 partial (#2, #3); 0 untouched.
- A (15): 1 claimed proved (#17); 1 claimed refuted (#7, blowup); 6 partial (#4, #5, #6, #15, #16, #18)
  plus a toy case at #8; 6 untouched (#9–#14).
- B (75 with addenda): 13 claimed proved (#20 by corollary, #25, #39, #45, #47, #56, #58, #60, #73, #78,
  #84, #103, #110); 4 claimed refuted (#57, #68, #74, #108); 17 partial (#22, #27, #30, #33, #44, #46, #52,
  #54, #59, #63, #65, #69, #75, #80, #83, #107, #109); 41 untouched.
- C (14): 0 named entries settled; 3 with neighbours or bundled parts hit (#88, #92, #94); 11 untouched.
- Cursed (4): untouched.
