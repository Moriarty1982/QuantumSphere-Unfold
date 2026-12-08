ys=N[Im[ZetaZero[#]]& /@ Range[25],35];
y=First[ys]; ratios=ys/y;
g[x_]:=Log[1-x]+x;
corr[u_?NumericQ,t_]:=Total[Map[Exp[-t(#-1)] g[1/(u #)^2]&,ratios]];
h[u_]:=Log[3(u-1)/(u+1)]/2;
Print[N[{y,ys[[2]],ratios[[2]]-1},16]];
Print[Table[With[{v=u/.FindRoot[corr[u,t]==h[u],{u,17/10,19/10},WorkingPrecision->24]},N[{t,v,corr[v,t]-g[1/v^2]},15]],{t,{0,1,2,4,8}}]];
Print[N[Table[Exp[-t(ratios[[2]]-1)],{t,{1,2,4,8}}],12]];
