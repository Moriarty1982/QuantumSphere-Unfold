c=DiagonalMatrix[{3/4,3/4,2,2,2}];
u=Reverse[IdentityMatrix[5]];
a=Array[ar,{5,5}]+I Array[ai,{5,5}];
co[x_,y_]:=x.y-y.x;
ct=u.c.Transpose[u]; at=u.Conjugate[a].Transpose[u];
Print[Union[Flatten[Expand[co[ct,at]-u.Conjugate[co[c,a]].Transpose[u]]]]];
Print[Factor[k(k+2)/3-(k+1)^2/4]];
