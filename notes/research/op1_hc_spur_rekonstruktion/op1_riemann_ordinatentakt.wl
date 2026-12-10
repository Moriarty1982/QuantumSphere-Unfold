z=Im[N[ZetaZero[Range[256]],30]];
Print[N[Table[{p,Count[z,x_/;FractionalPart[x Log[p]/(2 Pi)]<1/2],Total[Cos[z Log[p]]]/Last[z],If[PrimeQ[p],-Log[p]/(2 Pi Sqrt[p]),0]},{p,{2,6,7}}],12]];
Print[Table[Integrate[Cos[2 Pi u] Cos[2 Pi k u],{u,0,1}],{k,1,6}]];
