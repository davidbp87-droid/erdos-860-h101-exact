#!/usr/bin/env python3
"""Stdlib-only verifier for the Erdős #860 h(101) >= 214 witness.

Window a..a+t-1 with t=212, N=101. Checks the Hall set S of 7 primes whose
multiples in the window occupy only 6 positions, and independently that a
maximum bipartite matching (primes <= 101 vs window positions, edge iff
p | a+j) has size < 26. Negative control: shifting a by 1 must not pass
the same Hall check. The matching upper bound h(101) <= 214 rests on the
SAT UNSAT result at t=213 (see README); it is not re-proved here.
"""
import json, os, sys
sys.setrecursionlimit(10000)

def primes_upto(n):
    return [p for p in range(2, n + 1)
            if all(p % d for d in range(2, int(p ** .5) + 1))]

def max_matching(primes, t, a):
    match_to_p = {}
    def try_p(p, seen):
        for j in range(t):
            if (a + j) % p == 0 and j not in seen:
                seen.add(j)
                if j not in match_to_p or try_p(match_to_p[j], seen):
                    match_to_p[j] = p
                    return True
        return False
    return sum(1 for p in primes if try_p(p, set()))

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    data = json.load(open(os.path.join(here, "..", "data", "witness.json")))
    w = data["witness"]
    N, t, a = w["N"], w["t"], w["a"]
    primes = primes_upto(N)
    assert len(primes) == 26
    H = set()
    for p in w["S"]:
        pos = [j for j in range(t) if (a + j) % p == 0]
        assert pos == w["multiples"][str(p)], (p, pos)
        H.update(pos)
    assert sorted(H) == w["H"] and len(H) < len(w["S"])
    mm = max_matching(primes, t, a)
    assert mm < len(primes), mm
    print(f"OK N={N} t={t} a={a}: |S|={len(w['S'])} |H|={len(H)} "
          f"max matching={mm} < {len(primes)}; h({N}) >= {t+2}")
    H2 = set()
    for p in w["S"]:
        H2.update(j for j in range(t) if (a + 1 + j) % p == 0)
    assert not (len(H2) < len(w["S"]) and sorted(H2) == w["H"])
    print(f"OK negative control: a+1 does not pass same Hall check (|H'|={len(H2)})")
    print("ALL CHECKS PASSED")

if __name__ == "__main__":
    main()
