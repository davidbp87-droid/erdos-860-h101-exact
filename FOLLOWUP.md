# Follow-up Erdős #860

Correction / follow-up (2026-12-25, review): the justification for the
unit clause r_{2,0} in the README was wrong as originally stated
(translation of the window does not preserve the hit set at the
boundary). The clause is nevertheless harmless, for a different
reason: in a deficient 213-window, 2 cannot lie in the Hall set S
(multiples of 2 occupy at least 106 of the 213 positions, while
|S| - 1 <= 25), and with s_2 false every clause mentioning r_{2,c} is
vacuous, so fixing r_{2,0} excludes no deficient window. The same
hit-count argument gives s_p false for p = 3, 5, 7 (at least 71, 42,
30 hits); those unit clauses are included in the certificate CNF.
The README encoding section has been corrected accordingly; the
result h(101) = 214 is unchanged.

DRAT update (2026-12-25 evening): the decisive t=213 DRAT certificate
has now been obtained and verified. CaDiCaL 3.1.1 on
proofs/h101_t213.cnf (2779 variables, 57334 clauses, regenerable by
code/make_cnf.py) returned UNSATISFIABLE with a 600,867,399-byte binary
DRAT proof (sha256
6a6a2b141061669fdc3c56a9ab4993bc9083b6530f67a9debf959fa997aaa612, not
shipped for size). drat-trim verified it: s VERIFIED in 824.817 s,
21,920/57,334 clauses in core, 2,384,363/4,218,120 lemmas in core,
0 RAT lemmas (logs/h101_t213_drat-trim.log). The trimmed core proof
(306,557,188 bytes, sha256
d4de998e8f1cdc065c7a587a00ae115360e5fd1634af2f0a6d5e6b20ae16915f) is
shipped zstd-compressed as proofs/h101_t213.core.drat.zst
(66,364,405 bytes, sha256
aad9e2528660669a7289177227cd7a4a155b06a167dfd1d908173c9119ae5e16).
The shipped trimmed core proof was itself re-verified by drat-trim
(s VERIFIED, 506.568 s, 0 RAT lemmas;
logs/h101_t213_drat-trim-core.log). Check:
`zstd -d proofs/h101_t213.core.drat.zst` then
`drat-trim proofs/h101_t213.cnf proofs/h101_t213.core.drat`.
The t=213 UNSAT no longer rests on solver trust.

Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
AI disclosure: produced by Muse (Meta), model Muse Spark 1.3; David authorised the work and publication but has not personally checked the mathematics. Not human peer reviewed.
