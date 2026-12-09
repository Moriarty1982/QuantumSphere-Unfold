z[a_,theta_]:={{Cosh[a],Sinh[a],0,0},{Sinh[a],Cosh[a],0,0},{0,0,1,0},{0,0,0,1}}.Transpose[{{0,Cos[theta],Sin[theta],0},{0,0,0,1}}];
m=DiagonalMatrix[{1,-1,-1,-1}];
Print[FullSimplify[Det[Transpose[z[a,t]].m.z[a,t]],Element[{a,t},Reals]]];
w=Rest[z[a,t]];
Print[FullSimplify[Det[Transpose[w].w]-(1+Sinh[a]^2 Cos[t]^2),Element[{a,t},Reals]]];
ck[k_]:=Sqrt[k(k+2)/3];
g=18646997646093725635278574167571967/10^34;
Print[N[{ck[2]Sqrt[(1+g)/2],ck[3],g ck[2],ck[5]},16]];
Print[Table[N[{n,x/.FindRoot[Sum[2^(1-x ck[k]),{k,1,n}]==1,{x,17/10},WorkingPrecision->24]},16],{n,{1,2,4,160}}]];
