p0=698363852741675/10^15; p1=701148832985380/10^15;
c0=-999461228026812/10^17; c1=-121902818123820/10^16;
dist[p_,c_]:={p^2+c,p-p^2-c,p-p^2-c,1-2p+p^2+c};
a=dist[p0,c0]; b=dist[p1,c1];
kl[v_,w_]:=Total[MapThread[#1 Log[#1/#2]&,{v,w}]];
Print[N[{a,b,b-a},14]];
Print[N[{kl[a,b],kl[b,a],9/(2kl[a,b]),9/(2kl[b,a])},14]];
Print[N[{p1-p0,c1-c0,Sqrt[9/(p1-p0)^2] Sqrt[p0 (1-p0)]},14]];
