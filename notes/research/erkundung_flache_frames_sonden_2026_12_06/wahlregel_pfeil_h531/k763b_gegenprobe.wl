(* H531 Gegenprobe (Wolfram MCP): Treffer 0 (Saat 531), Wahlregel am ersten Takt und t0 nach den Wahlen W2, W9. *)
S={{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}}; tau={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
tgt={10,3,5,4,7,6,8,9,2,11,13,12,15,14,16};  (* Index von e_k, k = 1..15, in der Sonden-Basis (1 = e0) *)
Ws=Prepend[Table[Module[{w=IdentityMatrix[16],j=tgt[[k]]},w[[1,1]]=0;w[[j,j]]=0;w[[1,j]]=-1;w[[j,1]]=1;w],{k,1,15}],IdentityMatrix[16]];
u0=ConstantArray[0,{16,2}]; u0[[3,1]]=1; u0[[2,2]]=0.9934802042691306`30; u0[[9,2]]=-0.0666789233656574`30-0.0924716437842611`30 I;
c=DiagonalMatrix[tau]/4; m=I S/Sqrt[15]; t1=1/2+Pi/2; t2=1/2+Pi;
sol[ui_,ta_,tb_]:=Module[{y},y/.First@NDSolve[{y'[t]==-I (m+c/t^3).y[t],y[ta]==ui},y,{t,ta,tb},WorkingPrecision->30,PrecisionGoal->14,AccuracyGoal->14,MaxSteps->Infinity]];
Jf[y_][t_]:=Re@Tr[ConjugateTranspose[y[t]].c.y[t]];
y1=sol[u0,1/2,t1]; ua=y1[t1];
Jend=Table[Module[{yy=sol[Ws[[k]].ua,t1,t2]},If[Min[Table[Jf[yy][s],{s,N[t1,30],N[t2,30],1/200}]]>0,Jf[yy][t2],-1]],{k,1,16}];
Print["J am zweiten Takt je Option (0, W1..W15; -1 = Nullstelle): ",N[Jend,6]];
Print["beste Option am ersten Takt: ",{"0","W1","W2","W3","W4","W5","W6","W7","W8","W9","W10","W11","W12","W13","W14","W15"}[[Ordering[Jend,-1][[1]]]]," (Python W2)"];
y2=sol[Ws[[3]].ua,t1,t2]; ub=y2[t2]; y3=sol[Ws[[10]].ub,t2,6];
z=FindRoot[Jf[y3][t]==0,{t,4.5},WorkingPrecision->20];
Print["mit W2 dann W9: t0 = ",N[t/.z,10]," (Python 4.582609)"];
