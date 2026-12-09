x[p_]:=2p/(1+p); y[p_]:=Sqrt[3p(1-p)]/(1+p);
t={{1/x[p],y[p]/x[p],0,0},{y[p]/x[p],1/x[p],0,0},{0,0,1,0},{0,0,0,-1}};
m=DiagonalMatrix[{1,-1,-1,-1}].t;
Print[ToString[FullSimplify[Diagonal[m.m],0<p<1],InputForm]];
Print[Factor[D[y[p]^2,p]]];
Print[Factor[(1+p)^2 (y[p]^2-(1-((1-p)/(1+p))^2))]];
Print[N[Table[{k,1/Sqrt[1-y[k]^2],Sqrt[1-y[k]^2]/x[k]},{k,{1/3,3018465583346331/10^16}}],16]];
