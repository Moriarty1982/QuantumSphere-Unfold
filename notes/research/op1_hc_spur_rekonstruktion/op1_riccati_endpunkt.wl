v[t_]:=Sqrt[(a+b)/(b-a)] Tanh[Sqrt[b^2-a^2] t];
Print[FullSimplify[v'[t]-((a+b)+(a-b)v[t]^2),b>0&&-b<a<b&&t>=0]];
Print[FullSimplify[{(1+((a+b)/(b-a)))/(1-((a+b)/(b-a))),2(a-b)Sqrt[(a+b)/(b-a)]},-b<a<0&&b>0]];
Print[FullSimplify[Table[((a+b)+(a-b)x^2)/.a->s b,{s,{-1,1}}]]];
g=18646997646093725635278574167571967/10^34;
Print[N[{-1/g, Sqrt[(g-1)/(g+1)],-2 Sqrt[1-1/g^2]},16]];
p=a+b; q=b-a;
Print[FullSimplify[(-2 v'[0]^3/v'''[0])-p/q,b>0&&-b<a<b]];
Print[N[(g+1)/(g-1),16]];
