z[s_]:=Zeta[s];
a=1/2;
b=-(Zeta''[a]/Zeta[a]-(Zeta'[a]/Zeta[a])^2)/2;
g=4-PolyGamma[1,1/4]/8;
Print[N[{g,b,g+b},35]];
f[t_]:=Log[Abs[(1+4 t^2) Gamma[1/4+I t/2] Zeta[1/2+I t]/(Gamma[1/4] Zeta[1/2])]];
Print[Table[{k,N[(16 f[10^-k/2]-f[10^-k])/(3 10^(-2 k)),28]},{k,{3,5,7}}]];
