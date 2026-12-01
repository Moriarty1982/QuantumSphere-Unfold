ClearAll[s, b, yS, yB, m, x, t, heavy, z];
assumptions = s > 0 && Element[{b, yS, yB, m}, Reals];
v = {yB b, yS Sqrt[s]};
r2 = v.v;
projector = Outer[Times, v, v]/r2;
yukawa = m IdentityMatrix[2] + Outer[Times, v, v];
Print["Projektorrest: ", FullSimplify[projector.projector - projector, assumptions && r2 > 0]];
Print["Eigenvektorrest: ", FullSimplify[yukawa.v - (m + r2) v, assumptions]];
Print["Projektorgewicht: ", projector[[1, 1]]];
Print["Differenz zur Zielrelation: ", Factor[projector[[1, 1]] - b^2/(s + b^2)]];
Print["Massquadratluecke: ", Expand[(m + r2)^2 - m^2]];
block = {{m, 0, v[[1]]}, {0, m, v[[2]]}, {v[[1]], v[[2]], heavy}};
Print["Schwerer Kanal, charakteristisches Polynom: ", Factor[Det[block - z IdentityMatrix[3]]]];
Print["Massquadratsumme bei gleichen Kopplungen und E² = x: ",
  Factor[((m + r2)^2 + m^2 /. yB -> yS) /. b^2 -> x - s]];
generic = {{h11, h12}, {h21, h22}};
equations = Flatten[Table[generic.PauliMatrix[k] - PauliMatrix[k].generic, {k, 1, 3}]];
Print["Familien-SU(2)-Kommutant: ", Solve[Thread[equations == 0], {h11, h12, h21, h22}]];
