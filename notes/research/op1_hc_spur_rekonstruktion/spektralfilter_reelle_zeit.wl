ys=N[Im[ZetaZero[#]]& /@ Range[100],30]; rr=ys/First[ys]; ds=(ys-First[ys])/(ys[[2]]-First[ys]);
g[x_]:=Log[1-x]+x; w[d_]:=Cos[Pi d/2];
ex[u_?NumericQ,n_]:=Total[MapThread[w[#1] g[1/(u #2)^2]&,{Take[ds,n],Take[rr,n]}]];
h[u_]:=Log[3(u-1)/(u+1)]/2;
u0=186466224988906129/10^17;
Print[FullSimplify[{w[0],w[1]}]];
Print[Table[With[{v=u/.FindRoot[ex[u,n]==h[u],{u,18/10,19/10},WorkingPrecision->22]},N[{n,v,ex[u0,n]-h[u0]},14]],{n,{15,25,40,60,100}}]];
Print[N[Map[w,Take[ds,8]],10]];
