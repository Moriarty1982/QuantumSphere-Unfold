fp[t_] := Log[Abs[(1+4t^2) Gamma[1/4+I t/2] Zeta[1/2+I t]/(Gamma[1/4] Zeta[1/2])]];
fd[t_] := 8 t/(1+4t^2) + Re[I PolyGamma[0,1/4+I t/2]/2 + I Zeta'[1/2+I t]/Zeta[1/2+I t]];
a = 4-PolyGamma[1,1/4]/8-(Zeta''[1/2]/Zeta[1/2]-(Zeta'[1/2]/Zeta[1/2])^2)/2;
k0[t_] := fp[t]-a t^2;
k1[t_] := t fd[t]/2-fp[t];
y=Im[ZetaZero[1]]; u0=186466224988906129/10^17;
res[u_?NumericQ,k_] := k[y/u]-Log[3(u-1)/(u+1)]/2;
Print[N[{k0[y/u0], k1[y/u0], -y/(4Pi u0^5)},24]];
Print[Table[Table[u/.FindRoot[res[u,k]==0,{u,pair[[1]],pair[[2]]},WorkingPrecision->30],{pair,{{11/10,3/2},{8/5,19/10}}}],{k,{k0,k1}}]];
Print[N[Table[res[u,k],{k,{k0,k1}},{u,{101/100,6/5,7/5,3/2,17/10,19/10,21/10}}],10]];

fp[t_] := Log[Abs[(1+4t^2) Gamma[1/4+I t/2] Zeta[1/2+I t]/(Gamma[1/4] Zeta[1/2])]];
fd[t_] := 8 t/(1+4t^2) + Re[I PolyGamma[0,1/4+I t/2]/2 + I Zeta'[1/2+I t]/Zeta[1/2+I t]];
a = 4-PolyGamma[1,1/4]/8-(Zeta''[1/2]/Zeta[1/2]-(Zeta'[1/2]/Zeta[1/2])^2)/2;
k0[t_] := fp[t]-a t^2;
k1[t_] := t fd[t]/2-fp[t];
y=Im[ZetaZero[1]]; u0=186466224988906129/10^17;
res[u_?NumericQ,k_] := k[y/u]-Log[3(u-1)/(u+1)]/2;
Print[N[{k0[y/u0], k1[y/u0], -y/(4Pi u0^5)},24]];

Print[Table[{u,N[res[u,k0],18]},{u,{117/100,119/100,176/100,177/100}}]];
Print[MaximalBy[Table[{u,N[res[u,k1],14]},{u,11/10,3,1/100}],Last]];
