Print[FullSimplify[Log[2]/(2 Pi Sqrt[3/4])]];
q[t_,w_]:= Exp[2 w] + t^2 Exp[-2 w];
Print[FullSimplify[Limit[q[t,u]/q[t,v],t->0], Element[{u,v},Reals]]];
Print[FullSimplify[(p (a x))/(a d) - p x/d, a != 0 && d != 0]];
