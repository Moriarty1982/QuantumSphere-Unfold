(* Gegenprobe Punkt "Vorzeichen X" (Erkundung): C̄ exakt, Kommutator mit A, Startformel J'(T0). *)
S={{0, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1}, {1, 0, 1, 1, -1, -1, -1, 1, 1, -1, 1, 1, -1, -1, -1, 1}, {1, -1, 0, -1, -1, 1, -1, 1, -1, 1, 1, 1, 1, -1, 1, -1}, {1, -1, 1, 0, 1, -1, -1, -1, -1, 1, -1, 1, -1, 1, 1, 1}, {1, 1, 1, -1, 0, -1, 1, 1, -1, -1, -1, 1, 1, 1, -1, -1}, {1, 1, -1, 1, 1, 0, -1, 1, -1, -1, 1, -1, -1, 1, 1, -1}, {1, 1, 1, 1, -1, 1, 0, -1, -1, -1, -1, -1, 1, -1, 1, 1}, {1, -1, -1, 1, -1, -1, 1, 0, -1, 1, 1, -1, 1, 1, -1, 1}, {1, -1, 1, 1, 1, 1, 1, 1, 0, 1, -1, -1, -1, -1, -1, -1}, {1, 1, -1, -1, 1, 1, 1, -1, -1, 0, 1, 1, -1, -1, -1, 1}, {1, -1, -1, 1, 1, -1, 1, -1, 1, -1, 0, 1, 1, -1, 1, -1}, {1, -1, -1, -1, -1, 1, 1, 1, 1, -1, -1, 0, -1, 1, 1, 1}, {1, 1, -1, 1, -1, 1, -1, -1, 1, 1, -1, 1, 0, 1, -1, -1}, {1, 1, 1, -1, -1, -1, 1, -1, 1, 1, 1, -1, -1, 0, 1, -1}, {1, 1, -1, -1, 1, -1, -1, 1, 1, 1, -1, -1, 1, -1, 0, 1}, {1, -1, 1, -1, 1, 1, -1, -1, 1, -1, 1, -1, 1, 1, -1, 0}};
tau={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
A=S/Sqrt[15]; Cm=DiagonalMatrix[tau]/4; Cb=(Cm-A.Cm.A)/2;
Print["A^2 = -1: ",Simplify[A.A]==-IdentityMatrix[16]];
Print["60 Cbar Zeile e0: ",60 Cb[[1]]]; Print["60 Cbar Zeile e8: ",60 Cb[[9]]]; Print["60 Cbar Zeile e1: ",60 Cb[[2]]];
Print["Cbar vertauscht mit A: ",Simplify[Cb.A-A.Cb]==ConstantArray[0,{16,16}]];
lo=Flatten[Position[tau,-1]]; up=Flatten[Position[tau,1]];
Print["S[B,e8] fuer untere B: ",S[[#,9]]&/@lo];
res=Table[Module[{u1,u2,jd},u1=UnitVector[16,a];u2=c UnitVector[16,b]+(zr+I zi) UnitVector[16,9];
 jd=2 ComplexExpand[Re[Conjugate[u1].Cm.A.u1+Conjugate[u2].Cm.A.u2]];
 Simplify[jd-(-S[[b,9]] c zr/(2 Sqrt[15]))]],{a,up},{b,lo}];
Print["J'(T0) - (-S[B,8] Re(u_B* u_8)/(2 Sqrt15)) fuer alle 49 (A,B): ",Union[Flatten[res]]];
