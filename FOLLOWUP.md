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

DRAT note: code/make_cnf.py (stdlib) regenerates the decisive CNF
proofs/h101_t213.cnf (2779 variables, 57334 clauses) and the
validation instance proofs/h23_t38.cnf, whose binary DRAT proof
proofs/h23_t38.drat is included. A DRAT certificate for the decisive
t=213 instance was not obtained in this follow-up: the original
CaDiCaL solve took 2497.59 s, so re-solving with proof logging was
skipped as heavy. Anyone can produce and check it with
`cadical proofs/h101_t213.cnf proofs/h101_t213.drat` followed by
`drat-trim proofs/h101_t213.cnf proofs/h101_t213.drat`. Until then
the t=213 UNSAT rests on CaDiCaL (see README caveat).

Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
AI disclosure: produced by Muse (Meta), model Muse Spark 1.3; David authorised the work and publication but has not personally checked the mathematics. Not human peer reviewed.
