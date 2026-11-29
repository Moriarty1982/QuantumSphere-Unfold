(* H283 (k500b): Wolfram-Gegenprobe, unabhaengig von k500_test_h283.py.
   Teil A: Invarianz unter Umskalierung symbolisch, Grenzfall K = 2m, Matrix-Exponential.
   Teil B: Kandidaten und Abstaende neu; K, das 49 R auf ln(Lambda l_P^2) braechte (nachtraeglich). *)
q[m_,K_]:=Sqrt[m^2-K^2/4]; ratio[m_,K_,s_]:=m Tanh[q[m,K] s]/q[m,K];
Print["A Verhaeltnis-Rest: ", FullSimplify[ratio[m/lam,K/lam,lam s]-ratio[m,K,s], {m>0,K>0,lam>0,s>0,K<2m}]];
Print["A Grenzfall K->2m: ", Limit[ratio[m,K,s],K->2m], " ; bei s=Log[3]/(2m): ", Limit[ratio[m,K,s],K->2m]/.s->Log[3]/(2m)];
P=MatrixExp[s (m {{1,0},{0,-1}} + m {{0,-1},{1,0}})];
Print["A Matrix K=2m: j-Teil/1-Teil = ", Simplify[(Tr[{{1,0},{0,-1}}.P]/2)/(Tr[P]/2)]];
Print["A Ganghoehe in Wandtiefen: ", (2Pi/(2m))/(Log[3]/(2m)), " = ", N[2Pi/Log[3],12]];
R=2Pi/Log[3];
me=0.51099895000`30; mmu=105.6583755`30; mtau=1776.93`30;
tg={mmu/me, mtau/mmu, mtau/me};
Print["Ziele Massen: ", N[tg,10]];
cand=Join[Table[R^n,{n,1,4}],Table[E^(n R),{n,1,3}],Table[E^(n Pi),{n,1,3}]];
Print["Kandidaten: ", N[cand,10]];
Print["min rel. Abw. je Kandidat: ", N[Table[Min[Abs[c/tg-1]],{c,cand}],5]];
lg={Log[1.220890`30*10^19/246.21965`30], Log[2.435323`30*10^18/246.21965`30], Log[1.1056`30*10^-52*(1.616255`30*10^-35)^2]};
Print["Log-Ziele: ", N[lg,10]];
Do[Print["Ziel ",N[t,8]," b=",b,": n=",Round[t/N[b,20]]," Rest=",N[t-Round[t/N[b,20]] b,6]],{t,lg},{b,{Pi,R}}];
Kreq=K/.FindRoot[-49*4Pi/(K Log[3])==lg[[3]],{K,2}, WorkingPrecision->25];
Print["K fuer 49 R = |ln(Lambda lP^2)|: ", N[Kreq,8], " ; Zaehlpostulat-K 2.00179969 ; dK fuer 3% Lambda: ", N[Kreq*Log[1.03]/Abs[lg[[3]]],4]];
