(* k546b: unabhaengige Gegenprobe zu k546 (H323).  Empfindlichkeiten symbolisch, Epochen und Drift unabhaengig gerechnet. *)
b0 = 0.5494056410`20; gL[b_] := (1 + b^2)/(1 - b^2);
sin2[b_] := 1/(1 + gL[b]^2); cosW[b_] := gL[b]/Sqrt[1 + gL[b]^2]; s2t[b_] := 2 gL[b]/(1 + gL[b]^2);
sens[f_] := FullSimplify[b D[Log[f[b]], b], 0 < b < 1];
Print["A gamma_L: ", sens[gL], " = ", N[sens[gL] /. b -> b0, 8]];
Print["A cos theta_W: ", sens[cosW], " = ", N[sens[cosW] /. b -> b0, 8]];
Print["A sin^2 theta_W: ", sens[sin2], " = ", N[sens[sin2] /. b -> b0, 8]];
Print["A sin 2theta_W: ", sens[s2t], " = ", N[sens[s2t] /. b -> b0, 8]];
Print["A artanh: ", N[(b D[Log[ArcTanh[b]], b]) /. b -> b0, 8]];
Print["A Rest sin^2: ", FullSimplify[sens[sin2] + 2 (4 b^2/(1 - b^4)) cosW[b]^2, 0 < b < 1],
  "; Rest sin 2theta: ", FullSimplify[sens[s2t] + (4 b^2/(1 - b^4)) (gL[b]^2 - 1)/(gL[b]^2 + 1), 0 < b < 1]];
(* H102 *)
gs = Log[2]/(Pi Sqrt[3]); me = 0.51099895`20; mmu = 105.6583755`20;
mt[bv_?NumericQ] := Module[{th = (Pi/4 - gL[bv] gs/2)/3, m, r},
  m[rr_] := Sort[N[Table[(1 + 2 Sqrt[rr] Cos[th + 2 Pi k/3])^2, {k, 0, 2}], 20]];
  r = rr /. FindRoot[m[rr][[1]]/m[rr][[2]] == me/mmu, {rr, 0.5`20, 0.49`20, 0.52`20}, WorkingPrecision -> 20];
  m[r][[3]]/m[r][[2]] mmu];
Print["A m_tau: ", N[mt[b0], 8], " MeV; Empfindlichkeit ", N[(Log[mt[b0 (1 + 10^-5)]] - Log[mt[b0 (1 - 10^-5)]])/(2 10^-5), 7]];
(* Kosmologie *)
om = N[b0^2]; or = 9.1*^-5; ol = 1 - om - or; h0 = 67.4/3.0856775814914*^19*3.15576*^7;
ee[z_] := Sqrt[om (1 + z)^3 + or (1 + z)^4 + ol];
age[z_?NumericQ] := NIntegrate[1/(a h0 ee[1/a - 1]), {a, 0, 1/(1 + z)}, PrecisionGoal -> 10, MaxRecursion -> 30];
t0m = age[0]; tau[z_] := age[z]/t0m;
zok = z /. FindRoot[tau[z] == 1 - 1.8/13.8, {z, 0.1, 0.2}];
Print["B Modellalter ", t0m/10^9, " Mrd. Jahre; H0 t0 = ", h0 t0m, "; z(Oklo) = ", zok];
Print["B t/t0: ", {tau[zok], tau[1], tau[2], tau[3], tau[1100], tau[4*^8]}];
g1[z_] := Sqrt[om (1 + z)^3]/ee[z]; a3 = ArcTanh[N[b0]]; g3[z_] := Tanh[a3 tau[z]]; g4[z_] := N[b0] tau[z]; g5[z_] := N[b0]/tau[z];
zs = {zok, 1, 2, 3, 1100, 4*^8};
Print["B G1: x = ", -h0 t0m (3 - 3 om - 4 or)/2, "; beta: ", g1 /@ zs];
Print["B G3: x = ", a3 (1 - b0^2)/b0 // N, "; beta: ", g3 /@ zs];
Print["B G4: beta: ", g4 /@ zs];
Print["B G5: beta: ", g5 /@ zs, "; beta = 1 bei z = ", z /. FindRoot[g5[z] == 1, {z, 0.5, 0.8}]];
Print["B G2 Zusatz: x = ", Log[N[b0]/0.527]/Log[1/tau[1100]]];
(* Drift *)
d[f_, bz_] := Log[f[bz]] - Log[f[N[b0]]];
sA = N[sens[sin2] /. b -> b0]; sV = N[sens[s2t] /. b -> b0]; t0 = 13.8*^9;
Print["C S1 Uhren (1/Jahr): G1 ", sA (-h0 t0m (3 - 3 om - 4 or)/2)/t0, "; G3 ", sA N[a3 (1 - b0^2)/b0]/t0, "; G4 ", sA/t0];
Print["C S1 alpha: G1 ", d[sin2, g1[#]] & /@ zs, "; G3 ", d[sin2, g3[#]] & /@ zs, "; G4 ", d[sin2, g4[#]] & /@ zs, "; G5 Oklo ", d[sin2, g5[zok]], "; G2 CMB ", d[sin2, 0.527]];
Print["C S3 Uhren mu (1/Jahr): G1 ", -sV (-h0 t0m (3 - 3 om - 4 or)/2)/t0, "; G3 ", -sV N[a3 (1 - b0^2)/b0]/t0, "; G4 ", -sV/t0];
Print["C S3 ln v: G1 ", d[s2t, g1[#]] & /@ zs, "; G3 ", d[s2t, g3[#]] & /@ zs, "; G4 ", d[s2t, g4[#]] & /@ zs, "; G2 CMB ", d[s2t, 0.527]];
Print["D S1: Uhren |x| < ", 1*^-17 t0/Abs[sA], "; Oklo (linear) |x| < ", 1*^-7/Abs[sA Log[tau[zok]]]];
Print["D S3: Uhren |x| < ", 1*^-16 t0/Abs[sV], "; Quasar z=3 (linear) |x| < ", 1*^-5/Abs[sV Log[tau[3]]]];
Print["E Zaehlpostulat: ", bb /. FindRoot[Sum[2^(1 - gL[bb] Sqrt[k (k + 2)/3]), {k, 1, 300}] == 1, {bb, 0.55}, WorkingPrecision -> 15],
  "; Fensterbreite d ln beta = ", Log[0.549784/0.549074], "; Zeitspanne bei |x| = 1: ", Log[0.549784/0.549074] t0/10^6, " Mio. Jahre"];
