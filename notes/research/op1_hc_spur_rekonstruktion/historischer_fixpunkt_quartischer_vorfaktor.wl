gh=18636622498890612923572383628970029/10^34;
y=1413472514173469379045725198356247/10^32;
k4[g_]:=1/(2g^4);
k[g_]:=-Log[1-g^-2]-g^-2;
boost[g_]:=Log[3(g-1)/(g+1)]/2;
Print[N[{k4[gh],k4[gh]/gh,k[gh]/gh,y/(4 Pi gh^5),(k4[gh]/gh)/(y/(4 Pi gh^5))-1},16]];
Print[Table[g/.FindRoot[-1/(2g^n)==boost[g],{g,19/10},WorkingPrecision->24],{n,{4,5}}]];
Print[Table[N[(n/2 (g^2-1)/g^(n+1))/.g->Sqrt[(n+1)/(n-1)],16],{n,{4,5}}]];
Print[N[{y/(4Pi), (y/(4Pi))/(1/2),-gh^5 boost[gh]},16]];
