(* Gegenprobe Punkt 48: 3*Hdot(t0) in der Familie u1 = (cos x, e^{i f} sin x, 0), u2 = e3 *)
cm = DiagonalMatrix[{1,-1,0}]/4; mm = {{0,-I,0},{I,0,0},{0,0,0}};
uu = {{Cos[x], 0}, {Exp[I f] Sin[x], 0}, {0, 1}};
h = mm + cm/t^3; ud = -I h.uu; udd = -I ((-3 cm/t^4).uu + h.ud);
re[e_] := FullSimplify[ComplexExpand[Re[e]], Assumptions -> {x \[Element] Reals, f \[Element] Reals, t > 0}];
j0 = re[Tr[ConjugateTranspose[uu].cm.uu]]; j1 = re[2 Tr[ConjugateTranspose[uu].cm.ud]]; j2 = re[2 (Tr[ConjugateTranspose[ud].cm.ud] + Tr[ConjugateTranspose[uu].cm.udd])];
Print["J, J', J'': ", {j0, j1, j2}];
hd3 = j2/j0 - (j1/j0)^2 + 1/t^2;
form = -4 + Sin[2 x] Sin[f]/(Cos[2 x] t^3) - 4 Sin[2 x]^2 Cos[f]^2/Cos[2 x]^2 + 1/t^2;
Print["3Hdot - Formel: ", FullSimplify[hd3 - form, Assumptions -> {x \[Element] Reals, f \[Element] Reals, t > 0}]];
Print["Original bei t0 (Faktor): ", Factor[Simplify[form /. {x -> ArcCos[2/Sqrt[6]], f -> 3 Pi/4}]]];
