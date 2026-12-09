ck[k_]:=Sqrt[k(k+2)/3];
z[s_?NumericQ,p_]:=2 Exp[-s]+Sum[2p^(k-1) Exp[-s ck[k]],{k,2,160}];
rt[p_]:=s/.FindRoot[z[s,p]==1,{s,1},WorkingPrecision->24];
sm=rt[1];
Print[Table[N[{p,rt[p],sm/rt[p],If[p==1,0,Sqrt[(sm-rt[p])/(sm+rt[p])]]},14],{p,{0,1/100,1/10,1/2,9/10,1}}]];
Print[Factor[w r^2+(1-w)t^2-(w r+(1-w)t)^2]];
Print[N[z[Log[2],1/10],14]];
hist=18636622498890612923572383628970029/10^34;
Print[N[p/.FindRoot[z[sm/hist,p]==1,{p,1/1000},WorkingPrecision->18,AccuracyGoal->13],16]];
