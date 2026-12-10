rho[x_] := Log[x/(2 Pi)]/(2 Pi);
Print[FullSimplify[D[(mu y/(2 Pi)) (Log[mu y/(2 Pi)]-1),y], mu>0 && y>0]];
Print[FullSimplify[(p/mu) (mu tau)-p tau, mu>0]];
Print[FullSimplify[(mu y)/(mu^n)-y/mu^(n-1), mu>0]];
Print[FullSimplify[Integrate[r^3,{r,0,R/mu}]/Integrate[r^3,{r,0,R}], mu>0 && R>0]];
