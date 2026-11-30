(* k518b (Gegenprobe zu H301/k518): rotierendes Kondensat in Polarvariablen (Radius und Phase statt kartesischer Fluktuationen wie in k518),
   Energie-Impuls-Tensor aus dem Hintergrund, Ablesung aus M, zwoelf Vorhersagen. Wolfram Language, exakt/symbolisch, Zahlen mit 30 Stellen. *)
out = {};
pr[x__] := AppendTo[out, StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {x}]];
fmt[x_] := ToString[NumberForm[N[x, 14], 12]];

(* Konstanten *)
gL = g /. FindRoot[NSum[2^(1 - g Sqrt[k (k + 2)/3]), {k, 1, Infinity}, WorkingPrecision -> 40, NSumTerms -> 60] == 1, {g, 186/100}, WorkingPrecision -> 30];
beta = Sqrt[(gL - 1)/(gL + 1)]; eta = ArcTanh[beta];
mZ = 911880/10000; mW = 803692/10000; mH = 12520/100; vev = 2462196/10000;
pr["gamma_L = ", fmt[gL], ", beta_sym = ", fmt[beta], ", eta = ", fmt[eta]];

(* A: Boost eines Mediums p = w rho *)
rhoP = (rho + b^2 w rho)/(1 - b^2); flow = b (rho + w rho)/(1 - b^2);
pr["A1 w=-1: rho'-rho = ", Simplify[(rhoP /. w -> -1) - rho], ", Impulsdichte = ", Simplify[flow /. w -> -1]];
pr["A2 w=+1: rho'/rho - cosh 2eta = ", FullSimplify[(rhoP/rho /. {w -> 1, b -> Tanh[e]}) - Cosh[2 e]],
   ", Stroemungsanteil - tanh 2eta = ", FullSimplify[(flow/rhoP /. {w -> 1, b -> Tanh[e]}) - Tanh[2 e]]];

