(* k928b: Wolfram-Gegenprobe zu H653. Gelaufen über den zustandslosen Wolfram-Evaluator: Block 1a, 1b je ein Aufruf,
   Block 2 in Stücken (Definitionen + ein oder zwei Aufrufe von go). Die Sammelschleife am Ende wurde so nicht am Stück ausgeführt. *)
(* ===== Block 1a: Teil a-i symbolisch ===== *)
gm=DiagonalMatrix[{-nn^2,a1^2,a2^2,a3^2}]; gi=Inverse[gm]; dh={hd,0,0,0};
fall[nu_,nd_]:=Module[{X,XX,L,rho,p,n2,w},X=Table[nd[[v]] dh[[m]]-nd[[m]] dh[[v]],{m,4},{v,4}];
 XX=Total[(gi.X.gi) X,2]; L=Factor[-kc^2/4 nn a1 a2 a3 XX];
 rho=Simplify[-D[L,nn]/(a1 a2 a3)]; p=Simplify[{a1 D[L,a1],a2 D[L,a2],a3 D[L,a3]}/(nn a1 a2 a3)]; n2=Simplify[nd.nu];
 w=Simplify[aa D[Log[L/.{a1->aa,a2->aa,a3->aa}],aa]];
 {L,rho,p,n2,w,Simplify[(Total[p]/(3 rho))]}];
r1=fall[gi.{-1,1,0,0},{-1,1,0,0}]; r2=fall[{1,1,0,0},gm.{1,1,0,0}]; r3=fall[{1/nn,1/a1,0,0},gm.{1/nn,1/a1,0,0}];
Print["{L, rho, p, n^2, a-Exponent, p_mittel/rho}"];
Print["n_mu fest: ",InputForm[r1]]; Print["n^mu fest: ",InputForm[r2]]; Print["Rahmen fest: ",InputForm[r3]];
hand={{kc^2 a2 a3 hd^2/(2 nn a1),kc^2 hd^2/(2 nn^2 a1^2),{-1,1,1},-1},{kc^2 a1^3 a2 a3 hd^2/(2 nn),kc^2 a1^2 hd^2/(2 nn^2),{3,1,1},1},{kc^2 a1 a2 a3 hd^2/(2 nn),kc^2 hd^2/(2 nn^2),{1,1,1},0}};
Print["Reste (L, rho, p, Exponent-(3+2s), Mittel-(1+2s/3)): ",InputForm[Table[With[{r={r1,r2,r3}[[k]],h=hand[[k]]},Simplify[{r[[1]]-h[[1]],r[[2]]-h[[2]],r[[3]]-h[[3]] h[[2]],r[[5]]-(3+2 h[[4]]),r[[6]]-(1+2 h[[4]]/3)}]],{k,3}]]];

