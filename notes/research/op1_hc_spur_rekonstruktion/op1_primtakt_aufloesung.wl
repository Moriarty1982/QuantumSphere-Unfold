Print[FullSimplify[D[Sqrt[Pi/2] Erf[a u/Sqrt[2]]/a,u]-Exp[-a^2 u^2/2],a>0]];
Print[N[Table[Integrate[Exp[-a^2 u^2/2],{u,0,1}],{a,{0,1,2,4,10}}],12]];
ys=Im[N[ZetaZero[Range[256]],30]]; xx=Last[ys];
k0=-Log[2]/(2 Pi Sqrt[2]);
Print[N[Table[{a,Total[Cos[ys Log[2]] Exp[-(a ys/xx)^2/2]]/xx,k0 Integrate[Exp[-a^2 u^2/2],{u,0,1}]},{a,{0,1,2,4}}],12]];
