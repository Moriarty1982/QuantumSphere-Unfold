weights[r_]:=Union[Flatten[Table[2 j+eps,{j,-r,r},{eps,{-1,1}}]]];
Print[weights /@ Range[0,3]];
e={{0,1},{0,0}}; f=Transpose[e];
t=DiagonalMatrix[{u,1/u}];
Print[FullSimplify[{t.e.Inverse[t]-u^2 e,t.f.Inverse[t]-f/u^2},u!=0]];
Print[Table[Module[{j=k/2,n=(k-1)/2},Sqrt[Product[l(2j-l+1),{l,1,n}]]],{k,1,9,2}]];
