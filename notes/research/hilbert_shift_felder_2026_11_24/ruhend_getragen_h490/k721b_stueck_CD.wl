(* k721b Stueck C (K3-Tabelle n = 8) und Stueck D (K5, K6 n = 8); jeweils mit dem Vorspann aus k721b_gegenprobe.wl auszufuehren
   (cj, mul, fz, zq, prop, Lm, Rm, setup). So im Wolfram-Evaluator gelaufen; Ausgabe in k721b_out.txt. *)
(* ===== Stueck C ===== *)
setup[8];
ap[A_,anti_,w_]:=A.If[anti,Conjugate[w],w];
relsp[B_]:=Which[MatrixRank[B]==Length[Bp]&&MatrixRank[Join[B,Bp]]==Length[Bp],"= N+",MatrixRank[B]==Length[Bm]&&MatrixRank[Join[B,Bm]]==Length[Bm],"= N-",True,"weder N+ noch N-"];
cmpc[ls_,rs_]:=Module[{cs,c0,ok},
 If[AllTrue[ls,zq]&&AllTrue[rs,zq],Return["0=0"]];
 If[AllTrue[rs,zq],Return["rechts 0, links != 0"]];
 If[Count[Transpose[{ls,rs}],{l_,r_}/;zq[r]&&!zq[l]]>0,Return["teils rechts 0, links != 0 [nicht fest]"]];
 cs=Table[If[zq[rs[[j]]],Missing[],Simplify[ls[[j,fz[rs[[j]]]]]/rs[[j,fz[rs[[j]]]]]]],{j,Length[rs]}];
 cs=DeleteMissing[cs];c0=First[cs];
 ok=AllTrue[Range[Length[rs]],zq[Expand[ls[[#]]-c0 rs[[#]]]]&];
 If[ok,"c = "<>ToString[c0,InputForm]<>" [fest]","nicht fest"]];
ops={"J_B"->JB,"X=R(e)C"->Rr.Cm,"C"->Cm,"kappa"->kap,"kappa.J_B"->kap.JB,"J_L"->JRm};
xf=Bp[[1]]+2 Bp[[2]]-Bp[[3]];
SeedRandom[721];
gr[d_]:=Module[{v},v=RandomInteger[{-3,3},d]+I RandomInteger[{-3,3},d];If[zq[v],gr[d],v]];
xs=Table[gr[3].Bp,{25}];
vg=Table[gr[2].{ev0,ee},{25}];
Do[Module[{nm=o[[1]],A=o[[2]],AP,xA,cl,rst,car,fr,fc,fr2,fc2,role,wh},
 AP[w_]:=ap[A,anti,w];
 wh[w_]:=Module[{f1=prop[w,rp],f2=prop[w,rm]},If[f1=!=None&&f1=!="Null",ToString[f1]<>"*(1+ie)",If[f2=!=None&&f2=!="Null",ToString[f2]<>"*(1-ie)","weder 1+-ie"]]];
 xA=AP[xf];cl=If[zq[Expand[Lm[xA].rp]],"N+",If[zq[Expand[Lm[xA].rm]],"N-","weder"]];
 If[cl==="weder",role="Bild nicht in N+-",
  rst=If[cl==="N+",rp,rm];car=If[cl==="N+",rm,rp];
  fr=prop[AP[rp],rst];fc=prop[AP[rm],car];fr2=prop[AP[rp],car];fc2=prop[AP[rm],rst];
  role=If[fr=!=None&&fc=!=None,"Rollen ERHALTEN (Faktoren "<>ToString[fr]<>", "<>ToString[fc]<>")",If[fr2=!=None&&fc2=!=None,"Rollen VERTAUSCHT (Faktoren "<>ToString[fr2]<>", "<>ToString[fc2]<>")","gemischt"]]];
 Print["\n[",nm,If[anti," anti"," lin"],"] A(N+) ",relsp[AP/@Bp],"; A(N-) ",relsp[AP/@Bm],"; A(1+ie) = ",wh[AP[rp]],"; A(1-ie) = ",wh[AP[rm]],"; x fest in N+ -> Bild in ",cl,"; ",role];
 Do[Module[{vl=vv[[2]],L1,L2,Rxv,Rvx},
   L1=Table[Expand[Lm[AP[xs[[j]]]].AP[vl[[j]]]],{j,25}];L2=Table[Expand[Lm[AP[vl[[j]]]].AP[xs[[j]]]],{j,25}];
   Rxv=Table[Expand[AP[Expand[Lm[xs[[j]]].vl[[j]]]]],{j,25}];Rvx=Table[Expand[AP[Expand[Lm[vl[[j]]].xs[[j]]]]],{j,25}];
   Print["   ",vv[[1]],": (a) ",cmpc[L1,Rxv]," | (b) ",cmpc[L1,Rvx]," | (c) ",cmpc[L2,Rvx]," | (d) ",cmpc[L2,Rxv]]],
  {vv,{"v=1-ie"->Table[rm,25],"v=1+ie"->Table[rp,25],"v allg."->vg}}]],
 {o,ops},{anti,{False,True}}];

(* ===== Stueck D: K5, K6 ===== *)
Print["K5: Sum_{k>=1} N q^k = ",Simplify[Sum[N0 q^k,{k,1,Infinity}],Assumptions->0<q<1],"; q = ",Solve[N0 q/(1-q)==1,q],"; tanh eta bei q = 1/(N+1): ",Simplify[(1-1/(N0+1))/(1+1/(N0+1))],"; eta = ",Simplify[Log[N0+1]/2]];
Print["(i)  Sum 3^-k = ",Sum[3^-k,{k,1,Infinity}],"; eta = ArcTanh[1/3] = ",N[ArcTanh[1/3],15]," im Fenster: ",0.549074<=N[ArcTanh[1/3]]<=0.549784];
Print["(ii) Sum 2*3^-k = ",Sum[2 3^-k,{k,1,Infinity}],"; eta = ArcTanh[1/2] = ",N[ArcTanh[1/2],15],"; im Fenster: ",0.549074<=N[ArcTanh[1/2]]<=0.549784];
Print["(iii) Teilsummen: ",Table[{K,N[Sum[1+3^-k,{k,1,K}],10]},{K,{1,2,5,10,100,1000}}]];
cas[Nn_]:=Module[{x,gam,sol,f},f[xv_?NumericQ]:=Nn NSum[xv^Sqrt[k (k+2)/3],{k,1,Infinity},WorkingPrecision->30]-1;
  sol=x/.FindRoot[f[x],{x,0.27,0.2,0.4},WorkingPrecision->30,AccuracyGoal->18,PrecisionGoal->18];gam=-Log[2,sol];{sol,gam,Sqrt[(gam-1)/(gam+1)]}];
Do[Module[{r=cas[Nn]},Print["(iv) N = ",Nn,": x = ",N[r[[1]],15],", gamma_L = ",N[r[[2]],15],", beta = ",N[r[[3]],12],"; im Fenster: ",0.549074<=N[r[[3]]]<=0.549784]],{Nn,{2}}];
setup[8];
xf=Bp[[1]]+2 Bp[[2]]-Bp[[3]];tv=Lm[xf].rm;
ys=Table[Unique["y"],{n}];
DG[P_]:=Expand[Sum[(Sum[ys[[a]] Gm[[a,b]],{a,n}]) D[P,ys[[b]]],{b,n}]];
lf[v_]:=v.ys;
lamr=prop[Gm.rp,rp];lamt=prop[Gm.tv,tv];lamc=prop[Gm.rm,rm];
Print["K6: G r = ",lamr," r; G t = ",lamt," t (nur Richtungen != 0: ",zq[tv[[kern]]],"); G (1-ie) = ",lamc];
Do[Print["k = ",k,": ",Table[Module[{P=Expand[lf[p[[2]]]^k]},p[[1]]<>": Rest D(P)-k lam P = "<>ToString[Expand[DG[P]-k p[[3]] P]]<>" (Ladung "<>ToString[k p[[3]]]<>")"],{p,{{"ruhend r^k",rp,lamr},{"getragen t^k",tv,lamt}}}]],{k,1,4}];
(* Lauf 6: Kern-Polynome mit explizitem conj(w0) *)
xx=Table[Unique["x"],{n}];w0=xx[[1]]+I xx[[h+1]];w0b=xx[[1]]-I xx[[h+1]];
sub=Thread[xx->Inverse[JB].xx];
Print["ArcTanh[1/2] - Log[3]/2: ",FullSimplify[ArcTanh[1/2]-Log[3]/2]];
Do[Module[{f=Expand[w0^k],fb=Expand[w0b^k]},
  Print["k = ",k,": Lie-Ladung w0^k = ",Simplify[Expand[Sum[D[f,xx[[a]]] (Gm.xx)[[a]],{a,n}]]/f],"; conj(w0)^k = ",Simplify[Expand[Sum[D[fb,xx[[a]]] (Gm.xx)[[a]],{a,n}]]/fb],"; J_B w0^k / conj(w0)^k = ",Simplify[Expand[f/.sub]/fb]]],{k,1,4}];
