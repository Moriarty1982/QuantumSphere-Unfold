sx={{0,1},{1,0}};sy={{0,-I},{I,0}};sz=DiagonalMatrix[{1,-1}]; id=IdentityMatrix[2];
p[a_,s_]:=(id+s a)/2;
emb=Transpose[{UnitVector[8,1],(UnitVector[8,2]+UnitVector[8,3]+UnitVector[8,5])/Sqrt[3],(UnitVector[8,4]+UnitVector[8,6]+UnitVector[8,7])/Sqrt[3],UnitVector[8,8]}];
el[a_,b_,c_]:=ConjugateTranspose[emb].KroneckerProduct[p[sx,a],p[sy,b],p[sz,c]].emb;
Print[FullSimplify[Sum[el[a,b,c],{a,{-1,1}},{b,{-1,1}},{c,{-1,1}}]-IdentityMatrix[4]]];
Print[FullSimplify[Eigenvalues[el[1,1,1]]]];
Print[FullSimplify[Eigenvalues[Sum[el[1,1,c],{c,{-1,1}}]]]];
d=(id+x sx+y sy+z sz)/2;
Print[Factor[Tr[KroneckerProduct[d,d,d].KroneckerProduct[p[sx,1],p[sy,1],p[sz,1]]]]];
