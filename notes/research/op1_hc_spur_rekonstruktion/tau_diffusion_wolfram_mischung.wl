omega=23753295796592066435/10^20; ge=237447755370742792/10^18;
b=Log[2]/(Pi Sqrt[3] omega); edge=1-omega/(2Pi);
weights=N[{Sqrt[3],1,1/(3 Sqrt[3])}/(Sqrt[3]+1+1/(3 Sqrt[3])),28];
max=26;
cm=Table[With[{sg=Join[ConstantArray[1,h],ConstantArray[-1,3-h]]},
mom=Table[(-1/Sqrt[3])^k Sum[k! sg[[1]]^i sg[[2]]^j sg[[3]]^(k-i-j) Gamma[(i+1)/2] Gamma[(j+1)/2] Gamma[(k-i-j+1)/2]/(4 i! j! (k-i-j)! Gamma[(k+3)/2]),{i,0,k},{j,0,k-i}],{k,0,max}];
Table[N[(LegendreP[l-1,edge]-LegendreP[l+1,edge])/(4 Pi (1-edge)) (CoefficientList[LegendreP[l,u],u].Take[mom,l+1]),30],{l,1,max}]],{h,0,3}];
pr[t_,h_]:=1/8+cm[[h+1]].Table[Exp[-l(l+1)t],{l,1,max}];
response[t_,q_]:=weights.Table[Exp[-l(l+1)t-2l q],{l,1,3}];
f[q_]:=(1-Exp[-2q])/2;
ret[t_,q_]:=Sum[Binomial[3,h] (1-f[q])^h f[q]^(3-h) pr[t,h],{h,0,3}];
root=FindRoot[{response[t,q]==b,ret[t,q]==1-ge/omega},{{t,18/100},{q,1/100}},WorkingPrecision->24];
Print[N[{t,q,q/(t+q),3q,response[t,q],ret[t,q],(Exp[-6t-4q]-Exp[-4(t+q)])/12}/.root,16]];
Print[N[{pr[180392478359213/10^15,3],1-ge/omega},16]];
Print[N[{1-Exp[-3q],(1+Exp[-2(t+q)]/Sqrt[3])/2}/.root,15]];
Print[Table[With[{j=q/.FindRoot[response[v,q]==b,{q,1/100},WorkingPrecision->24]},N[{v,j,ret[v,j]},12]],{v,{1/20,1/10,3/20,7/40,9/50}}]];
