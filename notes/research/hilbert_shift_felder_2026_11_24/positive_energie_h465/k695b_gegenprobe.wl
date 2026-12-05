(* k695b (H465): Wolfram-Gegenprobe zu k695. Exakt/symbolisch, ein Lauf unter 55 s (WolframLanguageEvaluator ueber MCP). Kein LeviCivita.
   Inhalt: D1 Kontrollen (+2, (Sqrt[97]-13)/2, (Sqrt[97]-1)/8), B2 Vorzeichen fuer alle M>0, x>0 (Reduce), Lesart C (x<0), H440-Form oberes Niveau,
   p* > 1/4 <=> Spinmittel > 0, 4x4-Eigenwerte, Brannen d = 2/9, Naeherungen von dA/M. *)
dT[M_,x_]:=x+Sqrt[M^2+x^2]-M; dS[M_,x_]:=-3x+Sqrt[M^2+9x^2]-M; dA[M_,x_]:=(3dT[M,x]+dS[M,x])/4;
Print["D1 Triplett: ",dT[2,3/2]," Singulett: ",FullSimplify[dS[2,3/2]]," N=",N[dS[2,3/2],10]," Spinmittel: ",FullSimplify[dA[2,3/2]]," N=",N[dA[2,3/2],10]];
Print["D1 gegen (Sqrt[97]-1)/8: ",FullSimplify[dA[2,3/2]-(Sqrt[97]-1)/8]];
Print["B2 Triplett>0: ",Reduce[ForAll[{M,x},M>0&&x>0,dT[M,x]>0],Reals]];
Print["B2 Singulett<0: ",Reduce[ForAll[{M,x},M>0&&x>0,dS[M,x]<0],Reals]];
Print["B2 Spinmittel>0: ",Reduce[ForAll[{M,x},M>0&&x>0,dA[M,x]>0],Reals]];
Print["B2 Spinmittel x<0 (Lesart C) >0: ",Reduce[ForAll[{M,x},M>0&&x<0,dA[M,x]>0],Reals]];
Print["B4 H440 oberes Niveau: ",Reduce[ForAll[{G,J},G>0&&J!=0,Sqrt[J^2+4G^2]-2G>0],Reals]];
Print["B4 H440 Spektrum G=1,J=3/2: ",Eigenvalues[-({{0,1,0,0},{1,0,0,0},{0,0,0,1},{0,0,1,0}}+{{0,0,1,0},{0,0,0,1},{1,0,0,0},{0,1,0,0}})+3/2*DiagonalMatrix[{1,-1,-1,1}]]];
pst[M_,x_]:=dT[M,x]/(dT[M,x]-dS[M,x]);
Print["p*(2,3/2)=",FullSimplify[pst[2,3/2]]," N=",N[pst[2,3/2],8]];
Print["p*>1/4 <=> dA>0: ",Reduce[ForAll[{M,x},M>0&&x>0,pst[M,x]>1/4],Reals]];
X={{0,1},{1,0}};Y={{0,-I},{I,0}};id=IdentityMatrix[2];
H4[m1_,m2_,a_]:=m1 KroneckerProduct[X,id]+m2 KroneckerProduct[id,X]+a (KroneckerProduct[X,X]+KroneckerProduct[Y,Y]);
Print["4x4 m1=m2=1, s*x=3/2 (Triplett): ",Eigenvalues[H4[1,1,3/2]]];
Print["4x4 m1=m2=1, s*x=-9/2 (Singulett): ",Simplify[Eigenvalues[H4[1,1,-9/2]]]];
l[d_,k_]:=1+Sqrt[2]Cos[d+2Pi k/3];
Print["Brannen d=2/9: ",N[Table[l[2/9,k],{k,0,2}],8]," K=",N[Total[Table[l[2/9,k]^2,{k,0,2}]]/Total[Table[l[2/9,k],{k,0,2}]]^2,8]," sqrt(me/mtau)=",N[Sqrt[0.51099895/1776.969],6]," l ratio=",N[Min[Table[l[2/9,k],{k,0,2}]]/Max[Table[l[2/9,k],{k,0,2}]],6]];
Print["dA/M klein: ",Series[dA[1,x],{x,0,2}]," gross: ",Limit[dA[1,x]/x,x->Infinity]];
