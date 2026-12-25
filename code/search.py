import sys, time
from pysat.solvers import Cadical195, Glucose4
from pysat.card import CardEnc, EncType
N=int(sys.argv[1]); t=int(sys.argv[2])
primes=[p for p in range(2,N+1) if all(p%d for d in range(2,int(p**.5)+1))]
P=len(primes)
# var ids: s:1..P ; h:P+1..P+t ; r after
sid={p:i+1 for i,p in enumerate(primes)}
hid={j:P+1+j for j in range(t)}
nxt=P+t+1; rid={}
for p in primes:
    for c in range(p): rid[p,c]=nxt; nxt+=1
clauses=[]
# symmetry: shift window so r_2=0 (added after rid built below)
clauses.append([rid[2,0]])  # shift symmetry
for p in primes:
    rs=[rid[p,c] for c in range(p)]
    clauses.append(rs)
    for i in range(p):
        for k in range(i+1,p): clauses.append([-rs[i],-rs[k]])
    for c in range(p):
        for j in range(c,t,p):
            clauses.append([-sid[p],-rid[p,c],hid[j]])
# sum h + sum not s <= P-1
lits=[hid[j] for j in range(t)]+[-sid[p] for p in primes]
enc=CardEnc.atmost(lits=lits,bound=P-1,top_id=nxt-1,encoding=EncType.totalizer)
clauses+=enc.clauses; nxt=enc.nv+1
enc2=CardEnc.atleast(lits=[sid[p] for p in primes],bound=2,top_id=nxt-1,encoding=EncType.totalizer)
clauses+=enc2.clauses
print('primes',P,'t',t,'vars',enc2.nv,'clauses',len(clauses),flush=True)
t0=time.time()
Solver = Glucose4 if len(sys.argv)>3 and sys.argv[3]=="glucose" else Cadical195
with Solver(bootstrap_with=clauses) as solver:
    phases=[]
    for p in primes: phases.append(sid[p] if p>=53 else -sid[p])
    for j in range(t): phases.append(-hid[j])
    solver.set_phases(phases) if hasattr(solver,"set_phases") else None
    sat=solver.solve()
    print('SAT' if sat else 'UNSAT','time',round(time.time()-t0,2),flush=True)
    if sat:
        model=set(solver.get_model())
        print('S',[p for p in primes if sid[p] in model])
        print('H',[j for j in range(t) if hid[j] in model])
        print('residues',{p:[c for c in range(p) if rid[p,c] in model] for p in primes if sid[p] in model})
