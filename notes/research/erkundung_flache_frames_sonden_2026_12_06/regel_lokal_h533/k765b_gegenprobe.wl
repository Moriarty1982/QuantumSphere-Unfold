(* H533 Gegenprobe (Wolfram MCP): Treffer 0 (Saat 533), Regel R1 (schwerste untere Sonde in den Kern) an zwei Takten und t0. *)
S={{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}}; tau={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
tgt={10,3,5,4,7,6,8,9,2,11,13,12,15,14,16};  (* Index von e_k, k = 1..15, in der Sonden-Basis (1 = e0) *)
Ws=Prepend[Table[Module[{w=IdentityMatrix[16],j=tgt[[k]]},w[[1,1]]=0;w[[j,j]]=0;w[[1,j]]=-1;w[[j,1]]=1;w],{k,1,15}],IdentityMatrix[16]];
u0=ConstantArray[0,{16,2}]; u0[[3,1]]=1; u0[[2,2]]=0.9983343568440841`30; u0[[9,2]]=-0.023558659167927598`30-0.0526640439286457`30 I;
c=DiagonalMatrix[tau]/4; m=I S/Sqrt[15]; t1=1/2+Pi/2; t2=1/2+Pi;
sol[ui_,ta_,tb_]:=Module[{y},y/.First@NDSolve[{y'[t]==-I (m+c/t^3).y[t],y[ta]==ui},y,{t,ta,tb},WorkingPrecision->30,PrecisionGoal->14,AccuracyGoal->14,MaxSteps->Infinity]];
Jf[y_][t_]:=Re@Tr[ConjugateTranspose[y[t]].c.y[t]];
r1[u_]:=Module[{w=Total[Abs[u]^2,{2}],ks=Range[9,15]},ks[[Ordering[Table[w[[tgt[[k]]]],{k,ks}],-1][[1]]]]];
y1=sol[u0,1/2,t1]; ua=y1[t1]; k1=r1[ua]; Print["R1 am ersten Takt: W",k1," (Python W12)"];
y2=sol[Ws[[k1+1]].ua,t1,t2]; Print["J > 0 bis zum zweiten Takt: ",Min[Table[Jf[y2][s],{s,N[t1,30],N[t2,30],1/200}]]>0];
ub=y2[t2]; k2=r1[ub]; Print["R1 am zweiten Takt: W",k2," (Python W9)"];
y3=sol[Ws[[k2+1]].ub,t2,1/2+3 Pi/2]; z=FindRoot[Jf[y3][t]==0,{t,4.8},WorkingPrecision->20];
Print["t0 = ",N[t/.z,10]," (Python 4.803399)"];
