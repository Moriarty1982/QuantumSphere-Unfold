sx={{0,1},{1,0}};sy={{0,-I},{I,0}};sz=DiagonalMatrix[{1,-1}];
dr=sz/2; hh=a sz+b sx+c sy;
cm[x_,y_]:=x.y-y.x;
Print[Tr[dr.sx]];
Print[FullSimplify[Tr[dr.(I cm[hh,sx])]]];
Print[FullSimplify[Tr[dr.(-cm[hh,cm[hh,sx]])]]];
Print[FullSimplify[Tr[dr.(I cm[hh,sy])]]];
