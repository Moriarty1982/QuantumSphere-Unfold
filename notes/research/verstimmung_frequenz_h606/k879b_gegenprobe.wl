(* H606 k879b: Wolfram-Gegenprobe. Lauf am 15.12.2026 ueber den Wolfram-MCP-Kernel (WolframLanguageEvaluator); Ausgabe in k879b_out.txt von Hand uebernommen. *)
cj[x_]:=Prepend[-Rest[x],First[x]];
mul[x_,y_]:=If[Length[x]==1,x y,Module[{h=Length[x]/2,a,b,c,d},a=x[[;;h]];b=x[[h+1;;]];c=y[[;;h]];d=y[[h+1;;]];Join[mul[a,c]-mul[cj[d],b],mul[d,a]+mul[b,cj[c]]]]];
E16=IdentityMatrix[16]; Lm[i_]:=Transpose[Table[mul[E16[[i+1]],E16[[k]]],{k,16}]];
L8=Lm[8]; L1=Lm[1]; L9=Lm[9]; R8=Transpose[Table[mul[E16[[k]],E16[[9]]],{k,16}]];
C16=DiagonalMatrix[Join[ConstantArray[1,8],ConstantArray[-1,8]]];
JB=L8.C16; G=-L8/2-R8; id=IdentityMatrix[16]; Z=ConstantArray[0,{16,16}]; Z32=ConstantArray[0,{32,32}];
rs[H_]:=ArrayFlatten[{{Re[H],-Im[H]},{Im[H],Re[H]}}];
Rm[M_]:=ArrayFlatten[{{id,Z,-M,Z},{Z,id,Z,M},{-M,Z,id,Z},{Z,M,Z,id}}];
pen[M_,lam_]:=lam Transpose[Rm[M]].Rm[M];
Om1=ArrayFlatten[{{Z,id},{-id,Z}}]; Om=ArrayFlatten[{{Om1,Z32},{Z32,Om1}}];
S0k[K_]:=ArrayFlatten[{{rs[I K],Z32},{Z32,rs[-I K]}}];
S0t[t_]:=S0k[Cos[t] L1+Sin[t] L9];
(* W1: S0 + 2 lam 1 *)
Print["W1 Eigenwerte S0+2lam*1 (theta=1/3, lam=1/2): ",Union[Eigenvalues[S0t[1/3]+IdentityMatrix[64]]//FullSimplify]];
(* W2: Jordan am Rand lam=1/2, theta=pi/6 *)
Ae=Om.(S0t[Pi/6]+pen[JB,1/2]);
Print["W2 dim Kern A: ",Length[NullSpace[Ae]],", dim Kern A^2: ",Length[NullSpace[Ae.Ae]],", Charpoly-Faktor x^k: ",Exponent[CharacteristicPolynomial[Ae,x],x,Min]];
(* W3: kleinster Eigenwert der Hesse-Form bei theta=0 gegen 2lam - Sqrt[4lam^2+1] *)
Print["W3 min Eigenwert S0+pen, theta=0: ",Table[{l,Min[Eigenvalues[N[S0t[0]+pen[JB,l],30]]],N[2l-Sqrt[4l^2+1],30]},{l,{1/2,2,10}}]];
(* W4: |G|-gewichtete Strafe, Rand auf e1 *)
aG=MatrixPower[Transpose[G].G,1/2]; penW=Transpose[Rm[JB]].KroneckerProduct[IdentityMatrix[4],aG].Rm[JB];
mr[t_]:=Max[Re[Eigenvalues[N[Om.(S0t[t]+penW),30]]]];
ts=ArcSin[1/(2 Sqrt[3])];
Print["W4 |G|-Strafe: theta*/pi = ",N[ts/Pi,10],", maxRe(-0.002pi) ",N[mr[ts-Pi/500],6],", maxRe(+0.002pi) ",N[mr[ts+Pi/500],6]];
