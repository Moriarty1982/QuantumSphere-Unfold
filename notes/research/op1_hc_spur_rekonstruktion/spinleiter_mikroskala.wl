gm=(Log[2]/(Pi Sqrt[3])) (1864119526555581/10^15);
mp=1220890 10^13; lp=1616255/10^41;
d=1358911923276572/10^18/(2Pi gm);
ap[d_]:=4 Pi gm Exp[Pi gm d]/(Exp[Pi gm d]-1)^2;
rp=Sqrt[ap[d]/(4 Pi)];
Print[N[{rp,rp lp,mp/rp,mp rp/2},16]];
Print[Table[N[{em,mp/em,lp mp/em,mp/(em rp),em/(Pi Sqrt[gm] mp)},14],{em,{803625/10000,91188/1000,177693/10^5}}]];
