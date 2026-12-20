(* Erkundung: lokales Paar a und J_B a, normierter Radius *)
a = {Cos[t], Sin[t]};
b = Reverse[a];
Print["det(a, JB a) = ", TrigReduce[Det[{a,b}]]];
Print["rank at t=0, Pi/4: ", Table[MatrixRank[{a,b}/.t->u],{u,{0,Pi/4}}]];
(* auf reellen Harmonischen: phi -> Pi/2-phi bzw. -phi *)
jb[k_] := {{Cos[k Pi/2],Sin[k Pi/2]},{Sin[k Pi/2],-Cos[k Pi/2]}};
kap = DiagonalMatrix[{1,-1}];
Print["k, rank HC+, rank HC-, rank relative phase I: "];
Print[Table[{k, MatrixRank[IdentityMatrix[2]+jb[k]], MatrixRank[IdentityMatrix[2]-jb[k]], MatrixRank[jb[k].kap-I IdentityMatrix[2]]},{k,1,9}]];
Print["same JB for k and k+4: ", FullSimplify[jb[k+4]==jb[k]]];
(* Austausch gekoppelter Sonden bei gleicher Frequenz beider Arme *)
pair[k_] := ArrayFlatten[{{w[k] IdentityMatrix[2],g jb[k]},{g jb[k], w[k] IdentityMatrix[2]}}];
Print["pair characteristic polynomials k=1,5: ",Table[Factor[CharacteristicPolynomial[pair[k],x]],{k,{1,5}}]];
Print["harmonic polynomials in two variables, degrees 1..8: ",Table[With[{p=Sum[c[r] u^r v^(k-r),{r,0,k}]},k+1-MatrixRank[Last[CoefficientArrays[Flatten[CoefficientList[Laplacian[p,{u,v}],{u,v}]],Table[c[r],{r,0,k}]]]]],{k,2,8}]//Prepend[#,2]&];
