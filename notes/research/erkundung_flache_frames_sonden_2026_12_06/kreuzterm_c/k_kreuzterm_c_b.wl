(* Erkundung „C/t³ im Kreuzterm“: Integrale der ersten Ordnung geschlossen (Ci/Si) und Zahlenkontrolle gegen Python-Quadratur *)
ic = Integrate[Cos[2 x]/(a + x)^3, {x, 0, s}, Assumptions -> a > 0 && s > 0];
is = Integrate[Sin[2 x]/(a + x)^3, {x, 0, s}, Assumptions -> a > 0 && s > 0];
Print["Ic = ", FullSimplify[ic, a > 0 && s > 0]];
Print["Is = ", FullSimplify[is, a > 0 && s > 0]];
Print["Kontrolle a = 1/2 + Pi/2, s = Pi/2: Ic = ", N[ic /. {a -> 1/2 + Pi/2, s -> Pi/2}, 12], ", Is = ", N[is /. {a -> 1/2 + Pi/2, s -> Pi/2}, 12]];
Print["Kontrolle a = 1/2, s = Pi/2: Ic = ", N[ic /. {a -> 1/2, s -> Pi/2}, 12], ", Is = ", N[is /. {a -> 1/2, s -> Pi/2}, 12]];
