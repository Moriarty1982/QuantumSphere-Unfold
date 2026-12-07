# H530 Nachtrag d: Nebenregel "größtes Minimum von J im Intervall" (im Hauptskript k762 wurde regel nicht übergeben; die Zeile "M, Regel min" dort ist die Hauptregel).
import os, numpy as np
_me=os.path.abspath(__file__)
src=open(os.path.join(os.path.dirname(_me),'k762_tunnel_e8_h530.py')).read().split('p("")\np("=== Teil A')[0]
__file__=os.path.join(os.path.dirname(_me),'k762_tunnel_e8_h530.py'); exec(src); __file__=_me
lines.clear()
res,_,_=teilA(Cp,plus,minus,"M, Regel min (richtig übergeben)",regel="min")
K1=res[14]['h8']>=0.25 and res[14]['g_med_W8']>=0.5; K2=res[0]['h8']<=0.05
hs=[res[n]['h8'] for n in (0,7,11,13,14)]; K3=all(hs[i+1]>=hs[i]-0.02 for i in range(4)) and hs[-1]>=hs[0]+0.20
p(f"Urteil-Form Regel min: K1 {K1}, K2 {K2}, K3 {K3} ⇒ {'trägt' if K1 and K2 else ('trägt teilweise' if K1 and K3 else 'widerlegt')}")
open(os.path.join(os.path.dirname(_me),'k762d_out.txt'),'w').write("\n".join(lines)+"\n")
