(* H391 k619b: exakte Gegenprobe zu k619_test_h391.py. Konstruktion wie k618b (Sedenionen, L8, R8, G = -L8/2 - R8), psi = rot(2 pi/3), Kopien H237.
   Aufruf: Evaluator ohne Zustand, ganzer Text je Aufruf. Ausgabe: k619b_out.txt *)
conj[x_]:=Join[{x[[1]]},-Rest[x]];
mul[x_,y_]:=Module[{n=Length[x],h,a,b,c,d},If[n==1,Return[x*y]];h=n/2;a=x[[;;h]];b=x[[h+1;;]];c=y[[;;h]];d=y[[h+1;;]];
 Join[mul[a,c]-mul[conj[d],b],mul[d,a]+mul[b,conj[c]]]];
N16=16;E16=IdentityMatrix[16];Id=IdentityMatrix[16];
Lm[i_]:=Transpose[Table[mul[E16[[i+1]],E16[[k]]],{k,16}]];
Rm[i_]:=Transpose[Table[mul[E16[[k]],E16[[i+1]]],{k,16}]];
L8=Lm[8];R8=Rm[8];G=-L8/2-R8;
C16=DiagonalMatrix[Join[ConstantArray[1,8],ConstantArray[-1,8]]];
JB=L8.C16;
TT=Table[mul[E16[[i]],E16[[j]]],{i,16},{j,16}];
rot[d_]:=Module[{M=IdentityMatrix[16]},Do[M[[i+1,i+1]]=Cos[d];M[[i+9,i+9]]=Cos[d];M[[i+9,i+1]]=Sin[d];M[[i+1,i+9]]=-Sin[d],{i,1,7}];M];
PSI=rot[2Pi/3];
ker={1,9};dir=Complement[Range[16],ker];
autDef[P_]:=Max[Flatten[Table[Simplify[Norm[P.TT[[i,j]]-Sum[P[[a,i]]P[[b,j]]TT[[a,b]],{a,16},{b,16}]]],{i,16},{j,16}]]]; 
autDefVec[P_]:=Module[{lhs,rhs},
  lhs=Table[P.TT[[i,j]],{i,16},{j,16}]; (* W(e_i e_j) *)
  rhs=Table[Sum[P[[a,i]]P[[b,j]]TT[[a,b]],{a,16},{b,16}],{i,16},{j,16}];
  Max[Abs[Flatten[Simplify[lhs-rhs]]]]];
