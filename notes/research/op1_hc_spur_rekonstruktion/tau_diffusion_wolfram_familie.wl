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
rrsp[t_,q_,r_]:=weights.Table[Exp[-(2l+r l(l-1))t-2l q],{l,1,3}];
row[j_]:=Module[{time,shared,cov,pp},
time=t/.FindRoot[If[j==0,pr[t,3],ret[t,j]]==1-ge/omega,{t,18/100},WorkingPrecision->24];
shared=r/.FindRoot[rrsp[time,j,r]==b,{r,9/10},WorkingPrecision->22];
cov=(Exp[-(4+2shared) time-4j]-Exp[-4(time+j)])/12;
pp=(1+Exp[-2(time+j)]/Sqrt[3])/2;
N[{j,time,shared,pp,cov,cov/(pp(1-pp))},15]];
Print[Table[row[j],{j,{0,1/2000,1/1000,1371659851774888/10^18}}]];
Print[FullSimplify[D[a+c u+d u^3,u]>0,c>0&&d>0&&u>0]];
