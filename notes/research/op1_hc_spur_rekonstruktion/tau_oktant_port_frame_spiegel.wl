u[a_]:={{Cos[a],-Sin[a]},{Sin[a],Cos[a]}};
jb=DiagonalMatrix[{1,-1}];
Print[FullSimplify[jb.u[a].jb-u[-a]]];
g0=18646997646093725635278574167571967/10^34;
gh=18636622498890612923572383628970029/10^34;
g[a_,n_]:=2/(1+Cos[2 a]^(2 n));
Print[N[{g[Pi/6,2],g[ArcTan[Sqrt[(g0-1)/(g0+1)]],2],g[ArcTan[Sqrt[(gh-1)/(gh+1)]],2],ArcCos[(2/gh-1)^(1/4)]/(2 Degree)},16]];
Print[Factor[x^4-2x^3+1]];
Print[N[x/.FindRoot[x^3-x^2-x-1==0,{x,1.8},WorkingPrecision->24],16]];
