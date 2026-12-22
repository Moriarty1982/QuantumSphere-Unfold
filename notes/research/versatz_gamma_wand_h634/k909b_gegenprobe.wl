(* k909b  Wolfram-Gegenprobe zu k909 (Test H634). Unabhaengig neu aufgesetzt; liest keine Datei von k909.
   Teil d: nicht Matrix-Diagonalisierung mit eighe, sondern Wurzeln des charakteristischen Polynoms von M.
   Nullmodell p (numpy-Zufallszahlen) wird nicht nachgerechnet; statt dessen die exakte Laenge der Vereinigung der Fenster / 0,01. *)
Module[{wp = 40, me, mmu, mtau, sme, smmu, smtau, gT, gam, gW, gZ, gS, bW, xW, xZ, x9, ratios, emu, G1, s1, vals, errs, sig, pr,
  meas, pts, br, fit3, G2, s2, th, r2, mt, etaX, q, xs, trials, cand, stats, kap, tm, e1m, e2m, mat, model, xm, sx, der},
 {me, mmu, mtau} = {51099895/10^8, 1056583755/10^7, 177693/100};
 {sme, smmu, smtau} = {15/10^11, 23/10^7, 9/100};
 vals = {me, mmu, mtau}; errs = {sme, smmu, smtau};
 pr[n_, v_] := Print[n <> " = " <> ToString[v, CForm]];
 gT = Log[2]/(Pi Sqrt[3]); gam[b_] := (1 + b^2)/(1 - b^2) gT; bW = Log[3]/2;
 gW = N[gam[bW], wp]; gZ = N[gam[5494056410/10^10], wp]; gS = N[gam[549417509080936/10^15], wp];
 xW = gW/6; xZ = gZ/6; x9 = N[Pi/12 - 2/9, wp];
 pr["gamma_W", N[gW, 18]]; pr["x_W", N[xW, 18]]; pr["x_Z", N[xZ, 18]]; pr["x_9", N[x9, 18]];
 ratios[r_, t_] := Module[{m = Sort[Table[N[(1 + 2 Sqrt[r] Cos[t + 2 Pi i/3])^2, wp], {i, 0, 2}]]}, m/m[[2]]];
 emu[m_] := Module[{tt}, tt /. FindRoot[Module[{s = Table[(1 + Sqrt[2] Cos[tt + 2 Pi i/3])^2, {i, 0, 2}]},
      (* e = Index 1, mu = Index 2 bei theta ~ 0.222 *) s[[2]] - (m[[1]]/m[[2]]) s[[3]]], {tt, 2222/10^4}, WorkingPrecision -> 35, AccuracyGoal -> 28]];
 sig[f_, sc_] := Sqrt[Sum[Module[{h = errs[[i]] sc[[i]] UnitVector[3, i]}, ((f[vals + h] - f[vals - h])/(2 sc[[i]]))^2], {i, 3}]];
 G1 = N[Pi/12, 35] - emu[vals];
 s1 = sig[N[Pi/12, 35] - emu[#] &, {1000, 1000, 1}];
 pr["G1", N[G1, 16]]; pr["sigma1", N[s1, 10]]; pr["z1", N[(G1 - xW)/s1, 12]];
 meas = {{mmu/me, mmu/me Sqrt[(smmu/mmu)^2 + (sme/me)^2]}, {mtau/me, mtau/me Sqrt[(smtau/mtau)^2 + (sme/me)^2]},
   {mtau/mmu, mtau/mmu Sqrt[(smtau/mtau)^2 + (smmu/mmu)^2]}};
 pts = {{"Z3", G1}, {"xW", xW}, {"xZ", xZ}, {"x9", x9}};
 br[x_] := Module[{m = Sort[Table[N[(1 + Sqrt[2] Cos[Pi/12 - x + 2 Pi k/3])^2, 35], {k, 0, 2}]]}, {m[[2]]/m[[1]], m[[3]]/m[[1]], m[[3]]/m[[2]]}];
 Do[Module[{r = br[p[[2]]], nm = {"mue", "taue", "taumu"}},
    Do[pr["a_" <> p[[1]] <> "_" <> nm[[j]], N[r[[j]], 16]]; pr["za_" <> p[[1]] <> "_" <> nm[[j]], N[(r[[j]] - meas[[j, 1]])/meas[[j, 2]], 10]], {j, 3}]], {p, pts}];
 (* b *)
 fit3[m_] := Module[{s = N[Sqrt[{m[[3]], m[[1]], m[[2]]}], 50], mu, c}, mu = Total[s]/3; c = Sum[s[[k + 1]] Exp[-2 Pi I k/3], {k, 0, 2}]/3/mu; {Arg[c], Abs[c]^2}];
 G2 = N[Pi/12, 40] - fit3[vals][[1]]; s2 = sig[N[Pi/12, 40] - fit3[#][[1]] &, {1, 1, 1}];
 pr["G2", N[G2, 16]]; pr["sigma2", N[s2, 10]]; pr["z2", N[(G2 - xW)/s2, 12]];
 th = N[(Pi/4 - gW/2)/3, 40];
 r2 = rr /. FindRoot[(1 + 2 Sqrt[rr] Cos[th + 2 Pi/3])^2 == (me/mmu) (1 + 2 Sqrt[rr] Cos[th + 4 Pi/3])^2, {rr, 1/2}, WorkingPrecision -> 35, AccuracyGoal -> 28];
 mt = (1 + 2 Sqrt[r2] Cos[th])^2/(1 + 2 Sqrt[r2] Cos[th + 4 Pi/3])^2 mmu;
 pr["mtau_W", N[mt, 15]]; pr["z_mtau_W", N[(mt - mtau)/smtau, 12]]; pr["dK_H102_W", N[(1 + 2 r2)/3 - 2/3, 10]];
 (* c *)
 etaX = Log[3]/2;
 q = {1, 1/2, 2, 1/3, 3, 1/4, 4, 1/6, 6, 2/3, 3/2};
 xs = {etaX, Tanh[etaX], Exp[-2 etaX], ArcSin[Tanh[etaX]], etaX^2, etaX/Pi, Log[2], Log[2]/Pi, Log[3]/Pi, Log[3]/(Pi Sqrt[3]), Log[2]/(Pi Sqrt[3]), 2/3};
 trials = Join[Flatten[Table[{a b, Pi/2 - 2 a b}, {a, q}, {b, xs}]], {gZ, gW, gS}];
 Print["Versuche = ", Length[trials]];
 cand = Sort[N[trials/6, 40]];  (* N vor Sort *)
 cand = First /@ Split[cand, Abs[#1 - #2] < 10^-25 &];
 pr["n_distinct", Length[cand]];
 Print["15 naechste an G1 (x, x - G1): ", Map[{N[#, 16], N[# - G1, 5]} &, Take[SortBy[cand, Abs[# - G1] &], 15]]];
 stats[lab_, z_] := Module[{w = Abs[xW - z], iv},
   pr["w_" <> lab, N[w, 12]]; pr["N_" <> lab, Count[cand, c_ /; Abs[c - z] <= w (1 + 10^-25)]];
   Print["naechster Kandidat " <> lab <> " = ", N[First[SortBy[cand, Abs[# - z] &]], 16]];
   iv = IntervalUnion @@ (Interval[{Max[# - w, 35/1000], Min[# + w, 45/1000]}] & /@ Select[cand, # + w >= 35/1000 && # - w <= 45/1000 &]);
   pr["p_exakt_" <> lab, N[Total[(#[[2]] - #[[1]]) & /@ (List @@ iv)]/(1/100), 8]]];
 stats["G1", G1]; stats["G2", G2];
 (* d *)
 tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
 e1m = I {{0, -1, 0}, {1, 0, 1}, {0, -1, 0}}/2;
 e2m = I {{0, 1, 0}, {-1, 0, 1}, {0, -1, 0}}/(2 Sqrt[3]) - I {{0, 0, 1}, {0, 0, 0}, {-1, 0, 0}}/Sqrt[3];
 model[x_?NumericQ, var_] := Module[{k, a, rho, d, m, lam, ev, c},
   k = (2/3) 6 Sqrt[2/3] Sin[x/2]; a = -Pi/6 - x/2; rho = If[var === "VM", Sqrt[1 - k^2/3], 1]; d = Pi/12 - x + 2 Pi/3;
   m = N[IdentityMatrix[3] + rho/Sqrt[2] (Exp[I d] tm + Exp[-I d] tm . tm) + k (Cos[a] e1m + Sin[a] e2m), 45];
   c = CharacteristicPolynomial[m, lam];
   ev = SortBy[Re[lam /. NSolve[c == 0, lam, WorkingPrecision -> 35]], Abs];
   {ev[[2]]^2/ev[[1]]^2, ev[[3]]^2/ev[[2]]^2}];
 mu1[x_?NumericQ, var_] := model[x, var][[1]];  (* sonst greift [[1]] auf das unausgewertete model[xx, v] *)
 Do[Do[Module[{r = model[p[[2]], v]},
     pr["d_" <> v <> "_" <> p[[1]] <> "_mue", N[r[[1]], 16]]; pr["zd_" <> v <> "_" <> p[[1]] <> "_mue", N[(r[[1]] - meas[[1, 1]])/meas[[1, 2]], 10]];
     pr["d_" <> v <> "_" <> p[[1]] <> "_taumu", N[r[[2]], 16]]; pr["zd_" <> v <> "_" <> p[[1]] <> "_taumu", N[(r[[2]] - meas[[3, 1]])/meas[[3, 2]], 10]]], {p, pts}];
   xm = xx /. FindRoot[mu1[xx, v] == meas[[1, 1]], {xx, 41/1000, 42/1000}, Method -> "Secant", WorkingPrecision -> 25, AccuracyGoal -> 14, PrecisionGoal -> 18];
   der = (model[xm + 10^-8, v][[1]] - model[xm - 10^-8, v][[1]])/(2 10^-8);
   pr["xM_" <> v, N[xm, 16]]; pr["sxM_" <> v, N[meas[[1, 2]]/Abs[der], 8]], {v, {"VM", "VC"}}];
]
