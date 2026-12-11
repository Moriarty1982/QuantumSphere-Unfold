(* Gegenprobe zu k822 (H553), Wolfram Language, ein Lauf über den Wolfram-Dienst, 11.12.2026: Identität der Kern-Lücke und Tabelle Teil b *)
tau0=-2 ArcTan[3/Sqrt[2]]; c=tau0/(2 Pi); b[k_]:=2/(k+c); L[k_]:=2 Pi/b[k];
id1=FullSimplify[(m b[k]-2)-(2 Pi (m-k)-tau0)/L[k]];
id2=FullSimplify[((m+1/2) b[k]-2)-(2 Pi (m+1/2-k)-tau0)/L[k]];
g[k_,d_]:=Min[Table[Abs[(m+d/2) b[k]-2],{m,-5,30}]];
tab=Table[{k,N[b[k],9],N[g[k,0],9],N[g[k,0]/b[k],9],N[g[k,1],9],N[g[k,1]/b[k],9]},{k,1,8}];
Print[{id1,id2,N[-c,12],N[1/2+c,12],tab}]
