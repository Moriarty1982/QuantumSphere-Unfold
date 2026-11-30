ClearAll[p, q, a, b, ln, le, k, f2, c2, eta, g, eps, ye, ym];
sn = p^2 + q^2; dn = p^2 - q^2;
se = a^2 + b^2; de = a^2 - b^2;
stiffness = le - g^2/(4 k);
seStar = le c2/stiffness;
potential = ln (sn - f2)^2 + k dn^2 + le (se - c2)^2 + eta a^2 b^2 + g dn de;
completed = ln (sn - f2)^2 + k (dn + g de/(2 k))^2 + stiffness (se - seStar)^2 +
  (eta + g^2/k) a^2 b^2 + le c2^2 - stiffness seStar^2;
Print["Rest der quadratischen Ergaenzung: ", FullSimplify[potential - completed]];
Print["Lage: ", Solve[{snBare == f2, dnBare == -g seStar/(2 k), 2 p2 == snBare + dnBare}, {snBare, dnBare, p2}]];
Print["Transversale Hesse-Kruemmung: ",
  FullSimplify[(D[potential, {b, 2}] /. b -> 0 /. q^2 -> p^2 + g seStar/(2 k)) /. a^2 -> seStar]];
Print["Symmetrieerlaubter Zusatz, transversale Kraftableitung: ", D[eps (a p + b q)^2, b] /. b -> 0];
chargedMass = {{ye a, -ym b}, {ye b, ym a}};
Print["Diagonales geladenes Massquadrat am Vakuum: ", chargedMass.Transpose[chargedMass] /. b -> 0];
target = (5494056/10000000)^2;
required = 2 (1 - 2 target);
calibration = 2 required/(1 + Sqrt[1 + required^2]);
Print["Kalibrierung g: ", N[calibration, 14]];
Print["Kalibrierrest: ", FullSimplify[calibration/(1 - calibration^2/4) - required]];
