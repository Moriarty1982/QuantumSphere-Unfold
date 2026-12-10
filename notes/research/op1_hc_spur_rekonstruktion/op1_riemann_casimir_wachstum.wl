ck[k_]:=Sqrt[k(k+2)/3];
Print[Table[N[{k,Im[ZetaZero[k]],ck[k],Im[ZetaZero[k]]/ck[k]},14],{k,{10,100,1000,10000}}]];
Print[FullSimplify[Sqrt[Limit[(1+2/k)/3,k->Infinity]]]];
