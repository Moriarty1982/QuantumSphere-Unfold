ys=N[Im[ZetaZero[#]]& /@ Range[60],32];
ds=(ys-First[ys])/(ys[[2]]-First[ys]); rr=ys/First[ys];
g[x_]:=Log[1-x]+x;
w[d_,q_]:=(Exp[-q d]-Exp[q-2q d])/(1-Exp[q]);
ex[u_?NumericQ,q_?NumericQ,n_]:=Total[MapThread[w[#1,q] g[1/(u #2)^2]&,{Take[ds,n],Take[rr,n]}]];
h[u_]:=Log[3(u-1)/(u+1)]/2;
u0=186466224988906129/10^17;
Print[Table[With[{v=u/.FindRoot[ex[u,N[Log[2],28],n]==h[u],{u,18/10,19/10},WorkingPrecision->24], z=q/.FindRoot[ex[u0,q,n]==h[u0],{q,1/2,3/5},WorkingPrecision->24]},N[{n,v,z},15]],{n,{15,25,40,60}}]];
Print[N[ex[u0,N[Log[2],28],60]-h[u0],18]];
