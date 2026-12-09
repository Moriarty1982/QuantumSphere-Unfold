z=Im[N[ZetaZero[Range[256]],30]];
u=233/125;
q=z/u;
Print[N[{Last[z],Last[q],Total[Cos[z Log[2]]]/Last[z],Total[Cos[q Log[2]]]/Last[q],Total[Cos[q u Log[2]]]/Last[q],-u Log[2]/(2 Pi Sqrt[2])},14]];
Print[FullSimplify[Cos[(t/u0) u0 w]-Cos[t w],u0>0]];
Print[{Numerator[1/u],Denominator[1/u]}];
