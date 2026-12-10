r=DiagonalMatrix[{1,0}]; p=IdentityMatrix[2]/2;
Print[Tr[(r-p).{{a,b},{c,d}}]];
Print[Tr[(r-p).IdentityMatrix[2]]];
pow[m_,k_]:=Nest[KroneckerProduct[#,m]&,m,k-1];
Print[Table[With[{v=Diagonal[pow[r,k]-pow[p,k]]}, {k,First[v],Last[v],First[v]+Last[v]}],{k,1,6}]];
Print[FullSimplify[(1-2^(1-k))-(1-2^(-k)-2^(-k))]];