(* ===== Block 1b: Teil a-ii, a-iii symbolisch, s symbolisch (n = 2 Moden, u 2x1, H 2x2 hermitesch; N = nf, X0 frei) ===== *)
hh={h1[t],h2[t],x[t],y[t]};
H={{h1[t],x[t]+I y[t]},{x[t]-I y[t],h2[t]}};
La={{l1,lx+I ly},{lx-I ly,l2}}; M={{m1,mx+I my},{mx-I my,m2}}; Cm=DiagonalMatrix[{c1,c2}];
P={p1[t],p2[t]}; Pc={q1[t],q2[t]}; U={u1[t],u2[t]}; Uc={v1[t],v2[t]};
X0=Pc.Cm.P;
lag=-3/kap (a[t]^2 b0'[t]+nf[t] a[t] b0[t]^2)-nf[t] a[t]^3 rv+a[t]^3 (I/2 (Pc.D[P,t]-D[Pc,t].P)-nf[t] Pc.(M+gam H).P)+nf[t] a[t]^3 (mu a[t]^(2 s) Tr[D[H,t].D[H,t]]/(2 nf[t]^2)-lam Tr[(H-La).(H-La)])+qq[t] (nf[t]-D[X0,t])+3 rr[t] (a[t]-b0[t] X0);
EL[f_]:=D[lag,f]-D[D[lag,D[f,t]],t];
sub={p1->(a[#]^(-3/2) u1[#]&),p2->(a[#]^(-3/2) u2[#]&),q1->(a[#]^(-3/2) v1[#]&),q2->(a[#]^(-3/2) v2[#]&)};
el=EL[#]&/@hh/.sub;
E1={{el[[1]],(el[[3]]+I el[[4]])/2},{(el[[3]]-I el[[4]])/2,el[[2]]}};
rho=Outer[Times,U,Uc];
Pm=mu a[t]^(3+2 s) D[H,t]/nf[t];
Print["H-Gl Rest = ",Flatten[Simplify[E1-(-D[Pm,t]-nf[t] (2 lam a[t]^3 (H-La)+gam rho))]]];
ps=(EL/@Pc)/.sub;
Print["Sonde Rest = ",Simplify[PowerExpand[ps-a[t]^(3/2) (I D[U,t]-nf[t] (M+gam H).U+(qq'[t]-3 rr[t] b0[t])/a[t]^3 Cm.U)]]];
udot[fv_]:=Module[{K=nf[t] (M+gam H)-fv Cm,du,dv},du=-I K.U;dv=I Uc.K;{u1'[t]->du[[1]],u2'[t]->du[[2]],v1'[t]->dv[[1]],v2'[t]->dv[[2]]}];
pH=(1+2 s/3) mu a[t]^(2 s) Tr[D[H,t].D[H,t]]/(2 nf[t]^2)-lam Tr[(H-La).(H-La)];
ea=EL[a[t]]/.sub;
ea=ea/.rr[t]->2 a[t] (a'[t]-nf[t] b0[t])/(kap zz[t]);
ea=ea/.{b0'[t]->D[a[t]/zz[t],t],b0[t]->a[t]/zz[t]}; ea=ea/.zz'[t]->nf[t];
ea=Expand[ea/.udot[ff]];
f0=ff/.First[Solve[ea==0,ff]];
JU=Uc.Cm.U;
gs=rv/zz[t]+1/(kap zz[t]^3)-pH/zz[t];
zwang=v1[t]->(a[t]^3 zz[t]-c2 v2[t] u2[t])/(c1 u1[t]);
Print["a-Gl Rest g (auf J = a^3 X0) = ",Simplify[Together[(-f0/nf[t]-gs)/.zwang]]];
qN=qq[t]/.First[Solve[(EL[nf[t]]/.sub)==0,qq[t]]];
Print["N-Gl Rest = ",Simplify[qN-(3 a[t] b0[t]^2/kap+a[t]^3 rv+Uc.(M+gam H).U+a[t]^3 (mu a[t]^(2 s) Tr[D[H,t].D[H,t]]/(2 nf[t]^2)+lam Tr[(H-La).(H-La)]))]];
g1=1/(kap t^3)-(pH/.nf[t]->1)/t;
ud1=udot[-g1 nf[t]]/.nf[t]->1;
mtot=Uc.(M+gam H).U; EH=a[t]^3 (mu a[t]^(2 s) Tr[D[H,t].D[H,t]]/2+lam Tr[(H-La).(H-La)]);
heq=Flatten[-D[mu a[t]^(3+2 s) D[H,t],t]-(2 lam a[t]^3 (H-La)+gam rho)];
hsol=First[Solve[Thread[{heq[[1]],heq[[4]],(heq[[2]]+heq[[3]])/2,(heq[[2]]-heq[[3]])/(2 I)}==0],{h1''[t],h2''[t],x''[t],y''[t]}]];
Jd=(D[JU,t])/.ud1;
pH1=pH/.nf[t]->1;
bil=D[mtot+EH,t]+Jd/(kap t^3)-pH1 JU/t^2;
bil=bil/.hsol/.ud1/.a'[t]->(Jd/t-JU/t^2)/(3 a[t]^2);
bil=bil/.v1[t]->(a[t]^3 t-c2 v2[t] u2[t])/(c1 u1[t]);
Print["Bilanz Rest (auf J = a^3 t) = ",Simplify[Together[bil]]];
Print["g(s=-1, N=1) = ",InputForm[Simplify[(1/(kap t^3)-(pH/.{nf[t]->1,s->-1})/t)]]];

(* ===== Block 2: Wertepaare J(t), s = -1, NDSolve aus den vollen Gleichungen (u, H, P; keine Elimination, keine Näherung),
   im selbst konstruierten, unter M0 und C invarianten Unterraum (d = 12; exakt, da H(t0) ~ u u^+ und P(t0) = 0).
   Startdaten u0 aus Python exportiert (k925/k927-Starts 37, 123, 74: die drei mit größtem J0). ===== *)
S={{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}};
cd={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1}/4.;
starts={{{4,1,1.0,0.0},{9,2,-0.2198736752063926,-0.07584930644504748},{13,2,0.9725751640171771,0.0}},
 {{9,2,-0.211577054503187,-0.08972859642905902},{10,1,1.0,0.0},{11,2,0.9732337483824872,0.0}},
 {{6,1,1.0,0.0},{9,2,-0.2100742624864171,-0.08701161812721757},{12,2,0.9738058238435788,0.0}}};
M16=N[I S/Sqrt[15]];C16=N[DiagonalMatrix[cd]];
add[B_,v_]:=Module[{w=v},Do[w=w-(Conjugate[b].w) b,{k,2},{b,B}];If[Norm[w]>10^-9,Append[B,w/Norm[w]],B]];
rhs=Compile[{{t,_Real},{y,_Complex,1},{Mm,_Complex,2},{cc,_Complex,2},{lam,_Real},{mu,_Real},{d,_Integer}},Module[{u,H,P,J,a,g,trH2,trP2},
 u=Partition[Take[y,2 d],2];H=Partition[Take[y,{2 d+1,2 d+d d}],d];P=Partition[Take[y,-d d],d];
 J=Re[Total[Flatten[Conjugate[u] (cc.u)]]];a=(J/t)^(1/3);
 trH2=Total[Re[Flatten[H]]^2+Im[Flatten[H]]^2];trP2=Total[Re[Flatten[P]]^2+Im[Flatten[P]]^2];
 g=1/t^3-((1/3) trP2/(2 mu a^4)-lam trH2)/t;
 Join[Flatten[-I (Mm.u+H.u+g (cc.u))],Flatten[P]/(mu a),Flatten[-2 lam (J/t) H-u.Conjugate[Transpose[u]]]]],CompilationTarget->"WVM",RuntimeOptions->"Speed"];
go[k_,lam_,name_,pg_]:=Module[{u16,B,i,Q,d,Mr,Cr,ur,J0,f,jf,y,sol,t0},
 u16=ConstantArray[0.+0. I,{16,2}];Do[u16[[e[[1]],e[[2]]]]=e[[3]]+I e[[4]],{e,starts[[k]]}];
 B={};Do[B=add[B,u16[[All,j]]],{j,2}];i=1;While[i<=Length[B],B=add[B,M16.B[[i]]];B=add[B,C16.B[[i]]];i++];Q=Transpose[B];d=Length[B];
 Mr=Developer`ToPackedArray[ConjugateTranspose[Q].M16.Q+0. I];Cr=Developer`ToPackedArray[ConjugateTranspose[Q].C16.Q+0. I];
 ur=ConjugateTranspose[Q].u16;J0=Re[Total[Conjugate[u16] (C16.u16),2]];
 f[t_?NumericQ,z_?VectorQ]:=rhs[t,z,Mr,Cr,lam,1.,d];
 jf[z_]:=With[{u=Partition[Take[z,2 d],2]},Re[Total[Conjugate[u] (Cr.u),2]]];
 y=Join[Flatten[ur],Flatten[-ur.ConjugateTranspose[ur]/(2 lam J0/0.5)],ConstantArray[0.+0. I,d d]];t0=0.5;
 Do[sol=NDSolveValue[{z'[t]==f[t,z[t]],z[t0]==y},z,{t,p[[1]],p[[1]]},Method->{"ExplicitRungeKutta","DifferenceOrder"->8,"StiffnessTest"->False},PrecisionGoal->pg,AccuracyGoal->pg+2,MaxSteps->Infinity];
  y=sol[p[[1]]];t0=p[[1]];Print[name,p[[2]]," = ",InputForm[jf[y]],"   (d = ",d,", PrecisionGoal ",pg,")"],{p,{{0.6,"06"},{1.,"1"},{2.,"2"}}}]];

(* Aufrufe (im zustandslosen Evaluator einzeln ausgeführt, jeweils mit den Definitionen aus Block 2) *)
Do[go@@c,{c,{{1,0.5,"P0_A_J",11},{1,5.,"P0_B_J",11},{2,0.5,"P1_A_J",11},{2,5.,"P1_B_J",11},{3,0.5,"P2_A_J",11},{3,5.,"P2_B_J",11}}}]
go[1,0.5,"KONV_P0_A_J",12]; (* Toleranzkontrolle *)
