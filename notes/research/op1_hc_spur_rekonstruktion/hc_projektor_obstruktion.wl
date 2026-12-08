local = DiagonalMatrix[{1,1,1,0,1}]; global = DiagonalMatrix[{1,1,0,0,0}];
Print[{Tr[local.global], Tr[global], Tr[local.(IdentityMatrix[5]-local)]}];
Print[Reduce[x == 0 && x == 2, x, Reals]];
