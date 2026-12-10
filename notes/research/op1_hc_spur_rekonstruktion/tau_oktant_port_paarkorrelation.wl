id=IdentityMatrix[2]; x=PauliMatrix[1]; b=Tuples[{0,1},2];
s=Table[Boole[a==Reverse[c]],{a,b},{c,b}]; ps=(IdentityMatrix[4]-s)/2;
r=DiagonalMatrix[{1,0,0,0}];
flip[m_,a_]:=a.m.ConjugateTranspose[a];
pp=IdentityMatrix[4]/4;
same=(r+flip[r,KroneckerProduct[x,x]])/2;
opp=(flip[r,KroneckerProduct[x,id]]+flip[r,KroneckerProduct[id,x]])/2;
Print[( {Diagonal[#],Tr[ps.#],Tr[(IdentityMatrix[4]-2 s).#]}& /@ {r,pp,same,opp})];
Print[Table[Tr[opp.KroneckerProduct[PauliMatrix[j],PauliMatrix[j]]],{j,3}]];
