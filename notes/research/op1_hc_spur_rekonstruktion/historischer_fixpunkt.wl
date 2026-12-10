r[x_,n_]:=Exp[-Im[ZetaZero[1]]/(4 Pi x^n)]/Sqrt[3]-Sqrt[(x-1)/(x+1)];
Print[Table[{n, x/.FindRoot[r[x,n]==0,{x,19/10},WorkingPrecision->35]}, {n,{2,5}}]];
Print[Table[{x,N[r[x,5],12]},{x,{101/100,11/10,6/5,3/2,19/10,3}}]];
