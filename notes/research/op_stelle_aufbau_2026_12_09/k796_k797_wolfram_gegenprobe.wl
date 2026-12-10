Print[$Version];
eta=61753/100000; g=Cosh[2eta]; tau=-2ArcTan[3/Sqrt[2]]; c=tau/(2Pi); dep=Log[3]/2; beta=2/(4+c);
forms={Cosh[2x],2Sinh[2x],Sinh[2x]^2,Sinh[2x],Cosh[2x],Cosh[2x]^2,Sech[2x],Sech[2x],Tanh[x],Exp[2x],2x,Cosh[2x],(Cosh[2x]+Sech[2x])/2};
der=FullSimplify[D[forms,x],x>0];
Print["k796 derivatives ",der];
Print["k796 signs ",FullSimplify[Sign[#],x>0]& /@ der];
eng[x_,e_,v_]:=Module[{m=Cosh[2x],w=2Sinh[2x],s},s=If[v==1,{{m^2,e},{e,1}},{{m^2,e,e},{e,1,0},{e,0,w}}]; (Total[Sqrt[Eigenvalues[N[s,65]]]]-m-1-If[v==1,0,Sqrt[w]])/2];
req[e_,v_]:=N[(eng[eta+10^-18,e,v]-eng[eta-10^-18,e,v])/(2 10^-18 2 Sech[2eta] Tanh[2eta]),26];
Print["k796 gamma and req ",{N[g,20],Table[req[e,v],{e,{1/2,1}},{v,2}]}];
Print["k797 W2 ",Solve[4w/(n+shift)==1,shift]," cos tau ",FullSimplify[2Cos[tau]]];
vals=Flatten[Table[{w,n,N[4w/(n+2c),55]},{w,10},{n,2,120}],1];
best=First[SortBy[vals,Abs[Last[#]-N[g,55]]&]];
dist=Abs[Last[best]-N[g,55]]; dens=Count[vals,{_,_,a_/;Abs[a-N[g,55]]<=1/2}];
Print["k797 W3 ",N[{Length[vals],best,dist,dens,1/(2dens),1-Exp[-2dens dist]},20]];
times={4Pi/beta,2Pi/beta,8Pi,Pi,Abs[tau],1/beta,beta,dep};
Print["k797 W4 residuals ",N[Abs[Arg[Exp[I(g #-tau)]]]& /@ times,20]];
Print["k797 W4 requirements ",N[Table[With[{u=(tau+2Pi m)/g},{u,Min[Abs[N[times-u,55]]]}],{m,1,4}],20]];
const={c,c/2,2c,dep,dep/2,beta,beta/2,beta^2,1/(2beta),tau/Pi,1/2,1/4};
Print["k797 W5 ",Table[With[{r=req[e,1]},N[{r,Min[Abs[N[const-r,50]]]},20]],{e,{1/2,1}}]];

engChain[x_,e_]:=Module[{m=Cosh[2x],w=2Sinh[2x],s},s={{m^2,e,0},{e,1,e},{0,e,w}};(Total[Sqrt[Eigenvalues[N[s,65]]]]-m-1-Sqrt[w])/2];
Print["k796 variant b as coded (MT-TV) ",Table[N[(engChain[eta+10^-18,e]-engChain[eta-10^-18,e])/(4 10^-18 Sech[2eta] Tanh[2eta]),26],{e,{1/2,1}}]];
Print["k796 variant b as k771 (MT-MV) ",Table[req[e,2],{e,{1/2,1}}]];

