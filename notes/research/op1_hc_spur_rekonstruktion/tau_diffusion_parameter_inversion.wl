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
jc=1/1000; tc=t/.FindRoot[ret[t,jc]==1-ge/omega,{t,18/100},WorkingPrecision->24];
rc=r/.FindRoot[rrsp[tc,jc,r]==b,{r,9/10},WorkingPrecision->22];
pc=(1+Exp[-2(tc+jc)]/Sqrt[3])/2;
cc=(Exp[-4(tc+jc)-2rc tc]-Exp[-4(tc+jc)])/12;
sm=-Log[Sqrt[3](2pc-1)]/2;
rm=-Log[1+12 Exp[4sm] cc]/2;
qs=q/.FindRoot[ret[sm-q,q]==1-ge/omega,{q,9/10000,11/10000},WorkingPrecision->20];
Print[N[{pc,cc,sm,rm,qs,sm-qs,rm/(sm-qs)},16]];
Print[FullSimplify[Table[Exp[-(2l+r l(l-1))t-2l q]-Exp[-2l(t+q)-l(l-1)r t],{l,3}]]];
Print[N[(ret[sm-(qs+1/100000),qs+1/100000]-ret[sm-(qs-1/100000),qs-1/100000])/(2/100000),13]];
