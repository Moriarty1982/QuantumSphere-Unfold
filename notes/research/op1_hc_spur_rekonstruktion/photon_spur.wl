dil[x_] := -I (x f'[x] + f[x]/2);
Print[FullSimplify[Exp[y/2] dil[Exp[y]] + I D[Exp[y/2] f[Exp[y]],y]]];
Print[FullSimplify[-I D[Exp[I p y],y]/Exp[I p y]]];
Print[FullSimplify[Integrate[Exp[-a p],{p,0,Infinity}],a>0]];
