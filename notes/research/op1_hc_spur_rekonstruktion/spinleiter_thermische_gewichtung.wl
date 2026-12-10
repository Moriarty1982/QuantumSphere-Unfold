gt=Log[2]/(Pi Sqrt[3]); gf=1864119526555581/10^15;
xs=2 Pi gt gf; a=N[Sqrt[Range[400](Range[400]+2)]/2,36]; a0=First[a];
z[x_]:=Total[2 Exp[-x a]];
b=b0/.FindRoot[Exp[b0 a0] z[xs+b0]==1,{b0,1/700},WorkingPrecision->27];
p=2 Exp[-xs a-b(a-a0)]; m=Total[a p]; v=Total[(a-m)^2 p];
blinear=(z[xs]-1)/Total[(a-a0) 2 Exp[-xs a]];
Print[N[{b,1/b,blinear,xs,b/xs,m,v,Total[Drop[p,10]]},17]];
Print[N[{Total[p]-1,z[xs+b],Exp[-b a0]},16]];
Clear[bb,x,y,aa]; Print[FullSimplify[Exp[-x y-bb(y-aa)]/Exp[-(x+bb)y]]];
