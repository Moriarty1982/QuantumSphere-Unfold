(* H620 (k893b): unabhängige Gegenprobe in Wolfram Language. Matrizen neu aufgebaut (Tm und tau aus k743b). *)
(* Ausgeführt am 21.12.2026 über den Wolfram-MCP-Kernel (15.0.1) in zwei Aufrufen wegen der 60-s-Grenze: Kopf + exakter Teil, Kopf + Wortsuche (Maschinenzahlen). *)
Tm={{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}};
tau={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
id=IdentityMatrix[16]; e[i_]:=id[[i+1]];
prod[i_,j_,1]:=1;
prod[i_,j_,n_]:=With[{m=n/2},Which[i<m&&j<m,prod[i,j,m],i<m,prod[j-m,i,m],j<m,If[j==0,1,-1] prod[i-m,j,m],True,If[j==m,-1,1] prod[j-m,i-m,m]]];
left[i_]:=Transpose[Table[prod[i,j,16] e[BitXor[i,j]],{j,0,15}]];
B=Transpose[Table[If[i==0||i==8,1,-1] e[BitXor[i,8]],{i,0,15}]];
Cm=DiagonalMatrix[Join[ConstantArray[1,8],ConstantArray[-1,8]]];
L=B.Cm; K=Transpose[{e[0],e[8]}]; Z=K.Transpose[K]; Q=id-Z;
G=-L/2-L.(Z-Q); U=-Z+(id+Sqrt[3] L).Q/2; Ui=Transpose[U];
Dtil=DiagonalMatrix[tau]+Z; That=Tm/Sqrt[15]; P=(id+B)/2;
f=(e[2]+e[9])/Sqrt[2]; l=L.f;
V=Sqrt[2] Transpose[{P.f,(id-P).f}]; W=L.V; E4=Join[V,W,2];
Ap=Transpose[K].L.(left[1]+left[2]).G/Sqrt[2]; Am=Transpose[K].L.(left[1]-left[2]).G/Sqrt[2];
r[om_]:=Simplify[(f.om.f)(l.om.l)+(f.om.l)(l.om.f)];
Print["checks: ",{left[8]==L, Simplify[MatrixPower[U,3]]==-id, Simplify[U.f-(f/2+Sqrt[3] l/2)]==0 f, Dtil.f==f, Dtil.l==-l}];
Print["r(U) = ",InputForm[r[U]]," r(u) = ",InputForm[r[Ui]]," r(UU) = ",InputForm[r[U.U]]," r(D) = ",InputForm[r[Dtil]]," r(T) = ",InputForm[r[That]]," r(TU) = ",InputForm[r[That.U]]];
Print["r(UDu) = ",InputForm[r[U.Dtil.Ui]]," r(BUBu) = ",InputForm[r[B.U.B.Ui]]," r(DU) = ",InputForm[r[Dtil.U]]," r(B) = ",InputForm[r[B]]," r(C) = ",InputForm[r[Cm]]];
gram=Simplify[Table[With[{a=MatrixPower[U,i],b=MatrixPower[U,j]},(a.f).(b.f) (a.l).(b.l)+(a.f).(b.l) (a.l).(b.f)],{i,0,2},{j,0,2}]];
Print["Gram = ",InputForm[gram]," Rang ",MatrixRank[gram]];
Print["Konjugation B,C,D: ",{Simplify[B.U.B]==Ui,Simplify[Cm.U.Cm]==Ui,Simplify[Dtil.U.Dtil]==Ui}];
k=Simplify[(Am.E4).Transpose[Ap.Dtil.E4].Inverse[(Ap.Dtil.E4).Transpose[Ap.Dtil.E4]]];
Print["Wandtausch k = ",InputForm[k]," exakt: ",Simplify[Am.E4-k.Ap.Dtil.E4]==0 (Am.E4)];
(* Wortsuche numerisch *)
gens=N[{B,Cm,Dtil,That,U,Ui}]; ex={0,0,0,0,1,-1}; fn=N[f]; ln=N[l];
tg=N[Transpose[Am.E4].(Am.E4)]; apn=N[Ap]; e4n=N[E4];
ms={N[id]}; es={0}; uf={True}; cnt=<|"e0"->0,"ne"->0,"half_e0"->0,"half_ne"->0,"c1_e0"->0,"c1_ne"->0,"ufree_half"->0|>; ufmin=1.;
Do[ms=Join@@Table[ms.gens[[g]],{g,6}]; es=Join@@Table[es+ex[[g]],{g,6}]; uf=Join@@Table[If[g<5,uf,ConstantArray[False,Length[uf]]],{g,6}];
 ra=Abs[(ms.fn).fn (ms.ln).ln+(ms.ln).fn (ms.fn).ln];
 e0=Boole[Mod[#,3]==0]&/@es; half=Boole[Abs[#-0.5]<10^-9]&/@ra;
 c1=Boole[Max[Abs[Transpose[apn.#.e4n].(apn.#.e4n)-tg]]<10^-9]&/@ms; ufb=Boole/@uf;
 cnt["e0"]+=Total[e0]; cnt["ne"]+=Total[1-e0]; cnt["half_e0"]+=e0.half; cnt["half_ne"]+=(1-e0).half;
 cnt["c1_e0"]+=e0.c1; cnt["c1_ne"]+=(1-e0).c1; cnt["ufree_half"]+=ufb.half;
 ufmin=Min[ufmin,Min[Abs[Pick[ra,uf]-0.5]]],{5}];
Print["Wortsuche: ",Normal[cnt]];
Print["U-frei: kleinster Abstand zu 1/2 = ",ufmin," (113/225-1/2 = ",N[113/225-1/2],")"];
