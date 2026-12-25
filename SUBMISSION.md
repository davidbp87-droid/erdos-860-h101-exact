# Submission — Erdős Problem #860 (finite partial result, DRAT-certified)

Repository: https://github.com/davidbp87-droid/erdos-860-h101-exact

- Author: David Balsa <davidbp87@gmail.com>
- Publish consent: **yes**
- AI disclosure: produced with Muse (Meta) Spark 1.3. David Balsa authorized
  this work and its publication and did not personally check the mathematics.
- Not peer reviewed.
- Claim: h(101) = 214 exactly, where h(n) is the least L such that every open
  interval (m, m+L) contains distinct multiples of all primes <= n.
  Lower bound by explicit deficient 212-integer window (Hall set
  {71,73,79,83,89,97,101}, 6 hit positions). Upper bound by SAT UNSAT at
  window size 213, now DRAT-certified: CaDiCaL 3.1.1 on
  proofs/h101_t213.cnf (2779 vars, 57334 clauses), drat-trim s VERIFIED
  (824.817 s, 0 RAT lemmas); trimmed core proof shipped compressed as
  proofs/h101_t213.core.drat.zst (sha256
  aad9e2528660669a7289177227cd7a4a155b06a167dfd1d908173c9119ae5e16).
  This supersedes the earlier solver-trusted version. Partial finite
  result only; the asymptotic problem remains open and no prize is claimed.
