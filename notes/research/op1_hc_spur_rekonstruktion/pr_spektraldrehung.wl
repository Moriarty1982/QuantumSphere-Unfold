ys=N[Im[ZetaZero[#]]& /@ Range[100],30]; rr=ys/First[ys];
g[x_]:=Log[1-x]+x; ww[x_]:=Sin[Pi x/ys[[2]]]/Sin[Pi First[ys]/ys[[2]]];
ex[u_?NumericQ,n_]:=Total[MapThread[ww[#1] g[1/(u #2)^2]&,{Take[ys,n],Take[rr,n]}]];
h[u_]:=Log[3(u-1)/(u+1)]/2;
u0=186466224988906129/10^17;
Print[N[ww /@ Take[ys,8],12]];
Print[Table[With[{v=u/.FindRoot[ex[u,n]==h[u],{u,18/10,19/10},WorkingPrecision->22]},N[{n,v,ex[u0,n]-h[u0]},14]],{n,{15,25,40,60,100}}]];
sy={{0,-I},{I,0}}; sx={{0,1},{1,0}}; dr=DiagonalMatrix[{1,-1}]/2;
Print[FullSimplify[Tr[dr.MatrixExp[I x t sy/2].sx.MatrixExp[-I x t sy/2]],Element[{x,t},Reals]]];
