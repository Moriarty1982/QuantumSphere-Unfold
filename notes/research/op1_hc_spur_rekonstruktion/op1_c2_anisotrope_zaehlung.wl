ck[k_,r_]:=Sqrt[k(r k+2)/(r+2)];
z[g_?NumericQ,r_?NumericQ]:=Sum[2^(1-g ck[k,r]),{k,1,160}];
rt[r_]:=g/.FindRoot[z[g,r]==1,{g,19/10},WorkingPrecision->24];
gh=18636622498890612923572383628970029/10^34;
Print[FullSimplify[D[k(r k+2)/(r+2),r]]];
Print[N[Table[{r,rt[r]},{r,{1/2,1,2}}],16]];
Print[N[r/.FindRoot[z[gh,r]==1,{r,1},WorkingPrecision->22],16]];
Print[N[Log[3]/Log[2],16]];
