gh=18636622498890612923572383628970029/10^34;
y=Im[N[ZetaZero[1],40]];
paths[n_]:=Select[Tuples[{-1,0,1},n+1],And@@Thread[Abs[Differences[#]]==1]&];
Print[Table[{n,Length[paths[n]],Union[(Last[#]-First[#])& /@ paths[n]]},{n,1,6}]];
fac[g_]:={g,Cosh[ArcCosh[g]/2],Exp[ArcCosh[g]/2]};
boost[g_]:=Log[3(g-1)/(g+1)]/2;
k[g_,j_]:=y/(4 Pi g^4 fac[g][[j]]);
Print[N[{fac[gh],y/fac[gh],Table[k[gh,j],{j,3}]},16]];
Print[Table[g/.FindRoot[-k[g,j]==boost[g],{g,19/10},WorkingPrecision->24],{j,3}]];
