(* H605 k878b: Wolfram-Gegenprobe. Lauf am 15.12.2026 ueber den Wolfram-MCP-Kernel (WolframLanguageEvaluator); Ausgabe in k878b_out.txt von Hand uebernommen. *)
cj[x_]:=Prepend[-Rest[x],First[x]];
mul[x_,y_]:=If[Length[x]==1,x y,Module[{h=Length[x]/2,a,b,c,d},a=x[[;;h]];b=x[[h+1;;]];c=y[[;;h]];d=y[[h+1;;]];Join[mul[a,c]-mul[cj[d],b],mul[d,a]+mul[b,cj[c]]]]];
E16=IdentityMatrix[16]; Lm[i_]:=Transpose[Table[mul[E16[[i+1]],E16[[k]]],{k,16}]];
L8=Lm[8]; L1=Lm[1]; L9=Lm[9];
C16=DiagonalMatrix[Join[ConstantArray[1,8],ConstantArray[-1,8]]];
JB=L8.C16; id=IdentityMatrix[16]; Z=ConstantArray[0,{16,16}]; Z32=ConstantArray[0,{32,32}];
rs[H_]:=ArrayFlatten[{{Re[H],-Im[H]},{Im[H],Re[H]}}];
pen[M_,lam_]:=Module[{Rm=ArrayFlatten[{{id,Z,-M,Z},{Z,id,Z,M},{-M,Z,id,Z},{Z,M,Z,id}}]},lam Transpose[Rm].Rm];
Om1=ArrayFlatten[{{Z,id},{-id,Z}}]; Om=ArrayFlatten[{{Om1,Z32},{Z32,Om1}}];
S0k[K_]:=ArrayFlatten[{{rs[I K],Z32},{Z32,rs[-I K]}}];
A[c_,s_,lam_]:=Om.(S0k[c L1+s L9]+pen[JB,lam]);
mr[t_,lam_]:=Max[Re[Eigenvalues[N[A[Cos[t],Sin[t],lam],30]]]];
Do[ts=ArcSin[1/(4 l)]; Print["lam ",l," theta*/pi ",N[ts/Pi,8]," maxRe(-0.002pi) ",N[mr[ts-Pi/500,l],6]," maxRe(+0.002pi) ",N[mr[ts+Pi/500,l],6]],{l,{1/2,3/4,1,3}}];
Print["lam 1/5 theta=pi/2 maxRe ",N[mr[Pi/2,1/5],6]];
cp=Factor[CharacteristicPolynomial[A[c,s,lam],x]/.c^2->1-s^2];
Print["charpoly e1 factored: ", cp];
(* mit reellen c, s (Im = 0, Re = Wert) und c^2 + s^2 = 1 vereinfacht sich der Faktor zu (x^2 + 1)^2 - 16 lam^2 s^2 *)
