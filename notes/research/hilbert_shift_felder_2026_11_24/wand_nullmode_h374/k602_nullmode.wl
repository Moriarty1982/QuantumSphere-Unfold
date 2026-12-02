(* H374 / k602, Hauptrechnung in Wolfram Language: Wand zu M als phi^4-Wand mit Nullmode. *)
ClearAll["Global`*"];
say[l_, v_] := Print[l, " = ", ToString[v, InputForm]];
say["WL", $Version];
(* A. phi^4: V = lam (phi^2 - 1)^2, Kink tanh(x/w), w = 1/Sqrt[2 lam] *)
V[p_] := lam (p^2 - 1)^2;
w = 1/Sqrt[2 lam]; phiK = Tanh[x/w];
say["A: BPS phi' = Sqrt[2V] erfuellt", Simplify[D[phiK, x] - Sqrt[2 V[phiK]], Assumptions -> lam > 0 && Element[x, Reals]] == 0];
m2 = D[V[p], {p, 2}] /. p -> 1;
say["A: m^2 = V''(1)", m2];
fl[f_] := -D[f, {x, 2}] + (D[V[p], {p, 2}] /. p -> phiK) f;
z0 = Sech[x/w]^2; z1 = Sech[x/w] Tanh[x/w];
say["A: Nullmode sech^2: Eigenwert", FullSimplify[fl[z0]/z0, Assumptions -> lam > 0]];
say["A: Formmode sech tanh: Eigenwert / m^2", FullSimplify[(fl[z1]/z1)/m2, Assumptions -> lam > 0]];
say["A: Nullmode proportional phiK'", FullSimplify[D[phiK, x]/z0, Assumptions -> lam > 0]];
say["A: Potential an Unendlich / m^2 (Kontinuumsgrenze)", Limit[(D[V[p], {p, 2}] /. p -> phiK)/m2, x -> Infinity, Assumptions -> lam > 0]];
(* B. Dreiteilung *)
gNull = {{0, 1}, {0, 0}}; gForm[om_] := {{0, 1}, {-om^2, 0}}; gSpiegel = {{0, 1}, {1, 0}};
say["B: Lage X: Erzeuger in (X, Xdot) quadriert", gNull.gNull];
say["B: Formmode: Erzeuger quadriert (omega^2 = 3/4 m^2)", gForm[om].gForm[om]];
say["B: Profil: (a,b)' = gSpiegel.(a,b) => phi = b/a erfuellt phi' = 1 - phi^2",
  Simplify[Module[{a = Cosh[s], b = Sinh[s]}, D[b/a, s] - (1 - (b/a)^2)]] == 0 && gSpiegel.gSpiegel == IdentityMatrix[2]];
say["B: Fluesse: exp(s gNull) linear, exp(s gSpiegel) cosh/sinh", {MatrixExp[s gNull], MatrixExp[s gSpiegel]}];
(* C. Werte an der Wand *)
km = 400; ks = Range[1, km];
gam[a_] := x /. FindRoot[Total[2^(1 - x a)] - 1, {x, 1.9}, WorkingPrecision -> 30];
gs = gam[N[(ks + 1)/2, 30]]; gc = gam[N[Sqrt[ks (ks + 2)/3], 30]];
korr = {0.549074, 0.549784};
Do[Module[{ph = 1/g}, say["C: Zaehlung gamma = " <> ToString[N[g, 8]] <> ": phi* = 1/gamma, Lage X*/w = artanh(phi*), im Korridor?",
    N[{ph, ArcTanh[ph], korr[[1]] <= ArcTanh[ph] <= korr[[2]]}, 10]]], {g, {gs, gc}}];
say["C: Lage bei phi* = 1/2 exakt", FullSimplify[ArcTanh[1/2] == Log[3]/2]];
say["C (nicht blind): omega_Form/m = Sqrt[3]/2 = Sech[(1/2) ln 3]", FullSimplify[Sqrt[3]/2 == Sech[Log[3]/2]]];
(* D. Sinus-Gordon *)
phiSG = 4 ArcTan[Exp[x]]; fSG = phiSG/Pi - 1;  (* Ordnungsparameter in (-1, 1) *)
say["D: SG-Kink erfuellt phi'' = sin phi (Rest an 7 Stellen, und FullSimplify)", {Max[Abs[Table[N[D[phiSG, {x, 2}] - Sin[phiSG] /. x -> t, 30], {t, -3, 3}]]], FullSimplify[D[phiSG, {x, 2}] - Sin[phiSG], Element[x, Reals]]}];
flSG[f_] := -D[f, {x, 2}] + Cos[phiSG] f;
say["D: SG-Nullmode phi': Eigenwert", FullSimplify[flSG[D[phiSG, x]]/D[phiSG, x]]];
say["D: SG-Potential 1 - 2 sech^2 (eine gebundene Mode, keine Formmode)", FullSimplify[Cos[phiSG] - (1 - 2 Sech[x]^2)] == 0];
xh = x /. First[Solve[fSG == 1/2 && x > 0, x, Reals]];
say["D: SG Lage bei f = 1/2 (eigene Einheit), mit Anschluss Steigung 1 in der Mitte", N[{xh, xh (D[fSG, x] /. x -> 0)}, 10]];
say["D: im Korridor?", Map[korr[[1]] <= # <= korr[[2]] &, N[{xh, xh (D[fSG, x] /. x -> 0)}]]];
