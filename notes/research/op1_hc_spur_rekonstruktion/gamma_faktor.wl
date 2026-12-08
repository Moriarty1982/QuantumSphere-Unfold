f[t_]:=(LogGamma[1/4+I t/2]+LogGamma[1/4-I t/2])/2-LogGamma[1/4];
h[t_]:=f[t]+Log[1+4t^2];
Print[Table[FullSimplify[(D[h[t],{t,k}]/.t->0)/k!],{k,{2,4}}]];
Print[N[Table[(D[h[t],{t,k}]/.t->0)/k!,{k,{2,4}}],22]];
Print[Table[FullSimplify[(D[f[t],{t,k}]/.t->0)/k!],{k,1,4}]];
Print[N[Table[(D[f[t],{t,k}]/.t->0)/k!,{k,{2,4}}],22]];
Print[FullSimplify[PolyGamma[3,1/4]/384-HurwitzZeta[4,1/4]/64]];
