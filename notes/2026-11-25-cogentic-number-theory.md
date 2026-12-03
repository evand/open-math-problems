# Cogentic (Google Research) number-theory + algorithms batch (2026-11-25)

Quick reference for a future agent deciding what to read. Everything here is
**unverified**: each paper is a PDF only; all claim a "complete Mathlib-only Lean 4
formalization" that "will be released in a companion submission" — i.e. **the Lean is
not in the repo and cannot be checked today**. Same harness (Cogentic, arXiv:2609.40324)
on Gemini 4; "no human interaction other than the initial prompt." Treat the whole batch
as one source: an impressive pile of extraordinary claims that is, right now, uncheckable.

Repo (pinned): `google-research/google-research` @ `4a7bc8ab`,
dir `cogentic_research_papers/`. PDFs don't extract to text; READMEs/abstracts only.

## The batch (dir → one-line claim → relevance)

Nov 25:
- `integer_factorization/` — unconditional Las Vegas factoring in **L_N[1/3, 105]**.
  *Big if true:* closes the famous heuristic(NFS)↔rigorous gap, 1/2→1/3. Only matches the
  NFS exponent; constant is galactic (RSA-2048 ≈ 2^6380 ops; slower than trial division
  below ~14k digits). No crypto relevance. Prior rigorous record: Lenstra–Pomerance L[1/2].
- `discrete_logarithm/` — DLP in **fixed/small-characteristic** F_{p^n}, unconditional Las
  Vegas, **sub-quasi-polynomial** exp((2+o(1))/lnlnln n · (ln n)²) = (pn)^{o(log n)}.
  *More surprising:* beats both heuristic AND the rigorous record (Kleinjung–Wesolowski
  2022, exp(2.885 (ln n)²)) — passes the believed quasi-poly barrier. But the gain is just
  2.885 → 2/lnlnln n (~2.7× at n=2^1000, never >~3); both bounds sit at exp(~10^6), unrunnable.
  Small-char DLP is the already-dead regime; prime-field DLP / ECDLP untouched.
- `deterministic_factoring_l34/` — deterministic factoring L_N[3/4], order-splitting, and
  **deterministic QNR mod p in L_p[1/2] without GRH**. Real open problems (QNR normally needs
  GRH). Unread beyond abstract.
- `logrank_conjecture/` — **"Breaking the square-root barrier for the log-rank conjecture."**
  *Flagged:* directly in communication complexity (the area of the NOF / branching-program
  exploration, `2026-11-25-parity-read-once.md`). Log-rank is a named open problem. **Worth a
  real read if that thread resumes** — unread so far.
- `edge_reconstruction/` — unconditional edge reconstruction of simple graphs of linear
  density (reconstruction conjecture, special case). Unread.

Nov 23: `subadditive_prophet_inequalities/` (O(lllog m) prophet ineq.),
`fictitious_play_convergence/` (poly dimension dependence).
Nov 18: `vc_sample_compression/` (near-quadratic sample compression for all VC classes —
a known open problem in learning theory). Oct 30: `ce_convex_games/` (hardness of approx
correlated equilibria, 2-player convex games). All unread.

Dec 3 (`d1d2e90`, pointing to `google-deepmind/superhuman/tree/main/cohen_lenstra`):
- `cohen_lenstra/` — Carlo Pagano + Cogentic (Gemini 4; with Aletheia 2): two papers on
  Cohen–Lenstra heuristics — average size of the 5-torsion subgroup in class groups of
  imaginary quadratic fields equals 2, and bounded second moment of 3-torsion in class
  groups of quadratic fields (3 divides the class number of a positive proportion of both
  real and imaginary quadratic fields). Same Lean status: formalized by Cogentic on
  standard axioms, code "will be added here shortly." Unread beyond README.

## Verdict for the list

None belongs in a tier yet: Lean asserted but not released ⇒ same bucket as the OpenAI
tensor papers but one notch weaker on checkability (artifact not even downloadable). If any
gets logged, mark it "claimed, Lean not released, unverified." The factoring one is the
cleanest "will-probably-hold-but-unverified" candidate; the discrete-log one is where I'd
most expect a hidden descent-step error, since it claims to pass a believed barrier.
