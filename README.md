# Erdős Problem #860 — exact value h(101) = 214

## Problem

For n >= 2 let h(n) be the least L such that every open interval (m, m+L),
m >= 1, contains distinct integers a_p with p | a_p for every prime p <= n.
Estimate h(n). The asymptotic problem is open (Erdős–Pomerance upper bound,
Erdős–Selfridge and Ruzsa lower bounds; improvements July 2026). This package
is a finite partial result only. No prize is known for #860.

## Conventions (off-by-one matters)

An open interval (m, m+L) contains t = L-1 integers. A *deficient* window of
t consecutive integers (no system of distinct multiples for the primes <= n)
proves h(n) >= t+2. Exactness h(n) = t+2 requires a deficient t-window and
no deficient (t+1)-window.

## Result (25 December 2026)

**h(101) = 214.**

- Lower bound h(101) >= 214: explicit deficient window of t = 212 integers
  starting at a = 18450771924385. The 7 primes S = {71,73,79,83,89,97,101}
  have multiples in the window only at the 6 positions
  H = {58,62,70,141,143,159} (position j = a+j), a Hall deficiency.
  This re-derives the previously reported bound h(101) >= 214
  (erdosproblemaday submission reviewed 24 Dec 2026, which determined exact
  h(n) for primes n <= 97, ending h(97) = 202, and gave lower bounds
  h(101) >= 214, h(113) >= 292, h(131) >= 310).
- Upper bound h(101) <= 214: no deficient window of t = 213 integers exists.
  Proved by SAT UNSAT (CaDiCaL 1.9.5 via python-sat, 3419 variables,
  73770 clauses, 2497.59 s solver time; log in `logs/`).

## Encoding

Hall-deficiency formulation. Variables: s_p (prime p in the Hall set S),
r_{p,c} (multiples of p in the window are at positions j ≡ c mod p; exactly
one c per p — residues for distinct primes are independent by CRT), h_j
(position j is hit by S). Clauses s_p ∧ r_{p,c} ⇒ h_j for j ≡ c (mod p);
cardinality sum h <= sum s - 1 (totalizer encoding) and sum s >= 2.
Unit clause r_{2,0} (corrected justification, 2026-12-25): the original
text claimed this was without loss by translating the window; that
reason is wrong, since translation changes the hit set at the boundary.
The clause is nevertheless harmless: in a deficient window 2 cannot lie
in S (multiples of 2 occupy at least 106 of the 213 positions, while
|S| - 1 <= 25), and with s_2 false the clauses mentioning r_{2,c} are
vacuous, so fixing r_{2,0} excludes no deficient window. The same
argument gives s_p false for p = 3, 5, 7 (at least 71, 42, 30 hits);
those unit clauses are included in the certificate CNF below.
Solver phase hints (prefer large primes in S) do not affect correctness.

## Verification

- `code/verify.py` (stdlib only): checks the t=212 witness from the
  definition (Hall set + independent maximum bipartite matching = 25 < 26)
  and a negative control (a+1 fails the same Hall check).
- `code/search.py N t [glucose]`: reproduces SAT/UNSAT queries.
  Encoding validated against known values with both CaDiCaL and Glucose 4:
  h(23) = 39 (t=37 SAT, t=38 UNSAT) and consistency with h(59) = 112
  (t=111 UNSAT); see `logs/validation.log`.
- Caveat: the t=213 UNSAT currently rests on CaDiCaL; no DRAT/LRAT
  certificate for it is included yet (the decisive CNF is shipped in
  `proofs/h101_t213.cnf`, regenerable by `code/make_cnf.py`, with a
  DRAT proof for the h(23) validation instance; see FOLLOWUP.md). A Glucose 4 re-run of the decisive instance was
  launched 25 Dec 2026 (`logs/n101_t213_glucose.log`); check that log for
  its outcome before relying on two-solver confirmation.

## Novelty check (25 December 2026)

- erdosproblemaday #860 submission (reviewed 24 Dec 2026, VERIFIED): exact
  h(n) for primes n <= 97 only; h(101) >= 214 was a lower bound, exactness
  open. Search for an exact h(101) claim found only that submission.
- Zenodo/DataCite by problem number and OEIS (A048670/A058989 are Jacobsthal
  functions, not h): no exact h(101) found.
- Asymptotic literature (Chen/Korsky July 2026) does not determine h(101).

## Disclosure

Work produced with AI assistance (Muse (Meta) Spark 1.3) under the direction
of David Balsa, who authorized publication and did not personally check the
mathematics. Not peer reviewed. Partial finite result; not a complete
solution and not a prize claim.
