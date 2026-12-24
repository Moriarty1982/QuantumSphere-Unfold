(* k927b: unabhängige Wolfram-Gegenprobe zu H652 (eigene Umsetzung).
   Gelaufen über den zustandslosen Wolfram-Evaluator: Block 1 (symbolisch) in einem Aufruf (die Grenzfall-Zeile für g danach
   in einem zweiten Aufruf, weil das Symbol X schon als Matrix belegt war), Block 2 (numerisch) in Stücken (60-s-Grenze je
   Aufruf) mit demselben Code, nur Start, lambda und Schrittweite verschieden. Die Funktion go und die Aufrufliste am Ende
   fassen diese Stücke zusammen und wurden so nicht am Stück ausgeführt. *)

(* ===== Block 1: Teil a symbolisch (Tensorrechnung; n = 2 Moden, u 2x1, H 2x2 hermitesch; N, X0 frei) ===== *)
gm=DiagonalMatrix[{-nn^2,a^2,a^2,a^2}]; gi=Inverse[gm]; nu={n0,n1,n2,n3}; nd=gm.nu; dh={hd,0,0,0};
X=Table[nd[[v]] dh[[m]]-nd[[m]] dh[[v]],{m,4},{v,4}];
XX=Simplify[Total[(gi.X.gi) X,2]];
nul={n0->1/nn,n1->Sin[th] Cos[ph]/a,n2->Sin[th] Sin[ph]/a,n3->Cos[th]/a};
Print["T1 XX = ",XX,";  Rest gegen -2a^2|n|^2 hd^2/nn^2 = ",Simplify[XX+2 a^2 (n1^2+n2^2+n3^2) hd^2/nn^2]];
Print["T2 zeitartig = ",Simplify[XX/.{n1->0,n2->0,n3->0}]];
Print["T3 n^2 (null) = ",Simplify[(nd.nu)/.nul],";  -(kc^2/4)XX = ",Simplify[(-kc^2/4 XX)/.nul]];
G=Table[G0[Min[i,j],Max[i,j]],{i,4},{j,4}]; nl={p0,p1,p2,p3};
XL=Table[nl[[v]] dh[[m]]-nl[[m]] dh[[v]],{m,4},{v,4}];
Lm=-kc^2/4 Total[(G.XL.G) XL,2]; mink=Flatten[Table[G0[i,j]->If[i!=j,0,If[i==1,-1,1]],{i,4},{j,i,4}]]; eta=DiagonalMatrix[{-1,1,1,1}];
Tmn=Table[Simplify[(-2 D[Lm,G0[Min[m,v],Max[m,v]]]/If[m==v,1,2]+eta[[m,v]] Lm)/.mink/.{p0->-1,p1->1,p2->0,p3->0}],{m,4},{v,4}];
Print["T4 T_mu nu = ",Tmn];
hh={h1[t],h2[t],x[t],y[t]};
H={{h1[t],x[t]+I y[t]},{x[t]-I y[t],h2[t]}};
La={{l1,lx+I ly},{lx-I ly,l2}}; M={{m1,mx+I my},{mx-I my,m2}}; Cm=DiagonalMatrix[{c1,c2}];
P={p1[t],p2[t]}; Pc={q1[t],q2[t]}; U={u1[t],u2[t]}; Uc={v1[t],v2[t]};
X0=Pc.Cm.P;
lag=-3/kap (a[t]^2 b0'[t]+nf[t] a[t] b0[t]^2)-nf[t] a[t]^3 rv+a[t]^3 (I/2 (Pc.D[P,t]-D[Pc,t].P)-nf[t] Pc.(M+gam H).P)+nf[t] a[t]^3 (mu Tr[D[H,t].D[H,t]]/(2 nf[t]^2)-lam Tr[(H-La).(H-La)])+qq[t] (nf[t]-D[X0,t])+3 rr[t] (a[t]-b0[t] X0);
EL[f_]:=D[lag,f]-D[D[lag,D[f,t]],t];
sub={p1->(a[#]^(-3/2) u1[#]&),p2->(a[#]^(-3/2) u2[#]&),q1->(a[#]^(-3/2) v1[#]&),q2->(a[#]^(-3/2) v2[#]&)};
el=EL[#]&/@hh/.sub;
E1={{el[[1]],(el[[3]]+I el[[4]])/2},{(el[[3]]-I el[[4]])/2,el[[2]]}};
rho=Outer[Times,U,Uc];
Pm=mu a[t]^3 D[H,t]/nf[t];
Print["H-Gl Rest = ",Flatten[Simplify[E1-(-D[Pm,t]-nf[t] (2 lam a[t]^3 (H-La)+gam rho))]]];
ps=(EL/@Pc)/.sub;
Print["Sonde Rest = ",Simplify[PowerExpand[ps-a[t]^(3/2) (I D[U,t]-nf[t] (M+gam H).U+(qq'[t]-3 rr[t] b0[t])/a[t]^3 Cm.U)]]];
udot[fv_]:=Module[{K=nf[t] (M+gam H)-fv Cm,du,dv},du=-I K.U;dv=I Uc.K;{u1'[t]->du[[1]],u2'[t]->du[[2]],v1'[t]->dv[[1]],v2'[t]->dv[[2]]}];
pH=mu Tr[D[H,t].D[H,t]]/(2 nf[t]^2)-lam Tr[(H-La).(H-La)];
ea=EL[a[t]]/.sub;
ea=ea/.rr[t]->2 a[t] (a'[t]-nf[t] b0[t])/(kap zz[t]);
ea=ea/.{b0'[t]->D[a[t]/zz[t],t],b0[t]->a[t]/zz[t]}; ea=ea/.zz'[t]->nf[t];
ea=Expand[ea/.udot[ff]];
f0=ff/.First[Solve[ea==0,ff]];
JU=Uc.Cm.U;
gs=rv/zz[t]+1/(kap zz[t]^3)-pH/zz[t];
res=(-f0/nf[t]-gs)/.a[t]->(JU/zz[t])^(1/3);
Print["a-Gl Rest g = ",Simplify[res]];
g1=1/(kap t^3)-(pH/.nf[t]->1)/t;
ud1=udot[-g1 nf[t]]/.nf[t]->1;
mtot=Uc.(M+gam H).U; EH=a[t]^3 (mu Tr[D[H,t].D[H,t]]/2+lam Tr[(H-La).(H-La)]);
heq=Flatten[-D[mu a[t]^3 D[H,t],t]-(2 lam a[t]^3 (H-La)+gam rho)];
hsol=First[Solve[Thread[{heq[[1]],heq[[4]],(heq[[2]]+heq[[3]])/2,(heq[[2]]-heq[[3]])/(2 I)}==0],{h1''[t],h2''[t],x''[t],y''[t]}]];
Jd=(D[JU,t])/.ud1;
pH1=pH/.nf[t]->1;
bil=D[mtot+EH,t]+Jd/(kap t^3)-pH1 JU/t^2;
bil=bil/.hsol/.ud1/.a'[t]->(Jd/t-JU/t^2)/(3 a[t]^2);
bil=bil/.a[t]->(JU/t)^(1/3);
Print["Bilanz Rest = ",Simplify[bil]];
Hmin=La-gam rho/(2 lam ar^3);
pm=-lam Tr[(Hmin-La).(Hmin-La)];
Print["Grenzfall Rest p_H = ",Simplify[pm+gam^2 Tr[rho.rho]/(4 lam ar^6)]];
Print["Grenzfall Rest g = ",Simplify[(1/(kap xx^3)-(-gam^2 tr2/(4 lam (jj/xx)^2))/xx)-(1/(kap xx^3)+gam^2 tr2 xx/(4 lam jj^2))]];

(* ===== Block 2: numerisch. Eigener Integrator: Cooper-Verner Runge-Kutta 8. Ordnung, feste Schrittweite, WVM-kompiliert,
   Maschinengenauigkeit. Eigene Konstruktion des unter M und C invarianten Unterraums (Gram-Schmidt, d = 12); für P0_A bis
   t = 1 zusätzlich im vollen 16-dimensionalen Raum gerechnet (stimmt auf 1e-12 mit d = 12 überein). ===== *)
S={{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}};
cd={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1}/4.;
(* Startwerte aus k925_daten.json (Starts 37, 123, 74), Einträge {Zeile, Spalte, Wert} *)
starts={{{4,1,1.0+0.0 I},{9,2,-0.2198736752063926-0.07584930644504748 I},{13,2,0.9725751640171771+0.0 I}},{{9,2,-0.211577054503187-0.08972859642905902 I},{10,1,1.0+0.0 I},{11,2,0.9732337483824872+0.0 I}},{{6,1,1.0+0.0 I},{9,2,-0.2100742624864171-0.08701161812721757 I},{12,2,0.9738058238435788+0.0 I}}};
M16=N[I S/Sqrt[15]];C16=N[DiagonalMatrix[cd]];
add[B_,v_]:=Module[{w=v},Do[w=w-(Conjugate[b].w) b,{k,2},{b,B}];If[Norm[w]>10^-9,Append[B,w/Norm[w]],B]];
r=Sqrt[21];
A={{1/2},{1/4,1/4},{1/7,(-7-3r)/98,(21+5r)/49},{(11+r)/84,0,(18+4r)/63,(21-r)/252},{(5+r)/48,0,(9+r)/36,(-231+14r)/360,(63-7r)/80},{(10-r)/42,0,(-432+92r)/315,(633-145r)/90,(-504+115r)/70,(63-13r)/35},{1/14,0,0,0,(14-3r)/126,(13-3r)/63,1/9},{1/32,0,0,0,(91-21r)/576,11/72,(-385-75r)/1152,(63+13r)/128},{1/14,0,0,0,1/9,(-733-147r)/2205,(515+111r)/504,(-51-11r)/56,(132+28r)/245},{0,0,0,0,(-42+7r)/18,(-18+28r)/45,(-273-53r)/72,(301+53r)/72,(28-28r)/45,(49-7r)/18}};
am=N[PadRight[Prepend[A,{0}],{11,11}]]; cn=N[{0,1/2,1/2,(7+r)/14,(7+r)/14,1/2,(7-r)/14,(7-r)/14,1/2,(7+r)/14,1}]; bn=N[{1/20,0,0,0,0,0,0,49/180,16/45,49/180,1/20}];
mk[e0_]:=Module[{u16=ConstantArray[0.+0. I,{16,2}],B={},i=1,Q},Do[u16[[e[[1]],e[[2]]]]=e[[3]],{e,e0}];Do[B=add[B,u16[[All,k]]],{k,2}];While[i<=Length[B],B=add[B,M16.B[[i]]];B=add[B,C16.B[[i]]];i++];Q=Transpose[B];
 {u16,Q,Length[B],Developer`ToPackedArray[ConjugateTranspose[Q].M16.Q+0. I],Developer`ToPackedArray[ConjugateTranspose[Q].C16.Q+0. I]}];
comp[Mr_,Cr_,dim_]:=With[{Mm=Mr,cc=Cr,amm=am,cnn=cn,bnn=bn,e1=dim+2,e2=dim+3,e3=2 dim+2},Compile[{{y0,_Complex,2},{t0,_Real},{t1,_Real},{n,_Integer},{lam,_Real},{mu,_Real}},Module[{y=y0,h=(t1-t0)/n,t=t0,tt=t0,K=Table[y0,{11}],z=y0,acc=y0,u=y0[[All,1;;2]],H=y0[[All,3;;e1]],P=y0[[All,e2;;e3]],J=0.,g=0.},
Do[Do[z=y;Do[If[amm[[s,q]]!=0.,z=z+(h amm[[s,q]]) K[[q]]],{q,1,s-1}];tt=t+cnn[[s]] h;
  u=z[[All,1;;2]];H=z[[All,3;;e1]];P=z[[All,e2;;e3]];
  J=Re[Total[Flatten[Conjugate[u] (cc.u)]]];
  g=1/tt^3-Total[Flatten[Re[P]^2+Im[P]^2]] tt/(2 mu J^2)+lam Total[Flatten[Re[H]^2+Im[H]^2]]/tt;
  K[[s]]=Join[-I (Mm.u+H.u+g (cc.u)),P (tt/(mu J)),(-2 lam J/tt) H-u.ConjugateTranspose[u],2],{s,1,11}];
 acc=y;Do[If[bnn[[s]]!=0.,acc=acc+(h bnn[[s]]) K[[s]]],{s,1,11}];y=acc;t+=h,{n}];y],CompilationTarget->"WVM",RuntimeOptions->"Speed"]];
go[i_,lam_,hfine_,name_]:=Module[{u16,Q,dim,Mr,Cr,rk,jf,ur,J0,y,y6,y1,b},{u16,Q,dim,Mr,Cr}=mk[starts[[i]]];rk=comp[Mr,Cr,dim];
 jf[w_]:=Re[Total[Flatten[Conjugate[w[[All,1;;2]]] (Cr.w[[All,1;;2]])]]];
 ur=ConjugateTranspose[Q].u16;J0=Re[Total[Flatten[Conjugate[u16] (C16.u16)]]];
 y=Developer`ToPackedArray[Join[ur,-ur.ConjugateTranspose[ur]/(2 lam J0/0.5),ConstantArray[0.+0. I,{dim,dim}],2]+0. I];
 y6=rk[y,0.5,0.6,2000,lam,1.];y1=rk[y6,0.6,1.,8000,lam,1.];
 Print[name,"_J06=",InputForm[jf[y6]],"  ",name,"_J1=",InputForm[jf[y1]]];
 b=jf[rk[y1,1.,2.,Round[1/hfine],lam,1.]];Print[name,"_J2=",InputForm[b],"  h=",hfine];b];
(* Aufrufliste: {Start, lambda_H, Schrittweite auf [1, 2], Name} *)
Do[go@@p,{p,{{1,0.5,1.*^-5,"P0_A"},{1,5.,5.*^-5,"P0_B"},{2,0.5,1.*^-5,"P1_A"},{2,5.,5.*^-5,"P1_B"},{3,0.5,1.*^-5,"P2_A"},{3,5.,5.*^-5,"P2_B"}}}]
