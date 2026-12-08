Print[FullSimplify[Integrate[Exp[-s t] DiracDelta[t-m Log[p]],{t,0,Infinity}],s>0 && m>0 && p>1]];
Print[FullSimplify[Integrate[Exp[-s t] DiracDelta[t-m Log[p]/mu],{t,0,Infinity}],s>0 && m>0 && p>1 && mu>0]];
Print[FullSimplify[1-(1-s)-s]];
