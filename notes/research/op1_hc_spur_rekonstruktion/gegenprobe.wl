p = DiagonalMatrix[{1, 1, 0, 0}]; q = IdentityMatrix[4] - p;
a = DiagonalMatrix[{Sqrt[3]/2, Sqrt[3]/2, b, b}];
Print[Tr[p.MatrixExp[-2 Pi g a]] // FullSimplify];
Print[Tr[q.MatrixExp[-2 Pi g a]] // FullSimplify];
Print[FullSimplify[Tr[p.MatrixExp[-2 Pi g a]] /. g -> Log[2]/(Pi Sqrt[3])]];
Print[FullSimplify[(Log[2]/(2 Pi b))/(Log[2]/(Pi Sqrt[3])), b > 0]];
Print[x /. FindRoot[Sum[2 Exp[-x Log[2] Sqrt[k (k + 2)/3]], {k,1,160}] == 1, {x, 19/10}, WorkingPrecision -> 35]];
