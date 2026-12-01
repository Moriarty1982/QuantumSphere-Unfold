(* k514c-Gegenprobe / H297, Nachtrag: V3 (Namen gedreht) und Forderung des Hauptkorpus an J. Wolfram Language, exakt.
   Ausgabe in k514c_gegenprobe_out.txt. Ganzes Skript in einem Aufruf (zustandsloser Kernel). *)
out = {}; say[x_] := AppendTo[out, x];
chk[name_, cond_] := say["[" <> If[TrueQ[cond], "ok", "FEHLER"] <> "] " <> name];
$Assumptions = Element[{e1, e2, e3, m1, m2, m3, th}, Reals] && 0 < bt < 1 && 0 < th < Pi;
ev = {e1, e2, e3}; mv = {m1, m2, m3};
inv[a_, b_] := Simplify[{(a . a - b . b)/(a . a + b . b), 2 a . b/(a . a + b . b)}];
e2v = (ev + mv)/Sqrt[2]; b2v = (ev - mv)/Sqrt[2];
chk["N1 Namen gedreht: (b_S', b_C') = (b_C, b_S)", Simplify[inv[e2v, b2v] - Reverse[inv[ev, mv]]] === {0, 0}];
er = {1, 0, 0}; br = {Cos[th], Sin[th], 0};
e3v = (er + br)/Sqrt[2]; b3v = (er - br)/Sqrt[2];
chk["N1 r70-Frames: E' senkrecht B', |B'|/|E'| = tan(th/2)", Simplify[e3v . b3v] === 0 && FullSimplify[Sqrt[b3v . b3v/(e3v . e3v)] - Tan[th/2]] === 0];
chk["N1 bei cos th = (1-x)/(1+x): tan(th/2) = beta", FullSimplify[Tan[ArcCos[(1 - bt^2)/(1 + bt^2)]/2] - bt, 0 < bt < 1] === 0];
chk["N1 J_B in neuen Namen: E' fest, B' -> -B'", Simplify[{(mv + ev)/Sqrt[2] - e2v, (mv - ev)/Sqrt[2] + b2v}] === {{0, 0, 0}, {0, 0, 0}}];
z = ev + I mv; s = Expand[z . z];
zj = ComplexExpand[I Conjugate[z]]; zt = ComplexExpand[Conjugate[z]];
chk["N2 J_B: s -> -Conjugate[s]", Simplify[Expand[zj . zj] + ComplexExpand[Conjugate[s]]] === 0];
chk["N2 T: s -> Conjugate[s]", Simplify[Expand[zt . zt] - ComplexExpand[Conjugate[s]]] === 0];
frames = {"R" -> {{1, 0, 0}, {0, 0, 0}}, "M" -> {{1, 0, 0}, {0, bt, 0}}, "P" -> {{1, 0, 0}, {0, 1, 0}}, "T" -> {{bt, 0, 0}, {0, 1, 0}}};
Do[Module[{a = f[[2, 1]], b = f[[2, 2]], k, r, u},
   u = (a . a + b . b)/2; k = (a + b)/2; r = (a - b)/2;
   chk["N3 " <> f[[1]] <> ": Kompensator-Port 1/2, Partner 1/2; behalten b = (0,1), entfernt b = (0,-1)",
    Simplify[k . k/u] === 1/2 && Simplify[r . r/u] === 1/2 && inv[k, k] === {0, 1} && inv[r, -r] === {0, -1}]], {f, frames}];
say["Fehlerzeilen: " <> ToString[Count[out, s_String /; StringStartsQ[s, "[FEHLER]"]]] <> ", ok-Zeilen: " <> ToString[Count[out, s_String /; StringStartsQ[s, "[ok]"]]]];
StringRiffle[out, "\n"]
