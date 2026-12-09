sx={{0,1},{1,0}};sy={{0,-I},{I,0}};sz=DiagonalMatrix[{1,-1}]; id=IdentityMatrix[2];
p=(id+sx)/2; q=(id+sy)/2;
Print[FullSimplify[p.q-q.p]];
Print[FullSimplify[Eigenvalues[(id+e(sx+sy))/4],e>=0]];
p0=698363852741675/10^15; cf=-999461228026812/10^17;
Print[N[{1/2+(p0-1/2)/Sqrt[2],-(p0-1/2)^2,p0^2+cf,p0-1/4,(p0-1/2)/Sqrt[2]},15]];
