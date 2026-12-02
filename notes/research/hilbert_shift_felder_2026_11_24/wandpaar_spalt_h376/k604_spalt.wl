(* H376 / k604, Hauptrechnung in Wolfram Language: Wandpaar (Kink + Antikink) mit G-Masse in der H270-Gleichung laengs e8. *)
ClearAll["Global`*"];
say[l_, v_] := Print[l, " = ", ToString[v, InputForm]];
say["WL", $Version];
conj[x_] := Prepend[-Rest[x], First[x]];
cd[x_, y_] := If[Length[x] == 1, x y,
   Module[{h = Length[x]/2, a, b, c, d},
    {a, b} = {x[[;; h]], x[[h + 1 ;;]]}; {c, d} = {y[[;; h]], y[[h + 1 ;;]]};
    Join[cd[a, c] - cd[conj[d], b], cd[d, a] + cd[b, conj[c]]]]];
e[i_] := UnitVector[16, i + 1];
L8 = Transpose[Table[cd[e[8], e[j]], {j, 0, 15}]];
R8 = Transpose[Table[cd[e[j], e[8]], {j, 0, 15}]];
id = IdentityMatrix[16]; J = -L8.R8; G = -1/2 L8 - R8; Lam = L8.G;
(* A: Struktur *)
say["A: Lam = Gamma8 G symmetrisch, = 1/2 + J, Eigenwerte", {SymmetricMatrixQ[Lam], Lam == id/2 + J, Sort[Eigenvalues[Lam]]}];
say["A: Gamma8^T Gamma8 = 1, Gamma8^2 = -1", {Transpose[L8].L8 == id, L8.L8 == -id}];
(* D = Gamma8 (d - m Lam), D^T = (-d - m Lam) Gamma8^T, Gamma8^T Gamma8 = 1 => D^T D = (-d - m Lam)(d - m Lam); je Block lam: *)
say["A: (-d - lam m)(d - lam m) f = -f'' + lam^2 m^2 f + lam m' f",
  Simplify[(-D[D[f[x], x] - lam mm[x] f[x], x] - lam mm[x] (D[f[x], x] - lam mm[x] f[x])) - (-f''[x] + lam^2 mm[x]^2 f[x] + lam mm'[x] f[x])] == 0];
(* Index im Paar: psi = exp(lam Int m), Int m -> +mu|x| links, -mu x rechts *)
mP[x_, d_, mu_] := mu (Tanh[x + d/2] - Tanh[x - d/2] - 1);
intM[x_, d_, mu_] := mu (Log[Cosh[x + d/2]] - Log[Cosh[x - d/2]] - x);
say["A: Int m fuer x -> -oo / +oo (d = 4, mu = 1), Steigungen", {Limit[D[intM[x, 4, 1], x], x -> -Infinity], Limit[D[intM[x, 4, 1], x], x -> Infinity]}];
say["A: Kontrolle d/dx Int m = m", Simplify[D[intM[x, d, mu], x] - mP[x, d, mu]] == 0];
(* B: Spektrum. Diskretisierung von A = d/dx - lam m (Mittelpunktsregel, (n-1) x n). Die n-1 Singulaerwerte^2 sind das Spektrum
   von A A^T, auf der Geraden gleich dem Nicht-Null-Spektrum von A^T A = D^T D-Block; die zusaetzliche Nullrichtung von A (exp(lam Int m)
   im Kasten) ist ein Kastenartefakt und wird nicht mitgezaehlt. Rechter Singulaervektor = Mode von D^T D (Schwerpunkt). *)
sv[lam_, d_, mu_, h_, pad_] := Module[{L = d/2 + pad, xs, n, W, A, s, v, pos},
   xs = Range[-L, L, h]; n = Length[xs];
   W = lam mP[(Most[xs] + Rest[xs])/2, d, mu];
   A = N[Normal[SparseArray[{Band[{1, 1}] -> -1/h - W/2, Band[{1, 2}] -> 1/h - W/2}, {n - 1, n}]]];
   {s, v} = Module[{sd = SingularValueDecomposition[A, -1]}, {sd[[2, 1, 1]], sd[[3, All, 1]]}];
   pos = Total[xs v^2]/Total[v^2];
   {s^2, pos}];
ds = Range[1, 10];
tabK = Table[sv[3/2, d, 1, 0.05, 14], {d, ds}];
tabA14 = Table[sv[-1/2, d, 1, 0.05, 14], {d, ds}];
tabA = Table[sv[-1/2, d, 1, 0.05, 30], {d, ds}];
say["B: mu = 1, d = 1..10: E_K(d) (Kern, lam = 3/2)", tabK[[All, 1]]];
say["B: mu = 1, d = 1..10: Schwerpunkt der Kern-Fast-Nullmode (Antikink bei +d/2)", Round[tabK[[All, 2]], 0.001]];
say["B: mu = 1, d = 1..10: E_A(d) (Richtungen, lam = -1/2), Rand d/2 + 14 (zu klein ab d = 8)", tabA14[[All, 1]]];
say["B': Richtungen mit Rand d/2 + 30: E_A(d)", tabA[[All, 1]]];
say["B': Schwerpunkt der Richtungs-Fast-Nullmode (Kink bei -d/2)", Round[tabA[[All, 2]], 0.001]];
say["B: Gitterkontrolle h = 0.025 bei d = 6: {E_K, E_A (Rand 14)}", {sv[3/2, 6, 1, 0.025, 14][[1]], sv[-1/2, 6, 1, 0.025, 14][[1]]}];
slope[t_] := -Differences[Log[t]];
say["B: lokale Exponenten -d ln E / dd (mu = 1), Kern", slope[tabK[[All, 1]]]];
say["B': lokale Exponenten Richtungen", slope[tabA[[All, 1]]]];
say["B': Verhaeltnis der lokalen Exponenten Kern/Richtungen", slope[tabK[[All, 1]]]/slope[tabA[[All, 1]]]];
fitK = Fit[Transpose[{ds[[6 ;;]], Log[tabK[[6 ;;, 1]]]}], {1, dd}, dd];
fitA = Fit[Transpose[{ds[[6 ;;]], Log[tabA[[6 ;;, 1]]]}], {1, dd}, dd];
say["B': Fit ln E = a - kappa dd auf d = 6..10: Kern, Richtungen, kappa_K/kappa_A", {fitK, fitA, Coefficient[fitK, dd]/Coefficient[fitA, dd]}];
tabK2 = Table[sv[3/2, d, 2, 0.025, 10][[1]], {d, {2, 3, 4, 5}}];
tabA2 = Table[sv[-1/2, d, 2, 0.025, 16][[1]], {d, {2, 3, 4, 5}}];
say["B: mu = 2, d = 2..5: E_K, E_A", {tabK2, tabA2}];
say["B: mu = 2: lokale Exponenten Kern, Richtungen, Verhaeltnis", {slope[tabK2], slope[tabA2], slope[tabK2]/slope[tabA2]}];
(* C: ausgezeichnete d *)
eK[d_?NumericQ] := sv[3/2, d, 1, 0.05, 14][[1]]; eA[d_?NumericQ] := sv[-1/2, d, 1, 0.05, 30][[1]];
d1 = d /. FindRoot[eK[d] - eA[d], {d, 1.5, 1.9}, Method -> "Secant"];
say["C1: Schnitt E_K = E_A bei d*, E dort; Lesungen (1/2)ln(E_A/E_K)/d*, (1/2)ln(lnE_K/lnE_A)", {d1, eK[d1], 0, 0}];
d2 = d /. FindRoot[eK[d] - 1/4, {d, 1.2, 1.5}, Method -> "Secant"];
say["C2: E_K = 1/4 bei d*; E_A dort; Lesungen (1/2)ln(E_A/E_K)/d*, (1/2)ln(ln E_K/ln E_A)", {d2, eA[d2], Log[eA[d2]/eK[d2]]/(2 d2), Log[Log[eK[d2]]/Log[eA[d2]]]/2}];
q = Log[tabK[[All, 1]]]/Log[tabA[[All, 1]]];
say["C3: ln E_K / ln E_A auf d = 1..10", q];
say["C3: Lesung (1/2) ln(ln E_K/ln E_A) auf d = 1..10", Log[q]/2];
(* q(d) = ln E_K/ln E_A = (kappa_K d - a_K)/(kappa_A d - a_A) *)
say["C3: Asymptotik aus den Fits, Grenzwert", Limit[(-Coefficient[fitK, dd] d - (fitK /. dd -> 0))/(-Coefficient[fitA, dd] d - (fitA /. dd -> 0)), d -> Infinity]];
say["C3: d, ab dem (1/2) ln q >= 0.549074 nach Fit bzw. mit exakten Exponenten 3 und 1",
  {Solve[(-Coefficient[fitK, dd] d - (fitK /. dd -> 0))/(-Coefficient[fitA, dd] d - (fitA /. dd -> 0)) == Exp[2 0.549074] && d > 0, d],
   Solve[(3 d - (fitK /. dd -> 0))/(d - (fitA /. dd -> 0)) == Exp[2 0.549074] && d > 0, d]}];
(* D: Einzelwand mu = w = 1: D^T D-Block = -d2 + lam^2 - lam (lam - 1) sech^2 *)
say["D: lam (lam - 1) fuer lam = 3/2 und -1/2 (Muldentiefe)", {3/2 (3/2 - 1), -1/2 (-1/2 - 1)}];
say["D: Kontrolle lam^2 tanh^2 + lam sech^2 = lam^2 - lam(lam-1) sech^2", Simplify[lam^2 Tanh[x]^2 + lam Sech[x]^2 - (lam^2 - lam (lam - 1) Sech[x]^2)] == 0];
say["D: Poeschl-Teller nu mit nu(nu+1) = 3/4", Solve[nu (nu + 1) == 3/4 && nu > 0, nu]];
say["D: sech^(1/2) loest -f'' + (lam^2 - 3/4 sech^2) f = (lam^2 - 1/4) f", Simplify[-D[Sech[x]^(1/2), {x, 2}] + (lam^2 - 3/4 Sech[x]^2) Sech[x]^(1/2) - (lam^2 - 1/4) Sech[x]^(1/2)] == 0];
say["D: gebundene Energie lam^2 - 1/4: Kern, Richtungen", {9/4 - 1/4, 1/4 - 1/4}];
(* Singulaerwerte von A(W) = Spektrum von A A^T = -d2 + W^2 - W' = D^T D-Block zu -lam; Zeilen lam = -3/2 und 1/2 sind also D^T D fuer Kern und Richtungen *)
say["D: numerisch, Einzelwand W = lam tanh, kleinste drei Singulaerwerte^2 fuer lam = 3/2, -3/2, 1/2, -1/2",
  Module[{xs = Range[-20., 20., 0.025], W, A}, Table[
    W = lam Tanh[(Most[xs] + Rest[xs])/2];
    A = Normal[SparseArray[{Band[{1, 1}] -> -1/0.025 - W/2, Band[{1, 2}] -> 1/0.025 - W/2}, {Length[xs] - 1, Length[xs]}]];
    Sort[SingularValueList[A, -3]^2], {lam, {3/2, -3/2, 1/2, -1/2}}]]];
