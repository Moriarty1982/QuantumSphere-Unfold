(* H621 (k898b): unabhängige Gegenprobe in Wolfram Language. Matrizen neu aufgebaut wie in k893b (Tm und tau aus k743b). *)
(* Teil a exakt; Zählung der Alternativen bis Wortlänge 2 (Maschinenzahlen), Definition wie alternatives/s_hits in k898_test_h621.py. *)
Tm={{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}};
tau={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
id=IdentityMatrix[16]; e[i_]:=id[[i+1]];
prod[i_,j_,1]:=1;
prod[i_,j_,n_]:=With[{m=n/2},Which[i<m&&j<m,prod[i,j,m],i<m,prod[j-m,i,m],j<m,If[j==0,1,-1] prod[i-m,j,m],True,If[j==m,-1,1] prod[j-m,i-m,m]]];
left[i_]:=Transpose[Table[prod[i,j,16] e[BitXor[i,j]],{j,0,15}]];
B=Transpose[Table[If[i==0||i==8,1,-1] e[BitXor[i,8]],{i,0,15}]];
Cm=DiagonalMatrix[Join[ConstantArray[1,8],ConstantArray[-1,8]]];
L=B.Cm; K=Transpose[{e[0],e[8]}]; Z=K.Transpose[K]; Q=id-Z; Jm=Z-Q;
G=-L/2-L.Jm; Oo=-L.Jm; dd=Log[3]/2; H=Sqrt[3] Z+Q;
exp[x_]:=DiagonalMatrix[Exp[x Diagonal[Jm]]];
zero[m_]:=AllTrue[Flatten[FullSimplify[m]],#===0&];
Print["Checks: ",{left[8]==L, zero[Jm-DiagonalMatrix[Diagonal[Jm]]]}];
Print["a1 O orthogonal: ",zero[Oo.Transpose[Oo]-id]];
Print["a1 G = O(3Z+Q)/2: ",zero[G-Oo.(3 Z+Q)/2]];
Print["a1 (3Z+Q)/2 = (Sqrt3/2)(Cosh d 1 + Sinh d J): ",zero[TrigToExp[(3 Z+Q)/2-Sqrt[3]/2 (Cosh[dd] id+Sinh[dd] Jm)]]];
Print["a1 H.H = 3Z+Q: ",zero[H.H-(3 Z+Q)]];
Print["a1 H = 3^(1/4) exp((d/2)J): ",zero[H-3^(1/4) exp[dd/2]]];
Print["a2 Tanh d, Sech d: ",InputForm[FullSimplify[{Tanh[dd],Sech[dd],Cos[Pi/3]}]]];
hv=H.((e[0]+e[2])/Sqrt[2]); hv=FullSimplify[hv/Sqrt[hv.hv]];
Print["a3 H auf (e0+e2)/Sqrt2, Komponenten e0, e2, Rest null: ",InputForm[{hv[[1]],hv[[3]],Count[hv,0]==14}]];
Ap=Transpose[K].L.(left[1]+left[2]).G/Sqrt[2]; Am=Transpose[K].L.(left[1]-left[2]).G/Sqrt[2];
Dtil=DiagonalMatrix[tau]+Z; That=Tm/Sqrt[15]; P=(id+B)/2;
base=N[{B,Cm,Dtil,That,P,id-P,Z,Q,(id+Cm)/2,(id-Cm)/2,(id+Dtil)/2,(id-Dtil)/2,Transpose[Ap].Ap,Transpose[Am].Am,Transpose[Ap].Am,Transpose[Am].Ap}];
f=(e[2]+e[9])/Sqrt[2]; E0=N[Transpose[{f,L.f}]];
canon[m_]:=Module[{v=m/Norm[Flatten[m]],first},first=SelectFirst[Flatten[v],Abs[#]>10^-9&];If[first<0,-v,v]];
key[v_]:=Round[10^8 Flatten[v]];
alts[gens_,len_]:=Module[{seen=<||>,imgs={},level={E0},nxt,m,v,k},
 Do[If[n>0,level=Flatten[Table[g.w,{w,level},{g,gens}],1]]; nxt={};
  Do[m=level[[i]]; With[{a=m[[All,1]],b=m[[All,2]]},
    If[(a.a)(b.b)+(a.b)^2>=10^-18, v=canon[m]; k=key[v]; If[!KeyExistsQ[seen,k], seen[k]=True; AppendTo[imgs,v]; AppendTo[nxt,m]]]],{i,Length[level]}];
  level=nxt,{n,0,len}]; imgs];
rot[deg_]:=N[{{Cos[deg Degree],-Sin[deg Degree]},{Sin[deg Degree],Cos[deg Degree]}}];
hits[imgs_,deg_]:=Module[{flat=Flatten/@imgs,rf,R=rot[deg],c=0},rf=Flatten[#.R]&/@imgs;
 Do[If[i!=j&&Min[Max[Abs[rf[[i]]-flat[[j]]]],Max[Abs[rf[[i]]+flat[[j]]]]]<10^-9,c++],{i,Length[imgs]},{j,Length[imgs]}];c];
Do[With[{im=alts[s[[2]],2]},Print[s[[1]],": Alternativen ",Length[im],", 60-Grad-Treffer ",hits[im,60],", 45-Grad-Treffer ",hits[im,45]]],
 {s,{{"Bestand allein (16 Buchstaben)",base},{"mit H, H' (18 Buchstaben)",Join[base,N[{H,Z+Sqrt[3] Q}]]}}}];
