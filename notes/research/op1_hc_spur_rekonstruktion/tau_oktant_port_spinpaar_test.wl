bits=Tuples[{0,1},2];
s=Table[Boole[a==Reverse[b]],{a,bits},{b,bits}]; id=IdentityMatrix[4];
d=id-2 s; ps=(id-s)/2;
rho[z_]:=DiagonalMatrix[{1+z,1-z}]/2;
cp=KroneckerProduct[rho[z],rho[q]];
Print[FullSimplify[{Tr[cp.s],Tr[cp.ps],Tr[cp.d]}]];
Print[Table[Tr[KroneckerProduct[rho[k],rho[k]].d],{k,{0,1}}]];
