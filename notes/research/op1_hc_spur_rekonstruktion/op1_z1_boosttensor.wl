u[a_]:={Cosh[a],Sinh[a],0,0};
t={{r,q,0,0},{q,p,0,0},{0,0,p,0},{0,0,0,s}};
val[a_]:=u[a].t.u[a];
metric=DiagonalMatrix[{1,-1,-1,-1}];
Print[FullSimplify[{val[a]-val[-a],(val[a]+val[-a])/2-r Cosh[2a]}]];
Print[Solve[{q==0,p==r,Tr[metric.t]==0},{q,p,s}]];
Print[FullSimplify[({r,q,0,0}.u[a]+{r,q,0,0}.u[-a])/2]];
g=18646997646093725635278574167571967/10^34;
Print[N[{g,Sqrt[(1+g)/2],1/3+2g/3,Sqrt[(g-1)/(g+1)]},16]];
