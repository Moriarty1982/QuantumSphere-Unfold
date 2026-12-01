(* Independent Wolfram cross-check of the MMA recipe lep.h227-masses (qam/recipes/h227_masses.py).
   Re-implements H227 (k441) with the branch choice of r76.9 (H245, k462) at 30 digits; error propagation by
   30-digit central differences with steps 1e-8 / 1e-9 (the recipe uses double precision and steps 1e-6 / 1e-5 relative).  Run: wolframscript -file h227_masses_gegenprobe.wl
   Output kept in h227_masses_gegenprobe_out.txt.  Rule: N before Sort. *)
prec = 30;
a = Sqrt[2];
(* inputs as exact rationals (the recipe's default strings), then 30 digits *)
x0 = N[395773407/10^10, prec];
me = N[51099895/10^8, prec]; dm31 = N[2511/10^6, prec];
s12 = N[307/1000, prec]; s13 = N[22/1000, prec];
sx = N[78/10^8, prec]; sdm = N[205/10^7, prec];
rt[d_] := Table[1 + a Cos[d + 2 Pi k/3], {k, 0, 2}];
fund[d_] := Module[{e = Mod[d, 2 Pi/3]}, If[e > Pi/3, 2 Pi/3 - e, e]];
(* b^2 of N-hat as in k370/k462: roots sorted by modulus, c = smallest - 1 *)
b2[d_] := Module[{l = SortBy[N[rt[fund[d]], prec], Abs]}, ((l[[2]] - l[[3]])^2 - (l[[1]] - 1)^2)/8];
Print["closed form b^2 = cos d (cos d - Sqrt3 sin d)/2 on [0, pi/3]: max deviation on 301 points = ",
  ScientificForm[Max[Table[Abs[b2[d] - Cos[d] (Cos[d] - Sqrt[3] Sin[d])/2], {d, N[Range[0, 300] Pi/900, prec]}]], 3]];
okIm[d_] := Min[N[rt[d], prec]] >= -10^-12;
okRe[d_] := b2[d] >= -10^-12;
branchesAt[f_] := {Select[{{"pi/12-phi", Pi/12 - f}, {"pi/4+phi", Pi/4 + f}}, okIm[#[[2]]] &][[All, 1]],
                   Select[{{"pi/6-phi", Pi/6 - f}, {"pi/6+phi", Pi/6 + f}}, okRe[#[[2]]] &][[All, 1]]};
Do[Print["phi = ", f, ": admissible Im ", branchesAt[f][[1]], ", Re ", branchesAt[f][[2]]],
  {f, {x0, N[3/100, prec], N[-2/100, prec], N[-6/100, prec]}}];
Print["b^2 at pi/6 -+ x: ", N[b2[Pi/6 - x0], 6], " / ", N[b2[Pi/6 + x0], 6], " ; min root pi/4 + x: ", N[Min[rt[Pi/4 + x0]], 6]];

model[x_, d31_] := Module[{re, rn, qe, qn, scE, scN, m, u2, t},
  re = SortBy[N[rt[Pi/12 - x], prec], #^2 &]; rn = SortBy[N[rt[Pi/6 - x], prec], #^2 &];
  qe = re^2; qn = rn^2;
  scE = me/qe[[1]]; scN = Sqrt[d31/(qn[[3]]^2 - qn[[1]]^2)];
  m = scN qn;
  u2 = {(1 - s12) (1 - s13), s12 (1 - s13), s13}; t = u2 m;
  <|"re" -> re, "rn" -> rn, "Me" -> scE, "Mnu" -> scN, "mc" -> scE qe, "m" -> 1000 m, "sum" -> 1000 Total[m],
    "mbeta" -> 1000 Sqrt[Total[u2 m^2]], "mbbmax" -> 1000 Total[t], "mbbmin" -> 1000 Max[0, 2 Max[t] - Total[t]],
    "mbbsign" -> 1000 Abs[Total[Sign[rn] t]], "R" -> (qn[[2]]^2 - qn[[1]]^2)/(qn[[3]]^2 - qn[[1]]^2),
    "dm21" -> (m[[2]]^2 - m[[1]]^2), "Ke" -> Total[re^2]/Total[re]^2, "Kn" -> Total[rn^2]/Total[rn]^2,
    "KnAbs" -> Total[rn^2]/Total[Abs[rn]]^2|>];
o = model[x0, dm31];
Print["roots Im = ", N[o["re"], 10], " ; roots Re = ", N[o["rn"], 10]];
Print["charged masses (MeV) = ", N[o["mc"], 10], " ; M_e = ", N[o["Me"], 10], " MeV ; M_nu = ", N[1000 o["Mnu"], 10], " meV"];
Print["neutrino masses (meV) = ", N[o["m"], 10], " ; Sigma = ", N[o["sum"], 10]];
Print["m_beta = ", N[o["mbeta"], 10], " ; m_bb in [", N[o["mbbmin"], 10], ", ", N[o["mbbmax"], 10], "] ; Brannen sign reading = ", N[o["mbbsign"], 10]];
Print["R = ", N[o["R"], 10], " ; Delta m^2_21 = ", ScientificForm[N[o["dm21"], 8]], " eV^2"];
Print["K Im = ", N[o["Ke"], 15], " ; K Re signed = ", N[o["Kn"], 15], " ; K Re principal roots = ", N[o["KnAbs"], 12]];

(* symbolic check: K = 2/3 for every delta at a = Sqrt[2] *)
Print["K(delta) - 2/3 symbolic: ", FullSimplify[Total[rt[d]^2]/Total[rt[d]]^2 - 2/3]];

(* linear error propagation in x and Delta m^2_31 (30-digit central differences) *)
sig[key_, i_: 0] := Module[{f},
  f[xx_?NumericQ, dd_?NumericQ] := If[i == 0, model[xx, dd][key], model[xx, dd][key][[i]]];
  Sqrt[(sx (f[x0 + 10^-8, dm31] - f[x0 - 10^-8, dm31])/(2 10^-8))^2 +
       (sdm (f[x0, dm31 + 10^-9] - f[x0, dm31 - 10^-9])/(2 10^-9))^2]];
Print["sigma (meV), 30-digit central differences: Sigma ", N[sig["sum"], 6], " ; m1 ", N[sig["m", 1], 6], " ; m2 ", N[sig["m", 2], 6],
  " ; m3 ", N[sig["m", 3], 6], " ; m_beta ", N[sig["mbeta"], 6]];
(* the neutrino masses scale with Sqrt[Delta m^2_31], so this part is analytic *)
Print["sigma Sigma from Sqrt scaling alone: ", N[o["sum"] sdm/(2 dm31), 6], " meV"];

reg = {{"H227-sum-mnu", o["sum"], 2, "59.30"}, {"sigma", sig["sum"], 2, "0.24"},
  {"m1", o["m"][[1]], 3, "0.379"}, {"m1 sigma", sig["m", 1], 3, "0.002"},
  {"m2", o["m"][[2]], 3, "8.808"}, {"m2 sigma", sig["m", 2], 3, "0.036"},
  {"m3", o["m"][[3]], 2, "50.11"}, {"m3 sigma", sig["m", 3], 2, "0.20"},
  {"m_beta", o["mbeta"], 2, "8.87"}, {"m_beta sigma", sig["mbeta"], 2, "0.04"},
  {"m_bb min", o["mbbmin"], 2, "1.29"}, {"m_bb max", o["mbbmax"], 2, "4.00"}, {"m_bb sign", o["mbbsign"], 2, "3.49"}};
rows = Map[{#[[1]], ToString[NumberForm[N[#[[2]]], {10, #[[3]]}]], #[[4]]} &, reg];
Print["register v5.6.0 (r75.3) rounding: ", Map[#[[1]] <> " " <> #[[2]] <> (If[#[[2]] == #[[3]], " ok", " MISMATCH " <> #[[3]]]) &, rows]];
Print["ordering normal: ", (o["m"][[2]]^2 - o["m"][[1]]^2) < (o["m"][[3]]^2 - o["m"][[2]]^2),
  " ; all register rows reproduced: ", AllTrue[rows, #[[2]] == #[[3]] &]];
