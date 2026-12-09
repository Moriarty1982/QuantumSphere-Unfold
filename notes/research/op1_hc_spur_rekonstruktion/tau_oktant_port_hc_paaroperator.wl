u[a_]:={{Cos[a],-Sin[a]},{Sin[a],Cos[a]}};
v={{0,1,1,0},{0,1,-1,0}}/Sqrt[2];
m[a_,b_]:=FullSimplify[v.KroneckerProduct[u[a],u[b]].Transpose[v]];
Print[{m[a,b],m[a,a],m[a,0],m[a,-a]}];
Print[Table[m[Pi/6,b],{b,{Pi/6,0,-Pi/6}}]];
Print[Table[N[{n,4^-n,2/(1+4^-n)},16],{n,{1,2,3,9}}]];
