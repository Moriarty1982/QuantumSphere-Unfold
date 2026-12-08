f[t_] := Log[Abs[(1+4t^2) Gamma[1/4+I t/2] Zeta[1/2+I t]/(Gamma[1/4] Zeta[1/2])]];
k[t_,r_] := (f[t]-f[r t]/r^2)/(1-r^2);
y=Im[ZetaZero[1]];
res[u_?NumericQ,r_] := k[y/u,r]-Log[3(u-1)/(u+1)]/2;
Print[Table[{r,u/.FindRoot[res[u,r]==0,{u,17/10,19/10},WorkingPrecision->35]},{r,{1/3,1/2,2/3}}]];
Print[Table[{u,N[res[u,1/2],16]},{u,{6/5,3/2,17/10,9/5,37/20,19/10,2}}]];
Print[Table[{r,N[res[186466224988906129/10^17,r],16]},{r,{1/3,1/2,2/3}}]];
Print[Table[{r,u/.FindRoot[res[u,r]==0,{u,6/5,3/2},WorkingPrecision->35]},{r,{1/3,1/2,2/3}}]];
