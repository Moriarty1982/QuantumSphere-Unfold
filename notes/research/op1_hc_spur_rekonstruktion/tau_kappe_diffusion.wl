omega=23753295796592066435/10^20; ge=237447755370742792/10^18;
edge=1-omega/(2Pi);
mom=Table[(-1/Sqrt[3])^k Sum[k! Gamma[(i+1)/2] Gamma[(j+1)/2] Gamma[(k-i-j+1)/2]/(4 i! j! (k-i-j)! Gamma[(k+3)/2]),{i,0,k},{j,0,k-i}],{k,0,16}];
cs=Table[N[(LegendreP[l-1,edge]-LegendreP[l+1,edge])/(4 Pi (1-edge)) (CoefficientList[LegendreP[l,u],u].Take[mom,l+1]),28],{l,1,16}];
pr[s_]:=1/8+Sum[cs[[l]] Exp[-l(l+1)s],{l,1,16}];
Print[N[Take[mom,3],12]];
Print[N[s/.FindRoot[pr[s]==1-ge/omega,{s,18/100},WorkingPrecision->22],15]];
Print[N[pr[187599484840/10^12],15]];
