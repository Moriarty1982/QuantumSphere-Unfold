sx={{0,1},{1,0}};sy={{0,-I},{I,0}};sz=DiagonalMatrix[{1,-1}]; dr=sz/2;
Print[sx.sy.sx]; Print[sx.sz.sx];
Print[FullSimplify[Table[Tr[dr.MatrixExp[I x t sx/2].q.MatrixExp[-I x t sx/2]],{q,{sx,sy,sz}}],Element[{x,t},Reals]]];
Print[FullSimplify[MatrixExp[-I x t sx/2].sx-sx.MatrixExp[-I x t sx/2],Element[{x,t},Reals]]];
