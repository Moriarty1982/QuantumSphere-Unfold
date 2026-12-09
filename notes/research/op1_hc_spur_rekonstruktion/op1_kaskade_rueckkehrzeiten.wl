mat={{1-r,0,r},{1,0,0},{1-p,p,0}};
Print[Factor[CharacteristicPolynomial[mat,l]]];
Print[Factor[Det[IdentityMatrix[3]-z mat]]];
w={1-r,r(1-p),r p};
Print[FullSimplify[Total[w]]];
Print[FullSimplify[(g^-3)/(g^-2+g^-3)-(g-1)/(g+1),g>1]];
g0=18646997646093725635278574167571967/10^34;
tt=l/.FindRoot[l^3-l^2-l-1==0,{l,18/10},WorkingPrecision->24];
Print[Table[N[{g,1/(g+1),(g-1)/(g+1),g^-1+g^-2+g^-3},15],{g,{tt,g0,2}}]];
