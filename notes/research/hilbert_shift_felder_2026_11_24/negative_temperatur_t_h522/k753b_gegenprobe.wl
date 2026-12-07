(* k753b: Gegenprobe zu H522 (Wolfram Language). Ausgabe in k753b_out.txt *)
m = {{0, -I, 0}, {I, 0, 0}, {0, 0, 0}}; c = DiagonalMatrix[{1, -1, 0}]/4;
jets[cd_, cr_, t_] := Module[{u, h, ud, udd, tr},
   u = {{Cos[x], 0}, {Exp[I f] Sin[x], 0}, {0, 1}}; h = m + cd/t^3; ud = -I h . u; udd = -I ((-3 cd/t^4) . u + h . ud);
   tr[a_] := ComplexExpand[Re[Tr[a]]];
   Simplify[{tr[ConjugateTranspose[u] . cr . u] , 2 tr[ConjugateTranspose[u] . cr . ud], 2 (tr[ConjugateTranspose[ud] . cr . ud] + tr[ConjugateTranspose[u] . cr . udd])}, Element[{x, f}, Reals]]];
hh[{j_, jd_, jdd_}, t_] := {(jd/j - 1/t)/3, (jdd/j - (jd/j)^2 + 1/t^2)/3};
jm = jets[c, c, 1/2]; j1 = jets[c, -c, 1/2]; j2 = jets[-c, -c, 1/2];
Print["M  J,J',J'' = ", jm]; Print["T1 J,J',J'' = ", j1]; Print["T2 J,J',J'' = ", j2];
hm = hh[jm, 1/2]; h1 = hh[j1, 1/2]; h2 = hh[j2, 1/2];
Print["T1 - M unter chi->Pi/2-chi, phi->Pi-phi: ", Simplify[(h1 /. {x -> Pi/2 - x, f -> Pi - f}) - hm]];
Print["T1 - M unter chi->Pi/2-chi, phi->-phi:   ", Simplify[(h1 /. {x -> Pi/2 - x, f -> -f}) - hm]];
Print["T1 - M unter chi->Pi/2-chi, phi->phi+Pi: ", Simplify[(h1 /. {x -> Pi/2 - x, f -> f + Pi}) - hm]];
Print["T2 - M unter chi->Pi/2-chi, phi->Pi-phi: ", Simplify[(h2 /. {x -> Pi/2 - x, f -> Pi - f}) - hm]];
Print["T2 - M unter chi->Pi/2-chi, phi->-phi:   ", Simplify[(h2 /. {x -> Pi/2 - x, f -> -f}) - hm]];
share[h_, lo_, hi_] := Module[{fn, v, acc},
   fn = Compile[{{x, _Real}, {f, _Real}}, Evaluate[h]];
   v = Flatten[Table[fn[lo + (hi - lo) i/800., 2 Pi k/1600.], {i, 1, 799}, {k, 0, 1599}], 1];
   acc = Select[v, #[[1]] > 0 && #[[2]] + #[[1]]^2 > 0 &];
   {N[Length[acc]/Length[v]], N[Count[acc, w_ /; w[[2]] > 0]/Length[acc]]}];
Print["Gitter M : ", share[hm, 0, Pi/4]]; Print["Gitter T1: ", share[h1, Pi/4, Pi/2]]; Print["Gitter T2: ", share[h2, Pi/4, Pi/2]];
d[e_] := -2 Log[Tanh[e]]/(Cosh[e] (-(1/(1 + Tanh[e]^2)) Log[1/(1 + Tanh[e]^2)] - (Tanh[e]^2/(1 + Tanh[e]^2)) Log[Tanh[e]^2/(1 + Tanh[e]^2)]));
Print["K2c Delta/m bei eta = 0.1, 0.5, 1, 2: ", d /@ {0.1, 0.5, 1., 2.}];
