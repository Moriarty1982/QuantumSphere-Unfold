# Nachtrag zu H517 (nach der Rechnung): Vorzeichenmuster von H auf den vier Sonden der Assessor-Vierer-Kreise; Dreiecke im Assessor-Graph
import os, collections
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'k748_nullteiler_drehung_h517.py')).read().split('res={}')[0]
exec(src); lines.clear(); OUT=os.path.dirname(os.path.abspath(__file__)) if '__file__' in dir() else '.'
deg=collections.Counter(u for a in ass for u in a)
p("Grad je Einheit im Assessor-Graph:",dict(sorted(deg.items())))
p("Dreiecke im Assessor-Graph:",len(cycles(units,3,lambda a,b:(a,b) in A)))
ca=cycles(units,4,lambda a,b:(a,b) in A)
pat=collections.Counter(); sumk=collections.Counter(); whole=collections.Counter()
for c in ca:
    d=np.diag(holo(c,["L"]*4)); pat[tuple(int(d[v]) for v in c)]+=1
    pat_all=int(np.sum(d>0)); whole[pat_all]+=1
    ks=[c[i]^c[(i+1)%4] for i in range(4)]; sumk[len(set(ks))]+=1
p("Muster (H auf p1..p4) über 210 Vierer-Kreise, Kanten links:",dict(pat))
p("Anzahl +1 von H auf allen 16 Richtungen je Kreis:",dict(whole))
p("Verschiedene Kanten-Indizes k = p⊕q je Kreis:",dict(sumk))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'k748c_out.txt'),'w').write("\n".join(lines)+"\n")
