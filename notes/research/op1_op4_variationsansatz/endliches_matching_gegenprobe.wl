ClearAll[ae, am, p, q, m, f, ell, a, n, k, shift, x, r, logscale, jump];
a = DiagonalMatrix[{ae, am}];
n = Outer[Times, {p, q}, {p, q}];
k = n/m;
Print["Richtung des Weinberg-Terms, Rest: ", Expand[n.k - Tr[n] k]];
shift = -Tr[n] (1+2 ell) a/2 + (5+6 ell) (n.a + a.n)/8;
projectorShift = {{0, shift[[1,2]]}, {shift[[2,1]], 0}}/(ae-am);
Print["Endlicher Sprung, Formelrest: ", Factor[(Tr[projectorShift.n]/Tr[n] /. ell -> 0) -
  5 (ae+am) p^2 q^2/(4 (ae-am)(p^2+q^2))]];
jump = (5+12 logscale)/4 Tr[n] (ae+am)/(ae-am) x (1-x);
flowAbove = -3 x (1-x) (ae-am + Tr[n] (ae+am)/(ae-am));
flowBelow = -3 x (1-x) (ae-am);
Print["Rest der Schwellen-Skalenkontrolle: ", Factor[flowAbove - flowBelow + D[jump, logscale]]];
Print["Vorzeichen des endlichen Sprungs negativ: ", FullSimplify[(jump /. logscale -> 0) < 0,
  0 <= ae < am && 0 < x < 1 && p^2+q^2 > 0 && Element[{p,q}, Reals]]];
