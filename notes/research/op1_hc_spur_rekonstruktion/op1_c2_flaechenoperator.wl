spin[n_]:=Module[{j=n/2,m,p},m=Range[j,-j,-1];p=Table[If[r==s-1,Sqrt[j(j+1)-m[[s]](m[[s]]+1)],0],{r,n+1},{s,n+1}];{(p+Transpose[p])/2,(p-Transpose[p])/(2 I),DiagonalMatrix[m]}];
probe[n_]:=Module[{ss=spin[n],j=n/2,op,cas,row},
cas=Total[(#.#)& /@ ss]-j(j+1) IdentityMatrix[n+1];
op=x ss[[1]].ss[[1]]+y ss[[2]].ss[[2]]+z ss[[3]].ss[[3]];
row=op[[All,1]];
{FullSimplify[cas==ConstantArray[0,{n+1,n+1}]],FullSimplify[First[row]-z j^2-(x+y) j/2],If[n>=2,FullSimplify[row[[3]]-(x-y)Sqrt[2n(n-1)]/4],0]}];
Print[probe /@ Range[1,6]];
Print[Factor[(n+1)^2-n(n+2)]];
