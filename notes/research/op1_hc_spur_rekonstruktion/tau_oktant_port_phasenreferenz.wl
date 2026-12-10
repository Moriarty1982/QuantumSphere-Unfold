id=IdentityMatrix[2]; {x,y,z}=PauliMatrix /@ Range[3];
bp={1,0,0,1}/Sqrt[2]; bm={1,0,0,-1}/Sqrt[2]; sp={0,1,1,0}/Sqrt[2]; sm={0,1,-1,0}/Sqrt[2];
pr[v_]:=Outer[Times,v,Conjugate[v]];
q=pr[sp]+pr[sm]; e=q+p pr[bm];
Print[FullSimplify[pr[bm]-(KroneckerProduct[id,id]-KroneckerProduct[x,x]+KroneckerProduct[y,y]+KroneckerProduct[z,z])/4]];
deph[m_]:=DiagonalMatrix[Diagonal[m]];
rr={pr[bp],pr[bm],pr[sp],pr[sm],IdentityMatrix[4]/4,ConstantArray[1/4,{4,4}],pr[{1,-1,1,-1}/2]};
Print[Table[FullSimplify[{Tr[e.r],Tr[e.deph[r]]}],{r,rr}]];
Print[FullSimplify[Tr[e.pr[({1,0,0,Exp[I f]})/Sqrt[2]]],Element[f,Reals]]];
