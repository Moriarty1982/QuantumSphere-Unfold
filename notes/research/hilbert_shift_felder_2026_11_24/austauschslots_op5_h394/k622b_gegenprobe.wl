(* k622b H394 Gegenprobe (Wolfram Language, exakt); Ausgabe in k622b_out.txt. Kein Dateizugriff. *)
Print["F1 S3 charpoly eps frei: ", Factor[CharacteristicPolynomial[{{0,1,1},{1,0,1},{1,1,eps}},lam]]];
Print["F1 Spektrum eps=0: ", Eigenvalues[{{0,1,1},{1,0,1},{1,1,0}}]];
Print["F1 eps=1: ", Eigenvalues[{{0,1,1},{1,0,1},{1,1,1}}]];
Print["F1 Ziel {3,-1,-1} fuer eps: ", Solve[Thread[CoefficientList[CharacteristicPolynomial[{{0,1,1},{1,0,1},{1,1,eps}},lam]-(lam-3)(lam+1)^2,lam]==0],eps]];
Print["F3 iA (1,1,1): ", Eigenvalues[{{0,-I,I},{I,0,-I},{-I,I,0}}]," Defekt: ",Total[Abs[Flatten[{{0,-I,I},{I,0,-I},{-I,I,0}}.{{0,1,0},{1,0,0},{0,0,1}}-{{0,1,0},{1,0,0},{0,0,1}}.{{0,-I,I},{I,0,-I},{-I,I,0}}]]^2]];
Do[
 Hm=Table[If[i==j,0,1],{i,n+2},{j,n+2}];
 Hz=Table[If[i==j||(i>2&&j>2),0,1],{i,n+2},{j,n+2}];
 s=Join[{1,1},ConstantArray[0,n]]/Sqrt[2]; p=Join[{0,0},ConstantArray[1,n]]/Sqrt[n];
 Print["S2 n=",n," ohne perp-perp: ",Sort[N[Eigenvalues[Hz]]]," voll: Spektrum ",Sort[Eigenvalues[Hm]],"; H_ss=",Simplify[s.Hm.s],"; chi=(s.H.p)/Sqrt2=",Simplify[s.Hm.p/Sqrt[2]],"; eps=p.H.p=",Simplify[p.Hm.p]],
 {n,{1,2,3,4,7}}];
Print["gerader Block eps=g, chi=sqrt n g: ", Solve[1+Sqrt[2 n]==3,n]];
Print["S3: C=|c><c|, c=(a,a,b): chi/g=", Simplify[(a b)/(a^2)]];
