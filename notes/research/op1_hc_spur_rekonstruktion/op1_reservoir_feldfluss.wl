x[p_]:=2p/(1+p);
y[p_]:=Sqrt[3p(1-p)]/(1+p);
f[p_]:=(1+y[p]/Sqrt[1-x[p]^2])/2;
Print[FullSimplify[{1-x[p]^2-y[p]^2,y[p]^2/(1-x[p]^2),f[p]},0<p<1]];
g=18646997646093725635278574167571967/10^34;
Print[Table[N[{p,x[p],y[p],Sqrt[1-x[p]^2],f[p],1/x[p]},16],{p,{1/3,(g-1)/(g+1)}}]];
Print[FullSimplify[Sqrt[1-x[p]^2](2f[p]-1)-y[p],0<p<1]];
