(* k830b (Kurzfassung, so im Wolfram-Evaluator ausgefuehrt am 11.12.2026): 2x2-Bild von H561, P1 und P2 exakt bzw. mit 30 Stellen.
   Die lange Datei k830b_gegenprobe.wl (mit Sedenionen-Teil I) wurde NICHT ausgefuehrt. *)
sz={{1,0},{0,-1}}; iw={{0,1},{-1,0}};
M[w_,k_,tp_]:=(w+I tp/2) sz+(k/2) iw;
out={};
Do[Module[{w=1,mu,va,vb,V,P1,Tr,sol,sol2,c1},
 mu=Sqrt[k2/4-w^2];
 va=First@NullSpace[M[w,Sqrt[k2],0]-I mu IdentityMatrix[2]];
 vb=First@NullSpace[M[w,Sqrt[k2],0]+I mu IdentityMatrix[2]];
 V=Transpose[{va,vb}];
 P1[dl_]:=Inverse[V].DiagonalMatrix[{Exp[I dl/2],Exp[-I dl/2]}].V;
 AppendTo[out,{"P1 k2",k2,"Tbb=0?",FullSimplify[P1[2 ArcTan[mu/w]][[2,2]]],"Taa=0?",FullSimplify[P1[2 ArcTan[mu/w]][[1,1]]],"Tba ~",FullSimplify[P1[dl][[2,1]]]}];
 Tr[d_,K_]:=Inverse[V].MatrixExp[M[w,Sqrt[k2],K] d].V;
 sol=FindRoot[{Re[Tr[d,K][[2,2]]],Im[Tr[d,K][[2,2]]]},{{d,If[k2==5,7.93,3.84]},{K,If[k2==5,0.21,0.81]}},WorkingPrecision->30];
 sol2=FindRoot[{Re[Tr[d,K][[1,1]]],Im[Tr[d,K][[1,1]]]},{{d,If[k2==5,7.93,3.84]},{K,If[k2==5,0.21,0.81]}},WorkingPrecision->30];
 c1=N[Tr[Log[3]/2,2],12];
 AppendTo[out,{"P2 k2",k2,"Tbb-Wurzel",N[{d,K}/.sol,8],"Taa-Wurzel",N[{d,K}/.sol2,8],"c1 |Tba/Tbb|",Abs[c1[[2,1]]/c1[[2,2]]],"|Tab/Taa|",Abs[c1[[1,2]]/c1[[1,1]]],
  "min|Tbb| d in (0,4Pi], K=2",NMinimize[{Abs[Tr[d,2][[2,2]]],0.05<=d<=4Pi},d,Method->"DifferentialEvolution"][[1]],
  "min|Taa|",NMinimize[{Abs[Tr[d,2][[1,1]]],0.05<=d<=4Pi},d,Method->"DifferentialEvolution"][[1]],
  "min|Tba|",NMinimize[{Abs[Tr[d,2][[2,1]]],0.05<=d<=4Pi},d,Method->"DifferentialEvolution"][[1]]}];
 ],{k2,{5,8}}];
{out, "M^2", FullSimplify[M[w,k,tp].M[w,k,tp]], "Det", Factor[Det[M[w,k,tp]]]}
