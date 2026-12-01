ClearAll[k0, kx, ky, kz, b, y, t, s, p, v, ell, s0, q, rr, wx, wy, wz];
fields = {k0, kx, ky, kz};
yy = k0^2 - kx^2 - ky^2 - kz^2;
xx = (kx^2+ky^2)/(k0^2-kz^2);
ell = p[yy] - v[xx];
lab = {ky -> 0, kz -> 0};
Print["Ableitung bei fester Ladung: ", Factor[(-D[ell, kx] /. lab) +
  (-2 kx p'[k0^2-kx^2] - 2 kx v'[kx^2/k0^2]/k0^2)]];
Print["Ladung am retunierten Punkt: ",
  Factor[(D[ell, k0] /. lab) /. v'[kx^2/k0^2] -> -k0^2 p'[k0^2-kx^2]]];
hh = Table[D[ell, i, j], {i, fields}, {j, fields}] /. lab;
Print["Querkruemmungsrest am retunierten Punkt: ",
  Factor[hh[[3,3]] /. v'[kx^2/k0^2] -> -k0^2 p'[k0^2-kx^2]]];
rest = {k0 -> Sqrt[y]/Sqrt[1-b^2], kx -> b Sqrt[y]/Sqrt[1-b^2], ky -> 0, kz -> 0};
boost = {{1,b,0,0},{b,1,0,0},{0,0,Sqrt[1-b^2],0},{0,0,0,Sqrt[1-b^2]}}/Sqrt[1-b^2];
assume = y > 0 && 0<b<1;
dx = FullSimplify[(D[xx, {fields}] /. rest).boost, assume];
Print["Gradient von x in der momentanen Ruhbasis: ", dx];
atMin = FullSimplify[Transpose[boost].(hh /. rest).boost /. v'[b^2] -> 0, assume];
expected = DiagonalMatrix[{2 p'[y]+4 y p''[y], -2 p'[y]-4 b^2 (1-b^2)^2 v''[b^2]/y, -2 p'[y], -2 p'[y]}];
Print["Hesse-Rest am Potentialminimum: ", FullSimplify[atMin-expected, assume]];
numericHessian = N[(hh /. rest /. {p'[_] -> 1, p''[_] -> 1/2,
   v'[b^2] -> -1/(1-b^2), v''[b^2] -> (2/5) (1+2 b^2)/(1-b^2)^4}) /.
   {y -> 1, b -> 5494056/10000000}, 13];
Print["Hesse-Matrix am retunierten Punkt: ", numericHessian];
Print["Feste Ladung, radiale Kruemmung: ", numericHessian[[1,2]]^2/numericHessian[[1,1]]-numericHessian[[2,2]]];
