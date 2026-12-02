(* k580b: unabhaengige Gegenprobe zu H353 (Wolfram Language, ein Aufruf). Eigene Kurve (400 Stuetzstellen, Hals 30), eigenes chi-Raster (121 Werte). *)
Print["Teil A: ", FullSimplify[Solve[2 Pi/Log[3] == Pi/b, b]], "; 2Pi/Log[3] = ", N[2 Pi/Log[3], 10], "; Pi/0.5494056 = ", N[Pi/0.5494056, 10], "; rel = ", N[(2 Pi/Log[3])/(Pi/0.5494056) - 1]];
c = N[1/Sqrt[2]]; a = {0., c, c}; e1 = {1., 0, 0}; e2 = Cross[a, e1];
p[t_] := {Cos[Pi/4 t^3] Cos[Pi/2 t], Cos[Pi/4 t^3] Sin[Pi/2 t], Sin[Pi/4 t^3]};
psA = -ArcTan[3/Sqrt[2.]]; hals = 0.3; tau = 2 Pi + 2 psA;
ts = N[Range[-1 + 10^-4, 1 - 10^-4, 2/400]];
unwrap[l_] := FoldList[#1 + Mod[#2 - #1 + Pi, 2. Pi] - Pi &, First[l], Rest[l]];
sv = (p[#] . a) & /@ ts; psiv = unwrap[ArcTan[p[#] . e1, p[#] . e2] & /@ ts];
phis = (Pi - hals/2) sv; psis = psiv + tau (sv + 1)/2;
fh = N[Rest[Subdivide[Pi - hals/2, Pi + hals/2, 30]]];
ph = Join[phis, fh]; ps = Join[psis, ConstantArray[Last[psis], Length[fh]]];
Print["Windung: phi ", N[(Last[ph] - First[ph])/Degree], " Grad, psi ", N[(Last[ps] - First[ps])/Degree], " Grad"];
dd[chi_] := Module[{X, T, H, ds, ca},
  X = Transpose[{Cos[chi] Cos[ph], Cos[chi] Sin[ph], Sin[chi] Cos[ps], Sin[chi] Sin[ps]}];
  T = Differences[X]; X = Most[X];
  H = Transpose[{-Cos[chi] Sin[Most[ph]], Cos[chi] Cos[Most[ph]], -Sin[chi] Sin[Most[ps]], Sin[chi] Cos[Most[ps]]}];
  ds = Norm /@ T; ca = Abs[MapThread[Dot, {T, H}]]/(ds (Norm /@ H));
  Total[ArcCos[Clip[ca, {-1, 1}]] ds]/Total[ds]/Degree];
chis = N[Subdivide[0.002, Pi/2 - 0.002, 120]]; dv = dd /@ chis;
mins = Select[Range[2, Length[dv] - 1], dv[[#]] < dv[[# - 1]] && dv[[#]] < dv[[# + 1]] &];
Print["D(chi): Rand ", NumberForm[First[dv], 4], " / ", NumberForm[Last[dv], 4], " Grad, Maximum ", NumberForm[Max[dv], 4], " Grad bei chi = ", NumberForm[chis[[Ordering[dv, -1][[1]]]], 4], "; innere Minima: ", Length[mins]];
Print["D(arcsin beta_sym) = ", NumberForm[dd[ArcSin[0.5494056]], 4], " Grad; D(arcsin 1/sqrt3) = ", NumberForm[dd[ArcSin[1/Sqrt[3.]]], 4], " Grad"];
