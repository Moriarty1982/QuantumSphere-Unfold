from check import phase, wordlist
witness = {}
def show(t,it):
    if t=="x": return str(next(it))
    return "("+show(t[0],it)+show(t[1],it)+")"
for idx,_,t in wordlist((6,),alltrees=True):
    k,n=phase(idx,t)
    if k: continue
    q=tuple(x//2 for x in n)
    witness[q]=show(t,iter(idx))
for q,w in sorted(witness.items()): print(q,w)
for q in [(1,1,1),(1,-1,0),(0,1,-1)]:
    assert q in witness and tuple(-x for x in q) in witness