Print["Konstruktion: L8^2+1 = 0: ",Simplify[L8.L8+Id]==0*Id,"; R8^2+1 = 0: ",R8.R8+Id==0*Id,"; JB^2 = 1: ",JB.JB==Id,"; G antisym: ",G==-Transpose[G]];
Print["Eigenwerte von G: ",Sort[Eigenvalues[G]]];
Print["G|Kern = ",G[[ker,ker]],"; G|Dir + I/2 = 0: ",Simplify[G[[dir,dir]]+rot[Pi/2][[dir,dir]]/2]==0*G[[dir,dir]]];
(* Kopien *)
cop={{1,0},{-1/2,Sqrt[3]/2},{-1/2,-Sqrt[3]/2}};
CB=Table[Prepend[Table[cop[[k,1]]E16[[i+1]]+cop[[k,2]]E16[[i+9]],{i,1,7}],E16[[1]]],{k,3}];
imgCopy[W_]:=Table[Module[{Bi=Transpose[W.Transpose[CB[[k]]]],r},
  r=Select[Range[3],MatrixRank[Join[Bi,CB[[#]]]]==8&]; If[r==={},0,First[r]]],{k,3}];
Print["psi: Defekt = ",autDefVec[PSI],"; psi^3 = 1: ",Simplify[MatrixPower[PSI,3]]==Id,"; Kopien-Bild psi: ",imgCopy[PSI]," (k -> V_k')"];
ts={Pi/3,2Pi/3,Pi,4Pi/3,5Pi/3,2Pi};
names={"pi/3","2pi/3","pi","4pi/3","5pi/3","2pi"};
Do[
 t=ts[[n]];
 U=Simplify[MatrixExp[t G]];
 kb=U[[ker,ker]]; Kt=IdentityMatrix[16]; Kt[[ker,ker]]=kb;
 W=Simplify[Inverse[Kt].U];
 al=ArcTan[U[[1,1]],U[[9,1]]];  (* Kernwinkel: e0 -> cos a e0 + sin a e8 *)
 Wp=Simplify[MatrixExp[-al L8].U];
 Print["--- t = ",names[[n]]," ---  Kernwinkel von U: ",al,"; U orthogonal: ",Simplify[Transpose[U].U]==Id];
 Print["  U Kopien-Bild: ",imgCopy[U]];
 Do[Module[{M=pair[[2]],ad,eq},
   ad=autDefVec[M];
   eq=Select[{{"1",Id},{"psi",PSI},{"psi^-1",Inverse[PSI]},{"-1_Dir",rot[Pi]}},Simplify[M-#[[2]]]==0*Id&];
   Print["  ",pair[[1]],": Kern fest: ",Simplify[M[[ker,ker]]]==IdentityMatrix[2],"; Automorphismus-Defekt: ",ad," -> ",If[ad===0,"AUTOMORPHISMUS","kein Automorphismus"],"; gleich: ",If[eq==={},"keines",eq[[All,1]]],"; Kopien-Bild: ",imgCopy[M]]],
  {pair,{{"W_t (Kern-Zerlegung)",W},{"W'_t (e^{-alpha L8})",Wp}}}];
 Print["  U_t = (+-)psi^k ? ",Select[{{"psi",PSI},{"-psi",-PSI},{"psi^-1",Inverse[PSI]},{"-psi^-1",-Inverse[PSI]},{"1",Id},{"-1",-Id}},Simplify[U-#[[2]]]==0*Id&][[All,1]]];
 ,{n,6}];
(* B2 *)
Print["B2: U^T JB U = +-JB (auf S), t = k pi/3, k = 0..12: ",Table[With[{U=Simplify[MatrixExp[k Pi/3 G]]},
  If[Simplify[Transpose[U].JB.U-JB]==0*Id,k->"+",If[Simplify[Transpose[U].JB.U+JB]==0*Id,k->"-",k->"gebrochen"]]],{k,0,12}]];
Print["B2: nur Kernblock (2x2): ",Table[With[{U=Simplify[MatrixExp[k Pi/3 G]][[ker,ker]],J=JB[[ker,ker]]},
  If[Simplify[Transpose[U].J.U-J]==0*J,k->"+",If[Simplify[Transpose[U].J.U+J]==0*J,k->"-",k->"gebrochen"]]],{k,0,12}]];
Print["{JB,G} = 0: ",JB.G+G.JB==0*Id,"; {C16,G} = 0: ",C16.G+G.C16==0*Id,"; C16.psi.C16 = psi^-1: ",Simplify[C16.PSI.C16-Inverse[PSI]]==0*Id,"; JB.psi.JB^-1 = psi^-1: ",Simplify[JB.PSI.Inverse[JB]-Inverse[PSI]]==0*Id];
Print["Kopien-Mengen-Gruppe (U_t permutiert die Kopien), t = k pi/3, k = 0..12: ",Table[k->imgCopy[Simplify[MatrixExp[k Pi/3 G]]],{k,0,12}]];
Print["U_{pi/3}^2 = U_{2pi/3}: ",Simplify[MatrixExp[Pi/3 G].MatrixExp[Pi/3 G]-MatrixExp[2Pi/3 G]]==0*Id,"; U_{2pi/3} = -psi: ",Simplify[MatrixExp[2Pi/3 G]+PSI]==0*Id,"; U_{4pi/3} = psi^-1: ",Simplify[MatrixExp[4Pi/3 G]-Inverse[PSI]]==0*Id,"; U_{2pi} = -1: ",Simplify[MatrixExp[2Pi G]+Id]==0*Id,"; U_pi^2 = -1: ",Simplify[MatrixExp[Pi G].MatrixExp[Pi G]+Id]==0*Id];
