p=233/125; g=18646997646093725635278574167571967/10^34;
sig2=(g-1)/(g+1);
Print[N[{sig2,sig2^2,1/(1+sig2^2)},16]];
Print[FullSimplify[(1-r^2) -(r k)^2/.r->1/Sqrt[1+k^2]]];
Print[FullSimplify[CharacteristicPolynomial[DiagonalMatrix[{1,s}].DiagonalMatrix[{1,s}],l]]];
