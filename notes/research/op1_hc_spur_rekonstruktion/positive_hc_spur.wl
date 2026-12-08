u=1/Sqrt[3] {{1,1,1},{1,Exp[2 Pi I/3],Exp[4 Pi I/3]},{1,Exp[4 Pi I/3],Exp[2 Pi I/3]}};
p=FullSimplify[ConjugateTranspose[u].DiagonalMatrix[{1,1,0}].u];
Print[FullSimplify[p.p-p]];
Print[FullSimplify[Diagonal[p]]];
Print[FullSimplify[Diagonal[MatrixExp[-I Pi DiagonalMatrix[{0,1,2}]/2]]//Re]];
Print[FullSimplify[{{1,c},{c,1}}//Det,Element[c,Reals]]];
