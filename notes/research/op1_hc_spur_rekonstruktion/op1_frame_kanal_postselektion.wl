f[z_]:=(a z+c)/(1+d z);
sol=FullSimplify[First[Solve[{f[1]==b,f[b]==0,f[0]==-b},{a,c,d}]],1/2<=b<=3/5];
Print[sol]; Print[Factor[(f[-1]+1)/.sol]];
k=DiagonalMatrix[{Sqrt[(1-b)/(1+b)],1}];
r=DiagonalMatrix[{1+z,1-z}]/2;
v=FullSimplify[Tr[DiagonalMatrix[{1,-1}].k.r.k]/Tr[k.r.k],1/2<=b<=3/5&&-1<=z<=1];
Print[v]; Print[FullSimplify[v/.z->#,1/2<=b<=3/5]& /@ {1,b,0}];
