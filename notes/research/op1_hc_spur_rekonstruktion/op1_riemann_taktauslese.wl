cnt[n_,p_,rs_]:=Total[(1+Floor[(n-#)/p])& /@ rs];
Print[Table[{n,cnt[n,6,{1,5}]},{n,{10,100,1000,10000}}]];
Print[FullSimplify[D[t(Log[t/(2 Pi)]-1)/(2 Pi),t]/Log[t/(2 Pi)],t>2 Pi]];
Print[N[Exp[4 Pi Sqrt[3]] 2 Pi,16]];
