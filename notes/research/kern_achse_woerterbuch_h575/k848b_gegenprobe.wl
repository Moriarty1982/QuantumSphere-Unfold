(* k848b - unabhaengige Wolfram-Gegenprobe zu k848 (H575). Ausgefuehrt in vier Stuecken ueber WolframLanguageEvaluator (60-s-Grenze).
   Stueck 1: Definitionen + Dimensionen E_G, E_C(kappa), E_J(J_w). Die Definitionen werden in jedem Stueck wiederholt (zustandsloser Kern). *)
ii={{0,1},{-1,0}}; jj={{1,0},{0,-1}}; kk={{0,1},{1,0}}; id=IdentityMatrix[2];
bas={id,ii,jj,kk};
co[M_]:={(M[[1,1]]+M[[2,2]])/2,(M[[1,2]]-M[[2,1]])/2,(M[[1,1]]-M[[2,2]])/2,(M[[1,2]]+M[[2,1]])/2};
el[v_]:=v[[1]]id+v[[2]]ii+v[[3]]jj+v[[4]]kk;
Lm[x_]:=Transpose[co[x.#]&/@bas]; Rm[x_]:=Transpose[co[#.x]&/@bas]; Adm[x_]:=Transpose[co[x.#.Inverse[x]]&/@bas];
kap=DiagonalMatrix[{1,-1,-1,-1}]; tr=Transpose[co[Transpose[#]]&/@bas];
Gj=-Lm[jj]/2-Rm[jj]; GK={{0,3/2},{-3/2,0}}; Cc={{1,0},{0,-1}}; JB={{0,1},{1,0}};
a=Array[ar,{4,2}]; b=Array[br,{4,2}]; unk=Join[Flatten[a],Flatten[b]];
eqs[P_,Q_,anti_:False]:=Module[{Qr=Re[Q],Qi=Im[Q]},
 If[!anti,Join[Flatten[a.P-(Qr.a-Qi.b)],Flatten[b.P-(Qr.b+Qi.a)]],Join[Flatten[a.P-Qr.a],Flatten[b.P+Qr.b]]]];
ns[e_]:=NullSpace[Normal[CoefficientArrays[e,unk][[2]]]];
dim[e_]:=Length[ns[e]];
Print["Spec Gj: ",Sort[Eigenvalues[Gj]]];
Print["EG dims lam=I,-I,1,-1: ",dim[eqs[GK,#*Gj]]&/@{I,-I,1,-1}];
Print["EC kappa lin/antilin: ",dim[eqs[Cc,kap]]," ",dim[eqs[Cc,kap,True]]];
Print["EJ dims (L(i),R(i),Ad(i),L(j),R(j),Ad(j),L(k),R(k),Ad(k),kappa,Transp): ",
 dim[eqs[JB,#]]&/@{Lm[ii],Rm[ii],Adm[ii],Lm[jj],Rm[jj],Adm[jj],Lm[kk],Rm[kk],Adm[kk],kap,tr}];
(* Stueck 2: alle 968 Kombinationen lam x C_w x (lin/antilin) x J_w, Bestands-Zellen *)
W={Lm[ii],Rm[ii],Adm[ii],Lm[jj],Rm[jj],Adm[jj],Lm[kk],Rm[kk],Adm[kk],kap,tr};
Wn={"L(i)","R(i)","Ad(i)","L(j)","R(j)","Ad(j)","L(k)","R(k)","Ad(k)","kappa","Transp"};
cnt=0;nz=0;
Do[Do[Do[Do[ cnt++; n=ns[Join[eqs[GK,lam*Gj],eqs[Cc,W[[c]],an],eqs[JB,W[[jw]]]]];
 If[Length[n]>0,nz++;Print[lam," ",Wn[[c]]," ",an," ",Wn[[jw]]," dim ",Length[n]]],{jw,11}],{an,{False,True}}],{c,11}],{lam,{I,-I,1,-1}}];
Print["Kombinationen ",cnt," mit Dim>0: ",nz];
Do[Print["lam=",lam," kappa ",an," E_G+E_C dim ",Length[ns[Join[eqs[GK,lam*Gj],eqs[Cc,kap,an]]]],
  " +J2 dims ",Table[Length[ns[Join[eqs[GK,lam*Gj],eqs[Cc,kap,an],eqs[JB,w]]]],{w,{kap,Adm[ii],Adm[kk]}}]],{lam,{I,-I}},{an,{False,True}}];
Print[ns[Join[eqs[GK,I*Gj],eqs[Cc,kap]]]];
(* Stueck 3: J1 (nichtlinear) und H575c(2) *)
toD[v_]:=Table[v[[2(r-1)+c]]+I v[[8+2(r-1)+c]],{r,4},{c,2}];
j1[lam_,cw_,an_]:=Module[{n=ns[Join[eqs[GK,lam*Gj],If[cw===None,{},eqs[Cc,cw,an]]]],p,D0,T,S,e,sol},
 p=Array[pp,Length[n]]; D0=Sum[p[[i]]toD[n[[i]]],{i,Length[n]}];
 T=el[D0[[All,1]]]; S=el[D0[[All,2]]];
 e=Flatten[{T-S.S,S-S.T}]; e=Flatten[{ComplexExpand[Re[e]],ComplexExpand[Im[e]]}];
 sol=Solve[Thread[e==0],p,Reals]; {Length[n],sol}];
Print["EG(i)+J1: ",j1[I,None,False]]; Print["EG(-i)+J1: ",j1[-I,None,False]];
Print["EG(i)+EC(kappa lin)+J1: ",j1[I,kap,False]]; Print["EG(-i)+EC(kappa lin)+J1: ",j1[-I,kap,False]];
Print["EG(i)+EC(L(j) anti)+J1: ",j1[I,Lm[jj],True]];
Do[Module[{D=Transpose[{{1,0,0,0},S}],unkn=Array[uu,6],Oh,e,sol},
 Oh=unkn[[1]]Lm[ii]+unkn[[2]]Rm[ii]+unkn[[3]]Lm[jj]+unkn[[4]]Rm[jj]+unkn[[5]]Lm[kk]+unkn[[6]]Rm[kk];
 e=Flatten[D.GK-Oh.D]; sol=Solve[Thread[e==0],unkn];
 Print["D(e8)=",S," : 6-Param Oh Loesung: ",sol]],{S,{{0,0,1,0},{0,0,0,1},{0,0,Sqrt[3]/2,1/2},{0,1,0,0},{0,0,I,0}}}];
Module[{D=Transpose[{{1,0,0,0},{0,0,Cos[x],Sin[x]}}],unkn=Array[uu,6],Oh,e},
 Oh=unkn[[1]]Lm[ii]+unkn[[2]]Rm[ii]+unkn[[3]]Lm[jj]+unkn[[4]]Rm[jj]+unkn[[5]]Lm[kk]+unkn[[6]]Rm[kk];
 e=Flatten[D.GK-Oh.D]; Print["D(chi) symbolisch: ",Simplify[Solve[Thread[e==0],unkn]]]];
(* Stueck 4: W' fuer E_G(+i) *)
e1=DiagonalMatrix[{1,0}]; e2=DiagonalMatrix[{0,1}];
D1m=(al e1+be e2)/2; D2m=(be e2-al e1)/(2 I); m=c D1m+s D2m;
Print["det m (lam=+i) = ",Factor[Det[m]]];
Print["Reelle Nullstellen c^2+s^2==0: ",Reduce[c^2+s^2==0,{c,s},Reals]];
Print["D1: det(c+s j)=",Det[c IdentityMatrix[2]+s DiagonalMatrix[{1,-1}]]," ; DW: ",Det[c IdentityMatrix[2]+s I DiagonalMatrix[{1,-1}]]];
