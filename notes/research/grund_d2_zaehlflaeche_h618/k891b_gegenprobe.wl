(* H618 (k891): Wolfram-Gegenprobe der Kern-Leiter D_m, m = 2..6 (Abbruch j <= 300, Brent, WorkingPrecision 30) *)
h[m_,k_]:=Binomial[k+m-1,m-1]-If[k>=2,Binomial[k+m-3,m-1],0];
a[j_]:=Sqrt[j(j+1)]; a0=a[1/2];
js=Range[1/2,300,1/2]; rs=N[2^(-a[#]/a0)&/@js,40];
Dm[m_]:=Module[{g=h[m,2#]&/@js},x/.FindRoot[Total[g rs^x]-1,{x,0.5,10},Method->"Brent",WorkingPrecision->30]];
res=Table[{m,N[Dm[m],15]},{m,2,6}];
Print[res];
Print[N[Sqrt[(#[[2]]-1)/(#[[2]]+1)],10]&/@res];
