w=-1/2+I Sqrt[3]/2;
u={{0,0,1},{1,0,0},{0,1,0}}; z=DiagonalMatrix[{1,w,w^2}];
f=Table[w^(j k),{j,0,2},{k,0,2}]/Sqrt[3]; d=ConjugateTranspose;
p[m_]:=KroneckerProduct[m,d[m]]+KroneckerProduct[d[m],m];
ff=KroneckerProduct[f,f]; x=p[u]; y=p[z];
zero[m_]:=Union[Flatten[FullSimplify[m]]];
Print[{zero[p[w u]-x],zero[p[d[u]]-x],zero[p[w z]-y],zero[p[d[z]]-y]}];
Print[{zero[ff.x.d[ff]-y],zero[ff.y.d[ff]-x]}];
Print[FullSimplify[Total[Flatten[Table[If[Mod[a+b+c,3]==0,Abs[f[[a+1,1]] f[[b+1,1]] f[[c+1,1]]]^2,0],{a,0,2},{b,0,2},{c,0,2}]]]]];
