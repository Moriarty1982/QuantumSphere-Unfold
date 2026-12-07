(* H536 Gegenprobe (Wolfram MCP): Treffer 0 (Saat 536), erste Nullstelle von J, m und J nach jedem W_k, Wahl von R_m′ (größtes m unter J > 0). *)
S={{0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1},{1,0,1,1,-1,-1,-1,1,1,-1,1,1,-1,-1,-1,1},{1,-1,0,-1,-1,1,-1,1,-1,1,1,1,1,-1,1,-1},{1,-1,1,0,1,-1,-1,-1,-1,1,-1,1,-1,1,1,1},{1,1,1,-1,0,-1,1,1,-1,-1,-1,1,1,1,-1,-1},{1,1,-1,1,1,0,-1,1,-1,-1,1,-1,-1,1,1,-1},{1,1,1,1,-1,1,0,-1,-1,-1,-1,-1,1,-1,1,1},{1,-1,-1,1,-1,-1,1,0,-1,1,1,-1,1,1,-1,1},{1,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1},{1,1,-1,-1,1,1,1,-1,-1,0,1,1,-1,-1,-1,1},{1,-1,-1,1,1,-1,1,-1,1,-1,0,1,1,-1,1,-1},{1,-1,-1,-1,-1,1,1,1,1,-1,-1,0,-1,1,1,1},{1,1,-1,1,-1,1,-1,-1,1,1,-1,1,0,1,-1,-1},{1,1,1,-1,-1,-1,1,-1,1,1,1,-1,-1,0,1,-1},{1,1,-1,-1,1,-1,-1,1,1,1,-1,-1,1,-1,0,1},{1,-1,1,-1,1,1,-1,-1,1,-1,1,-1,1,1,-1,0}}; tau={0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
tgt={10,3,5,4,7,6,8,9,2,11,13,12,15,14,16};  (* Index von e_k, k = 1..15, in der Sonden-Basis (1 = e0) *)
Ws=Prepend[Table[Module[{w=IdentityMatrix[16],j=tgt[[k]]},w[[1,1]]=0;w[[j,j]]=0;w[[1,j]]=-1;w[[j,1]]=1;w],{k,1,15}],IdentityMatrix[16]];
u0=ConstantArray[0,{16,2}]; u0[[3,1]]=1; u0[[2,2]]=0.9994516413550268`30; u0[[9,2]]=-0.008259882149978411`30-0.03206541656693867`30 I;
c=DiagonalMatrix[tau]/4; m=I S/Sqrt[15]; a0=S/Sqrt[15];
y=y/.First@NDSolve[{y'[t]==-I (m+c/t^3).y[t],y[1/2]==u0},y,{t,1/2,3},WorkingPrecision->30,PrecisionGoal->14,AccuracyGoal->14,MaxSteps->Infinity];
Jf[u_]:=Re@Tr[ConjugateTranspose[u].c.u];
t1=t/.FindRoot[Jf[y[t]]==0,{t,2.48},WorkingPrecision->20]; Print["erste Nullstelle t1 = ",N[t1,10]," (Python 2.4852630)"];
z=y[t1];
mv[u_]:=Module[{j0=Jf[u],j1=Jf[a0.u],cc=Re@Tr[ConjugateTranspose[u].c.a0.u]},(j0+j1)/2-Sqrt[((j0-j1)/2)^2+cc^2]];
tab=Table[{k,N[mv[Ws[[k+1]].z],6],N[Jf[Ws[[k+1]].z],6]},{k,1,15}];
Print["k, m nach W_k, J nach W_k: ",tab];
help=Select[tab,#[[3]]>10^-12&]; Print["helfende k: ",help[[All,1]],"   R_m′ wählt k = ",help[[Ordering[help[[All,2]],-1][[1]],1]]," (Python k = 15, J 0.000870, m -0.004693)"];
