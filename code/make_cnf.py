#!/usr/bin/env python3
"""Generate DIMACS CNF for the h(101)<=214 UNSAT side (no deficient
213-window), plus the h(23) validation instance t=38.  Stdlib only.
Encoding as in code/search.py: s_p (prime in Hall set S), r_{p,c}
(multiples of p at positions j=c mod p, exactly one c), h_j (position
hit); clauses s_p & r_{p,c} -> h_j for j=c (mod p); totalizer
cardinality sum h + sum (not s) <= P-1 and sum s >= 2.  Unit clauses:
r_{2,0} (harmless: 2 cannot be in a deficient S, see README) and
not s_p for p=3,5,7 (same hit-count argument).  Added 2026-12-25 for
a DRAT certificate.  Check:
  python3 code/make_cnf.py
  cadical proofs/h101_t213.cnf proofs/h101_t213.drat
  drat-trim proofs/h101_t213.cnf proofs/h101_t213.drat"""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
class Enc:
    def __init__(self,top): self.top=top; self.clauses=[]
    def new(self): self.top+=1; return self.top
    def _merge(self,A,B,cap):
        la,lb=len(A),len(B); m=min(cap,la+lb)
        O=[self.new() for _ in range(m)]
        for i in range(la+1):
            for j in range(lb+1):
                if i+j>m: continue
                if i+j>=1:
                    c=[]
                    if i>=1: c.append(-A[i-1])
                    if j>=1: c.append(-B[j-1])
                    c.append(O[i+j-1]); self.clauses.append(c)
                if i+j+1<=m:
                    c=[-O[i+j]]
                    if i<la: c.append(A[i])
                    if j<lb: c.append(B[j])
                    self.clauses.append(c)
        return O
    def _build(self,lits,cap):
        if len(lits)==1: return [lits[0]]
        h=len(lits)//2
        return self._merge(self._build(lits[:h],cap),self._build(lits[h:],cap),cap)
    def atleast(self,lits,k):
        O=self._build(lits,k); self.clauses.append([O[k-1]])
    def atmost(self,lits,k):
        O=self._build(lits,k+1); self.clauses.append([-O[k]])
def gen(N,t,path):
    primes=[p for p in range(2,N+1) if all(p%d for d in range(2,int(p**.5)+1))]
    P=len(primes); sid={p:i+1 for i,p in enumerate(primes)}
    hid={j:P+1+j for j in range(t)}; nxt=P+t+1; rid={}
    for p in primes:
        for c in range(p): rid[p,c]=nxt; nxt+=1
    clauses=[[rid[2,0]]]
    for p in primes:
        rs=[rid[p,c] for c in range(p)]; clauses.append(rs)
        for i in range(p):
            for k in range(i+1,p): clauses.append([-rs[i],-rs[k]])
        for c in range(p):
            for j in range(c,t,p): clauses.append([-sid[p],-rid[p,c],hid[j]])
    for p in primes:
        if t//p>=P: clauses.append([-sid[p]])
    e=Enc(nxt-1); e.clauses=clauses
    e.atmost([hid[j] for j in range(t)]+[-sid[p] for p in primes],P-1)
    e.atleast([sid[p] for p in primes],2)
    with open(path,"w") as f:
        f.write(f"p cnf {e.top} {len(e.clauses)}\n")
        for c in e.clauses: f.write(" ".join(map(str,c))+" 0\n")
    print(path,"vars",e.top,"clauses",len(e.clauses))
def main():
    out=os.path.join(HERE,"..","proofs"); os.makedirs(out,exist_ok=True)
    gen(101,213,os.path.join(out,"h101_t213.cnf"))
    gen(23,38,os.path.join(out,"h23_t38.cnf"))
if __name__=="__main__": main()
