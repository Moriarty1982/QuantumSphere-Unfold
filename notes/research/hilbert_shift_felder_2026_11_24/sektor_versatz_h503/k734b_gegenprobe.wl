(* k734b (H503): unabhaengige Wolfram-Gegenprobe zu K1 (S<->T, Casimir) und K2 (Reste der Neutrino-Setzungen als Funktion von chi).
   Ausgefuehrt ueber den Wolfram-Evaluator in drei Teilen (A: K1-Loesungen, B: Casimir und K2 numerisch, C: K2 symbolisch); die Ausgabe steht von Hand uebertragen in k734b_out.txt.
   Eigenbasis (m=0,+,-); A = a|+><0| + b|0><-| + c|-><+|; L(e1) = (A+A^+)/2, L(e2) = (A-A^+)/(2 i). *)
(* ---- Teil A ---- *)
Aex[a_,b_,c_]:=Module[{M=ConstantArray[0,{3,3}]},M[[2,1]]=a;M[[1,3]]=b;M[[3,2]]=c;M];
AS=Aex[2,2,0];AT=Aex[2,-2,0];AC=Aex[0,0,2 Sqrt[2] I];
Lop[A_]:={(A+ConjugateTranspose[A])/2,(A-ConjugateTranspose[A])/(2 I)};
Uex=DiagonalMatrix[{0,1,-1}];
vars={x,y,j00,j01,j10,j11};
Dx=DiagonalMatrix[{x+I y,1,1}];Dxh=DiagonalMatrix[{x-I y,1,1}];
Jm={{j00,j01},{j10,j11}};
sol[Z_]:=Module[{eqs,Lf=Lop[AS],Lt=Lop[Z]},
 eqs=Flatten[Table[Flatten[Dx.Lf[[j]].Dxh-Sum[Jm[[k,j]]Lt[[k]],{k,2}]],{j,2}]];
 eqs=Join[{x^2+y^2==1},Thread[ComplexExpand[Re[eqs],vars]==0],Thread[ComplexExpand[Im[eqs],vars]==0]];
 Solve[eqs,vars,Reals]];
Print["K1 Ziel T: ",sol[AT]];Print["K1 Ziel S: ",sol[AS]];Print["K1 Ziel C: ",sol[AC]];
(* ---- Teil B ---- *)
com[P_,Q_]:=P.Q-Q.P;
cas[A_]:=Module[{L1,L2,f,s1,k2,Jx,Jy,Jz},{L1,L2}=Lop[A];
 f=Simplify[Tr[Uex.(I com[L1,L2])]/Tr[Uex.Uex]];s1=Simplify[Tr[L2.(I com[Uex,L1])]/Tr[L2.L2]];k2=f s1;
 Jx=L1/Sqrt[k2];Jy=L2/Sqrt[k2];Jz=-f Uex/k2;
 {f,s1,k2,Simplify[Jx.Jx+Jy.Jy+Jz.Jz],Simplify[com[Jx,Jy]-I Jz]==ConstantArray[0,{3,3}]}];
Do[r=cas[p[[2]]];Print["Casimir ",p[[1]],": (f,s1,k2,Cas,[Jx,Jy]=iJz) = ",r," Eigenwerte ",Eigenvalues[r[[4]]]];
 {L1,L2}=Lop[p[[2]]];cm=com[L1,L2];Print["||[L1,L2]||_F^2 = ",Simplify[Tr[ConjugateTranspose[cm].cm]]],{p,{{"S",AS},{"T",AT},{"C",AC}}}];
phi=0.0395773407;dl=Pi/6-phi;lam=Sort[Table[1+Sqrt[2]Cos[dl+2 Pi k/3],{k,0,2}],Abs[#1]<Abs[#2]&];
cc=lam[[1]]-1;bb=Sqrt[((lam[[2]]-lam[[3]])^2-cc^2)/8];
w0={1,-1,1}/Sqrt[3];P0=Outer[Times,w0,w0];
Nh={{1,b,c},{b,1,-b},{c,-b,1}};
z=Cos[chi]+I Sin[chi];zc=Cos[chi]-I Sin[chi];
D1=IdentityMatrix[3]+(z-1)P0;D1h=IdentityMatrix[3]+(zc-1)P0;
Np=Simplify[ComplexExpand[D1h.Nh.D1]];
Print["b = ",bb,", c = ",cc];
Nn=Nh/.{b->bb,c->cc};
Print["Eigenwerte N: ",N[Sort[Eigenvalues[Nn]]]," Brannen: ",N[Sort[lam]]];
Print["N (1,0,1) = ",N[Nn.{1,0,1}]];
Print["Diagonale N^' bei chi=Pi: ",N[Diagonal[Np/.{chi->Pi}/.{b->bb,c->cc}]]];
Print["max Differenz der Diagonale bei chi=30,90,180 Grad: ",Table[N[Max[Abs[Differences[Diagonal[Np/.{chi->t Degree}/.{b->bb,c->cc}]]]]],{t,{30,90,180}}]];
(* ---- Teil C ---- *)
ImNp=Simplify[ComplexExpand[Im[Np]]];
Print["Im N^' = ",ImNp//MatrixForm];
Print["||Im N^'||_F^2 - 4 (3 b^2 + c^2)/9 sin^2 chi = ",Simplify[Total[Flatten[ImNp^2]]-4 (3 b^2+c^2)/9 Sin[chi]^2]];
Print["N w0*Sqrt3 = ",Nh.{1,-1,1}];
Print["TM1: 1-|<nu1|D^+ nu1>|^2 - 8/9 sin^2(chi/2) = ",Simplify[1-Abs[2+Exp[I chi]]^2/9-8/9 Sin[chi/2]^2,Element[chi,Reals]]];
Print["Re(N^'_00 - N^'_11) = ",Simplify[Re[Np[[1,1]]-Np[[2,2]]]]];
