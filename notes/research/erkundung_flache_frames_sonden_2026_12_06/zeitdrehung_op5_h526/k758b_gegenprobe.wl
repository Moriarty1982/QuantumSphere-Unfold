(* H526, Gegenprobe: exp(pi X_11) exakt, (S/Sqrt15 + X)^2 != -1, ein Treffer (k = 11, omega = 1) numerisch; S und tau im Sonden-Raum aus k743 (Zeitmatrix aus linken Kanten) *)
S={{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}};
Xs=ConstantArray[0,{16,16}];Xs[[1,13]]=-1;Xs[[13,1]]=1;  (* e0 -> e11; e11 ist Sonde 12 (0-basiert) *)
tau={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
Cm=DiagonalMatrix[tau]/4; A=S/Sqrt[15]+Xs; M=I A;
Print["X antisymmetrisch: ",Xs==-Transpose[Xs],"; MatrixExp[Pi X] diag: ",Diagonal[MatrixExp[Pi Xs]]];
Print["(S/Sqrt15+X)^2 == -1: ",Simplify[A.A]==-IdentityMatrix[16]];
th=0.12745813274522302; ph=3.887759315530031;   (* Ziehung (A, B) = (2, 1) 0-basiert, e8-Kern-Sonde = 8 *)
u0=ConstantArray[0,{16,2}]; u0[[3,1]]=1; u0[[2,2]]=Cos[th]; u0[[9,2]]=Exp[I ph] Sin[th];
Jf[u_]:=Re[Tr[ConjugateTranspose[u].Cm.u]];
sol=NDSolve[{U'[t]==-I (N[M]+N[Cm]/t^3).U[t],U[1/2]==N[u0],WhenEvent[Jf[U[t]]<0,{"t0"->t,"StopIntegration"}]},U,{t,1/2,8},WorkingPrecision->MachinePrecision,PrecisionGoal->10,AccuracyGoal->12,Method->"ExplicitRungeKutta"];
Print["t0 (k = 11, omega = 1, Python 1.92965): ",U["Domain"]/.sol];
