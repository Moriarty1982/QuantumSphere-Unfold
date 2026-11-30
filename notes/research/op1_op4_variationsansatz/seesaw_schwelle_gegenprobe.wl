ClearAll[ae, am, n, x, c, p, q, t, z, v, coeff, deriv, k, ratio];
v = {p, q};
coeff = k Outer[Times, v, v];
{u, w} = -3/2 DiagonalMatrix[{ae, am}].v;
deriv = D[Evaluate[((p + t u)^2/((p + t u)^2 + (q + t w)^2))], t] /. t -> 0;
Print["Projektorrest unterhalb der Schwelle: ",
  Factor[deriv + 3 (ae - am) p^2 q^2/(p^2 + q^2)^2]];
Print["Logarithmischer Invariantenrest: ",
  Factor[(3 ae^2 + c ae)/ae - (3 am^2 + c am)/am + deriv (p^2 + q^2)^2/(p^2 q^2)]];
Print["Positiver Fluss oberhalb: ", FullSimplify[-3 x(1-x)((ae-am)+n(ae+am)/(ae-am)) > 0,
  0 < x < 1 && 0 <= ae < am && n > 0]];
Print["Positiver Fluss unterhalb: ", FullSimplify[-3 (ae-am) x(1-x) > 0, 0 < x < 1 && 0 <= ae < am]];
Print["Determinante des Weinberg-Operators auf Rang-eins-Zweig: ", Factor[Det[coeff]]];
Print["Schwelleninvariante Auslese unter Multiplikation: ",
  FullSimplify[(z coeff)[[1, 1]]/Tr[z coeff] - p^2/(p^2 + q^2), z k != 0 && p^2 + q^2 > 0]];
