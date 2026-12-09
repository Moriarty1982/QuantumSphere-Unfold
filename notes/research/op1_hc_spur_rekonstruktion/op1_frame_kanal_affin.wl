f[z_]:=2z/3-1/3;
Print[FullSimplify[{f[1]-b,f[b],f[0]+b, f[-1]},1/2<=b<=3/5]];
Print[Eigenvalues[DiagonalMatrix[{2/3,1/3,0,1}]]];
g=18646997646093725635278574167571967/10^34;
Print[N[{1/g,1/g-1/3,(1/g-1/3)/2,(1/g^2)/(2+1/g)},16]];
Print[FullSimplify[{-1<=f[-1]<=1,-1<=f[1]<=1,Abs[f[b]]<=b-1/3},1/2<=b<=3/5]];
err[b_]:=Minimize[{e,e>=0&&-1<=v+a<=1&&-1<=v-a<=1&&-e<=v+a-b<=e&&-e<=v+a b<=e&&-e<=v+b<=e},{e,a,v}];
Print[N[err[5362793619537381/10^16],16]];