(* B1: Polarvariablen Phi = (v + eps h) Exp[I(-om t + eps th)]/Sqrt[2] *)
phi = (v + eps h[t, x]) Exp[I (-om t + eps th[t, x])]/Sqrt[2];
phc = (v + eps h[t, x]) Exp[-I (-om t + eps th[t, x])]/Sqrt[2];
lag = Simplify[D[phi, t] D[phc, t] - D[phi, x] D[phc, x] - m0^2 phi phc - lam (phi phc)^2];
l1 = Simplify[Coefficient[Series[lag, {eps, 0, 2}] // Normal, eps, 1] /. {Derivative[__][h][__] -> 0, Derivative[__][th][__] -> 0, h[__] -> 1}];
vsol = Solve[(l1 /. th[__] -> 0) == 0, lam][[1]];
pr["Hintergrund: lambda_0 = ", lam /. vsol, "  (lambda_0 v^2 = omega^2 - m0^2)"];
l2 = Coefficient[Normal[Series[lag, {eps, 0, 2}]], eps, 2] /. vsol;
el[f_] := D[l2, f[t, x]] - D[D[l2, D[f[t, x], t]], t] - D[D[l2, D[f[t, x], x]], x];
pw = {h -> Function[{t, x}, h0 Exp[-I en t + I k x]], th -> Function[{t, x}, th0 Exp[-I en t + I k x]]};
eqs = Simplify[{el[h], el[th]} /. pw /. Exp[_] -> 1];
mat = Simplify[{Coefficient[#, h0], Coefficient[#, th0]} & /@ eqs];
det = Factor[Det[mat]];
e2sol = Solve[(det /. en -> Sqrt[e2]) == 0, e2];
aa = 3 om^2 - m0^2;
ref = {k^2 + aa - Sqrt[aa^2 + 4 om^2 k^2], k^2 + aa + Sqrt[aa^2 + 4 om^2 k^2]};
pr["Dispersion (Polarvariablen): Reste gegen k^2 + A -+ sqrt(A^2 + 4 om^2 k^2): ",
   FullSimplify[Sort[e2 /. e2sol] - Sort[ref], Assumptions -> {om > m0 > 0, k > 0}] /. {x_ /; x === 0 -> 0}];
pr["  numerische Kontrolle (om=1, m0=3/10, k=7/10): ", Chop[N[Sort[e2 /. e2sol /. {om -> 1, m0 -> 3/10, k -> 7/10}] - Sort[ref /. {om -> 1, m0 -> 3/10, k -> 7/10}], 20]]];
cs2 = Simplify[SeriesCoefficient[ref[[1]], {k, 0, 2}], om > m0 > 0];
gap2 = Simplify[ref[[2]] /. k -> 0, om > m0 > 0];
pr["c_s^2 = ", cs2, ", m_gap^2 = ", gap2, ", k^4-Koeffizient von omega_-^2 = ", Simplify[SeriesCoefficient[ref[[1]], {k, 0, 4}], om > m0 > 0]];
sub = {m0 -> om Sqrt[2 - Cosh[2 e]]};
pr["mit m0^2 = om^2 (2 - cosh 2e): c_s^2 - tanh^2 e = ", FullSimplify[(cs2 /. sub) - Tanh[e]^2],
   "; m_gap^2 - (2 om cosh e)^2 = ", FullSimplify[(gap2 /. sub) - 4 om^2 Cosh[e]^2],
   "; 2 lambda_0 v^2 - (2 om sinh e)^2 = ", FullSimplify[(2 (om^2 - m0^2) /. sub) - 4 om^2 Sinh[e]^2]];
pr["skalenfrei: c_s^2 = ", cs2 /. m0 -> 0, "; m0^2/om^2 bei beta_sym = 2 - gamma_L = ", fmt[2 - gL]];

(* Energie-Impuls-Tensor des Hintergrunds, direkt aus dem Feld *)
bg = v Exp[-I om t]/Sqrt[2]; bgc = v Exp[I om t]/Sqrt[2];
kin = Simplify[D[bg, t] D[bgc, t]]; mas = Simplify[m0^2 bg bgc]; qua = Simplify[lam (bg bgc)^2 /. vsol];
rhoB = kin + mas + qua; pB = kin - mas - qua;
tt[ex_] := FullSimplify[ex /. m0 -> om Sqrt[2 - (1 + s^2)/(1 - s^2)], 0 < s < 1/Sqrt[3] && om > 0 && v > 0];
wB = tt[pB/rhoB];
listN = {"A1" -> tt[kin/rhoB], "A2" -> tt[mas/rhoB], "A3" -> tt[qua/rhoB], "A4" -> wB, "A6" -> FullSimplify[s (1 + wB)/(1 + wB s^2)],
   "A7" -> FullSimplify[1 - 3 wB], "A8" -> tt[pB/(rhoB + pB)], "A9" -> tt[(om^2 - m0^2)/om^2], "A10" -> tt[m0^2/om^2],
   "A11" -> tt[2 (om^2 - m0^2)/gap2], "V1" -> tt[Sqrt[gap2]/om], "V2" -> tt[Sqrt[gap2/(om^2 - m0^2)]], "V3" -> tt[Sqrt[gap2/(2 (om^2 - m0^2))]],
   "V4" -> tt[om/Sqrt[om^2 - m0^2]], "V5" -> FullSimplify[(1 + wB s^2)/(1 - s^2)], "V6" -> 1/Sqrt[1 - s^2], "V7" -> tt[(rhoB + pB)/(rhoB - pB)],
   "V8" -> FullSimplify[1/wB], "V10" -> tt[1 + 2 om^2/aa], "V11" -> tt[om^2/(om^2 - m0^2)]};
forms = {"beta" -> s, "beta^2" -> s^2, "1-beta^2" -> 1 - s^2, "1/beta" -> 1/s, "gamma" -> 1/Sqrt[1 - s^2], "gamma^2" -> 1/(1 - s^2),
   "1/gamma" -> Sqrt[1 - s^2], "gamma_L" -> (1 + s^2)/(1 - s^2), "1/gamma_L" -> (1 - s^2)/(1 + s^2), "tanh 2eta" -> 2 s/(1 + s^2),
   "e^eta" -> Sqrt[(1 + s)/(1 - s)], "e^-eta" -> Sqrt[(1 - s)/(1 + s)], "e^2eta" -> (1 + s)/(1 - s), "e^-2eta" -> (1 - s)/(1 + s)};
Do[
  With[{nm = it[[1]], ex = it[[2]]},
   hit = Select[forms, FullSimplify[ex - #[[2]], 0 < s < 1/Sqrt[3]] === 0 &][[All, 1]];
   pr[nm, " = ", ex, " = ", fmt[ex /. s -> beta], If[hit === {}, "", "  == " <> StringRiffle[hit, ", "]]]],
  {it, listN}];
shareB2 = Select[listN, StringStartsQ[#[[1]], "A"] && #[[1]] =!= "A11" && FullSimplify[#[[2]] - s^2, 0 < s < 1/Sqrt[3]] === 0 &][[All, 1]];
ratioGL = Select[listN, StringStartsQ[#[[1]], "V"] && FullSimplify[#[[2]] - (1 + s^2)/(1 - s^2), 0 < s < 1/Sqrt[3]] === 0 &][[All, 1]];
pr["H301b: Anteile == beta^2 (ausser A11): ", shareB2, "; Verhaeltnisse == gamma_L: ", ratioGL];
pr["w im zulaessigen Bereich 0 <= s^2 <= 1/3: w(0) = ", wB /. s -> 0, ", w(1/Sqrt3) = ", Simplify[wB /. s -> 1/Sqrt[3]], "  (w = 1 wird nicht erreicht)"];

(* B2: Landau-Geschwindigkeit und Ablesung aus M *)
wm[kk_, s_] := Sqrt[kk^2 + 2/(1 - s^2) - Sqrt[4/(1 - s^2)^2 + 4 kk^2]];
wp[kk_, s_] := Sqrt[kk^2 + 2/(1 - s^2) + Sqrt[4/(1 - s^2)^2 + 4 kk^2]];
pr["Landau: omega_-/k bei k = 10^-4, 1, 100: ", fmt[wm[10^-4, beta]/10^-4], ", ", fmt[wm[1, beta]], ", ", fmt[wm[100, beta]/100],
   "; d/dk (omega_-/k) > 0 bei k = 1/10, 1, 10: ", (D[wm[kk, beta]/kk, kk] /. kk -> #) > 0 & /@ {1/10, 1, 10}];
emin[s_] := Module[{sol}, sol = FindMinimum[(wp[kk, s] - s kk)/Sqrt[1 - s^2], {kk, 1}, WorkingPrecision -> 30]; sol[[1]]];
v9 = emin[beta]/(2/Sqrt[1 - beta^2]);
pr["V9 = E'_min/m_gap = ", fmt[v9], "; E'_min = ", fmt[emin[beta]], " omega"];
pr["V9 fuer s = 1/5, 7/20, 7/10: ", fmt[emin[1/5]/(2/Sqrt[1 - 1/25])], ", ", fmt[emin[7/20]/(2/Sqrt[1 - 49/400])], ", ", fmt[emin[7/10]/(2/Sqrt[1 - 49/100])]];
pr["  identisch mit einer Form: ", Select[forms, Abs[(#[[2]] /. s -> beta) - v9] < 10^-10 &][[All, 1]]];

(* D: zwoelf Vorhersagen *)
bare = {"R1" -> mZ, "R2" -> mW, "R3" -> Sqrt[2] mW, "R4" -> 2 mW};
mech = {"K-Ruhe" -> 1/beta, "K-aus-M" -> v9/beta, "G" -> Sqrt[gL]};
Do[pr[mc[[1]], " x ", br[[1]], ": m_H = ", fmt[mc[[2]] br[[2]]], " GeV (", ToString[NumberForm[N[100 (mc[[2]] br[[2]]/mH - 1)], {6, 2}]], " %)",
   If[Abs[mc[[2]] br[[2]]/mH - 1] <= 1/100, "  TREFFER", ""]], {mc, mech}, {br, bare}];
pr["kappa_lambda (naiv) = beta^2 = ", fmt[beta^2], "; Dispersionskoeffizient 2 - beta^2 = ", fmt[2 - beta^2]];
pr["E bei k = 1000 GeV: ", fmt[wp[1000/(mH/(2 Cosh[eta])), beta] mH/(2 Cosh[eta])], " gegen ", fmt[Sqrt[1000^2 + mH^2]]];
pr["E3: 2 - gamma_L = ", fmt[2 - gL], ", e^-2 = ", fmt[Exp[-2]], ", relativ ", ToString[N[Abs[Exp[-2]/(2 - gL) - 1], 4]]];
StringRiffle[out, "\n"]
