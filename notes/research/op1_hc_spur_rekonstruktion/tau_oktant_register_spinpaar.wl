s=PauliMatrix /@ Range[3];
id=IdentityMatrix[4];
d=-Total[KroneckerProduct[#,#]& /@ s];
ps=(id+d)/4; pt=id-ps;
rho[h_]:=(1-h)pt/3+h ps;
Print[Tally[Sort[Eigenvalues[d]]]];
Print[{Tr[ps],Tr[pt],FullSimplify[Tr[rho[h].d]],Tr[rho[0].d],Tr[rho[1].d]}];
Print[{Tr[rho[0].rho[1]],Tr[rho[1/2].rho[1/2]]}];
