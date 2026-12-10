mat={{a,b,c},{1,0,0},{0,1,0}};
Print[CharacteristicPolynomial[mat,l]];
v={l^2,l,1};
diag=DiagonalMatrix[v];
Print[FullSimplify[(Inverse[diag].mat.diag)/l]];
g=18646997646093725635278574167571967/10^34;
q=Table[g^-k,{k,3}]; d=1-Total[q];
Print[N[{q,d,1/Total[q]-1,d/q,d/(q[[1]]-q[[3]])},16]];
Print[Factor[CharacteristicPolynomial[mat,l]/.c->1-a-b]];
