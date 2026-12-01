ClearAll[b, a, c, x, x0, f, p, q];
x[b_] := (1 + b^2)/(1 - b^2);
f[b_] := a x[b] + c x[b]^2;
p[b_] := {{1, b}, {b, b^2}}/(1 + b^2);
q = {{0, 0}, {0, 1}};
Print["X': ", Factor[D[x[b], b]]];
x0 = -a/(2 c);
Print["V - V_min minus c (X-X0)^2: ",
  FullSimplify[f[b] + a^2/(4 c) - c (x[b] - x0)^2, 0 <= b < 1 && c > 0]];
Print["Projektorrest: ", FullSimplify[p[b].p[b] - p[b], Element[b, Reals]]];
Print["Projektorgewicht: ", Tr[q.p[b]]];
Print["Differenz H9 minus Projektorgewicht: ", Factor[b^2 - Tr[q.p[b]]]];
Print["X, Projektorgewicht, H9, Flavour-Amplitudenverhaeltnis: ",
  N[{x[b], Tr[q.p[b]], b^2, b/Sqrt[1 - b^2]} /. b -> 5494056/10000000, 12]];
