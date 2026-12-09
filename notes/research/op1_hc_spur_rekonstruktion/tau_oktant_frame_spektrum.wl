w=-1/2+I Sqrt[3]/2;
u={{0,0,1},{1,0,0},{0,1,0}}; z=DiagonalMatrix[{1,w,w^2}];
id=IdentityMatrix[3];
ops[m_]:=Table[KroneckerProduct@@ReplacePart[{id,id,id},j->m],{j,3}];
pair[m_]:=With[{o=ops[m]},Total[Flatten[Table[o[[i]].ConjugateTranspose[o[[j]]]+o[[j]].ConjugateTranspose[o[[i]]],{i,1,2},{j,i+1,3}],1]]];
x=pair[u]; y=pair[z];
sp[m_]:=Tally[Sort[FullSimplify[Eigenvalues[m]]]];
Print[sp[x]]; Print[sp[y]];
Print[sp[x+y]]; Print[sp[y-x]];
