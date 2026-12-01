ClearAll[x, a, b, s1, s2, diagMass, mixMass, radius, lambda, kappa, z, xi, sumScale, t, alpha, shift];
swap={{0,1},{1,0}};
dirac[s1_,s2_] := {{a Sqrt[x] s1,a Sqrt[x] s2},{b Sqrt[1-x] s2,b Sqrt[1-x] s1}};
Print["Rest der Vertauschung: ",dirac[s2,s1]-dirac[s1,s2].swap];
potential=lambda (s1^2+s2^2-radius^2)^2/4+kappa (s1-s2)^2/2;
hessian=Table[D[potential,u,v],{u,{s1,s2}},{v,{s1,s2}}]/.{s1->radius/Sqrt[2],s2->radius/Sqrt[2]};
Print["Flavon-Paritaetsmassenquadrate: ",Simplify[Transpose[{{1,1},{1,-1}}/Sqrt[2]].hessian.({{1,1},{1,-1}}/Sqrt[2])]];
heavy=diagMass IdentityMatrix[2]+mixMass swap;
effective=FullSimplify[dirac[z,z].Inverse[heavy].Transpose[dirac[z,z]]];
Print["Seesaw-Determinante: ",FullSimplify[Det[effective]]];
overlap=FullSimplify[effective[[1,1]]/Tr[effective]];
Print["Differenz zur Zielrelation: ",Factor[overlap-x]];
Print["Kinetische Norm von dX: ",Factor[(D[1-1/xi^2,xi])^2 (xi^2-1) sumScale /. xi->1/Sqrt[1-x]]];
Print["Kubischer Widerspruch fuer die normierte Spiegelung: ",Coefficient[Expand[x(1-x)^2-(z-x)(1-z+x)^2],x,3]];
Print["Kinetische Norm von d(xi^2): ",Factor[(D[xi^2,xi])^2 (xi^2-1) sumScale /. xi->Sqrt[t]]];
polynomial = Expand[alpha^2 t(t-1)-(alpha t+shift)(alpha t+shift-1)];
Print["Einzige fallende Loesung der Koeffizientengleichungen: ",
  Reduce[And@@Join[Thread[CoefficientList[polynomial,t]==0],{alpha<0}],{alpha,shift},Reals]];
Print["Nichtkonstante affine Loesungen der Normgleichung: ",
  Reduce[And@@Join[Thread[CoefficientList[polynomial,t]==0],{alpha!=0}],{alpha,shift},Reals]];
