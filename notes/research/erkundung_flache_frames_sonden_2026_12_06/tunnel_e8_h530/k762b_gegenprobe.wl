(* H530 Gegenprobe (Wolfram MCP): Treffer 0 aus k762, alle gewoehnlichen Wege gesperrt, Optionen (kein Takt, W8), Takt bei 1/2+Pi/2. Index 1 = e0, 9 = e8. *)
S={{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}};
tau={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1}; W8=IdentityMatrix[16]; W8[[1,1]]=0; W8[[9,9]]=0; W8[[1,9]]=-1; W8[[9,1]]=1;
u0=ConstantArray[0,{16,2}]; u0[[3,1]]=1; u0[[2,2]]=0.9918882028590117`30; u0[[9,2]]=-0.0933388492161269`30-0.0862881930285316`30 I;
c=DiagonalMatrix[tau]/4; m=I S/Sqrt[15]; t1=1/2+Pi/2; t2=1/2+Pi;
sol[ui_,ta_,tb_]:=Module[{y},y/.First@NDSolve[{y'[t]==-I (m+c/t^3).y[t],y[ta]==ui},y,{t,ta,tb},WorkingPrecision->30,PrecisionGoal->14,AccuracyGoal->14,MaxSteps->Infinity]];
Jf[y_][t_]:=Re@Tr[ConjugateTranspose[y[t]].c.y[t]];
y1=sol[u0,1/2,t1]; ua=y1[t1];
yI=sol[ua,t1,t2]; yW=sol[W8.ua,t1,t2];
zI=FindRoot[Jf[yI][t]==0,{t,2.4},WorkingPrecision->20]; zW=FindRoot[Jf[yW][t]==0,{t,3.3},WorkingPrecision->20];
Print["W8 orthogonal: ",W8.Transpose[W8]==IdentityMatrix[16]];
Print["J(t1): ",N[Jf[y1][t1],12],"; J nach W8-Takt: ",N[Re@Tr[ConjugateTranspose[W8.ua].c.(W8.ua)],12]];
Print["ohne Takt t0 = ",N[t/.zI,10],"; mit W8 t0 = ",N[t/.zW,10]," (Python 3.335981)"];
Print["min J mit W8 auf [t1, 3.2]: ",N[Min[Table[Jf[yW][s],{s,t1,32/10,1/100}]],8]];
