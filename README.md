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
  Proved by SAT UNSAT with a DRAT certificate (see Verification):
  certificate CNF `proofs/h101_t213.cnf` (2779 variables, 57334 clauses),
  CaDiCaL 3.1.1 UNSAT 25 Dec 2026, drat-trim `s VERIFIED`.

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
- DRAT certificate for the decisive t=213 UNSAT (25 Dec 2026):
  `proofs/h101_t213.cnf` (regenerable by `code/make_cnf.py`, sha256
  b677de69402653013a8bf1690f946195ad6eca76b17f6dbba85ed6cd4e090d9c) and
  `proofs/h101_t213.core.drat.zst` (66,364,405 bytes, sha256
  aad9e2528660669a7289177227cd7a4a155b06a167dfd1d908173c9119ae5e16):
  zstd-compressed trimmed core DRAT proof (306,557,188 bytes decompressed,
  sha256 d4de998e8f1cdc065c7a587a00ae115360e5fd1634af2f0a6d5e6b20ae16915f).
  CaDiCaL 3.1.1 produced the full binary DRAT proof (600,867,399 bytes,
  sha256 6a6a2b141061669fdc3c56a9ab4993bc9083b6530f67a9debf959fa997aaa612,
  not shipped for size); drat-trim verified it (`s VERIFIED`, 824.817 s,
  21,920 of 57,334 clauses in core, 2,384,363 of 4,218,120 lemmas in core,
  0 RAT lemmas; `logs/h101_t213_drat-trim.log`) and emitted the trimmed
  core proof shipped here. The shipped trimmed core proof was itself re-verified by drat-trim
  (`s VERIFIED`, 506.568 s, 0 RAT lemmas;
  `logs/h101_t213_drat-trim-core.log`). Check with:
  `zstd -d proofs/h101_t213.core.drat.zst` then
  `drat-trim proofs/h101_t213.cnf proofs/h101_t213.core.drat`.
  A DRAT proof for the h(23) validation instance is also included.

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
