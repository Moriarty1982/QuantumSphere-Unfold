ClearAll[m, alpha, delta, dn, de, z, p, q, a, b, j, fields, hess, u, v, r, s];
j = alpha dn + delta de;
terms = m^2 z^2/2 + z j + (alpha^2 dn^2 + delta^2 de^2)/(2 m^2);
Print["Rest der Elimination: ", FullSimplify[(terms /. z -> -j/m^2) + alpha delta dn de/m^2, m > 0]];
Print["Rest der Quadratform: ", FullSimplify[terms - m^2 (z + j/m^2)^2/2 + alpha delta dn de/m^2, m > 0]];
fields = {p, q, a, b};
j = alpha (p^2 - q^2) + delta (a^2 - b^2);
hess = Table[D[m^2 (z + j/m^2)^2/2, u, v], {u, fields}, {v, fields}] /. z -> -j/m^2;
gradient = Table[D[j, u], {u, fields}];
Print["Schurrest des schweren Quadrats: ", FullSimplify[hess - Outer[Times, gradient, gradient]/m^2, m > 0]];
phi = {p, q}; chi = {a, b};
orthogonal = {{Cos[r], -Sin[r]}, {Sin[r], Cos[r]}} . DiagonalMatrix[{1, s}];
Print["Quadratischer Ueberlapp unter gemeinsamer orthogonaler Familie: ",
  Table[FullSimplify[(((orthogonal.phi).(orthogonal.chi))^2 - (phi.chi)^2) /. s -> det,
    Element[{p,q,a,b,r}, Reals]], {det, {-1, 1}}]];
Print["Stoerterm in unabhängigen Vorzeichen: ", Expand[(phi.chi)^2 - (({-p, q}).chi)^2]];
