p=Symbol["p"]; r=Symbol["r"]; 
prob={{1-r,0,r},{1,0,0},{1-p,p,0}};
Print[Transpose[prob].ConstantArray[1,3]];
prod=Table[FullSimplify[Times@@(prob[[{i,j},1]])],{i,1,3},{j,1,3}];
Print[prod];
env=IdentityMatrix[3];
vv=Table[Flatten[KroneckerProduct[Sqrt[prob[[i]]],env[[i]]]],{i,3}];
Print[FullSimplify[vv.Transpose[vv],0<r<1&&0<p<1]];
Print[FullSimplify[(env.ConstantArray[1/Sqrt[3],3])^2]];
