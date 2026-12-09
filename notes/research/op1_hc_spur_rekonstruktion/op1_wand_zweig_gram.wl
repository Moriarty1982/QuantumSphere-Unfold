cj[x_List]:=If[Length[x]==1,x,Join[cj[Take[x,Length[x]/2]],-Drop[x,Length[x]/2]]];
mul[x_List,y_List]:=If[Length[x]==1,x y,Module[{h=Length[x]/2,a,b,c,d},a=Take[x,h];b=Drop[x,h];c=Take[y,h];d=Drop[y,h];Join[mul[a,c]-mul[cj[d],b],mul[d,a]+mul[b,cj[c]]]]];
left[x_]:=Transpose[Table[mul[x,UnitVector[Length[x],i]],{i,Length[x]}]];
observe[n_]:=Module[{e,r,u,k,ds,bs,ms,grams},e=UnitVector[n,n/2+1];k={1,n/2+1};ds=Complement[Range[n],k];u=IdentityMatrix[n];r=Transpose[Table[mul[u[[i]],e],{i,n}]];
bs=Table[NullSpace[(u+s I r)[[All,ds]]].u[[ds]],{s,{1,-1}}];
ms=Map[left,bs,{2}];
grams=Map[Total[ConjugateTranspose[#].#/(Tr[ConjugateTranspose[#].#]/n)& /@ #]&,ms];
Print[{n,Map[Union[MatrixRank /@ #]&,ms],Table[Sort[Tally[Eigenvalues[g]]],{g,Append[grams,Total[grams]]}],Table[{FullSimplify[grams[[j]][[k,k]]],MatrixRank[grams[[j]][[k,ds]]],MatrixRank[grams[[j]]-(n/2-1)u]},{j,2}]}]];
observe /@ {8,16};
