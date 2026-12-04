(* k643b / H415: unabhaengige Wolfram-Gegenprobe zu k643_test_h415.py. Exakt. *)
a = (1 + m)/2; b = (1 - m)/2;
Print["A1: Summe_{k>=1}(a^(k+1)+b^(k+1)) - (4/(1-m^2)-3) = ", Simplify[Sum[a^(k + 1) + b^(k + 1), {k, 1, Infinity}, Assumptions -> 0 < m < 1] - (4/(1 - m^2) - 3)]];
Print["A1: Summe = 1 fuer m in ", Solve[4/(1 - mm^2) - 3 == 1, mm], " ; Summe-1 = ", Factor[4/(1 - m^2) - 4]];
mix[u_, d_] := (a^u b^d + b^u a^d)/2;
Print["A1: P(n gleiche) - (a^n+b^n), n=2..7: ", Table[Simplify[mix[n, 0] + mix[0, n] - (a^n + b^n)], {n, 2, 7}]];
(* Bayes-Fortschreibung *)
step[{z_, p_}, s_] := {Simplify[(z + s m)/(1 + s m z)], Simplify[p (1 + s m z)/2]};
res = Table[Module[{st = {0, 1}, u, d},
   Do[st = step[st, s], {s, seq}];
   u = Count[seq, 1]; d = Length[seq] - u;
   {Simplify[st[[2]] - mix[u, d]], Simplify[st[[1]] - (a^u b^d - b^u a^d)/(a^u b^d + b^u a^d)]}],
   {n, 1, 6}, {seq, Tuples[{1, -1}, n]}];
Print["A2: Abweichungen Verlaufswahrscheinlichkeit/Posterior (n<=6, 126 Verlaeufe): ", Union[Flatten[res]]];
w0 = (1 + m z)/2;
Print["A2: E[z']-z unter S10: ", Simplify[w0 (z + m)/(1 + m z) + (1 - w0) (z - m)/(1 - m z) - z], " ; faire Gewichte: ", Factor[Simplify[(z + m)/(2 (1 + m z)) + (z - m)/(2 (1 - m z)) - z]]];
(* K1 Zahlen exakt *)
bs = 5494056/10000000;
mM = 2 bs/(1 + bs^2);
Do[Print["K1: m = ", N[mv, 8], " Summe = ", N[4/(1 - mv^2) - 3, 10], " p1 = ", N[(1 + mv^2)/2, 8]], {mv, {1/3, 1/2, 1/Sqrt[3], bs, 4/5, mM}}];
(* K2 *)
Print["K2: Reduce[Summe==1, 0<=m<1] = ", Reduce[4/(1 - m^2) - 3 == 1 && 0 <= m < 1, m]];
Print["K2: m mit (1+m^2)/2 = p1_Casimir 0.5491607: ", Solve[(1 + m^2)/2 == 0.5491607, m]];
(* K3 *)
ws[s_, eta_, mu_] := Cosh[s (eta + mu)]/(2 Cosh[s eta] Cosh[s mu]);
Print["K3: w_s(eta)+w_s(-eta)-1 = ", Simplify[ws[s, eta, mu] + ws[s, -eta, mu] - 1]];
Print["K3: Drift bei s=1: ", FullSimplify[TrigToExp[ws[1, eta, mu] Tanh[eta + mu] + (1 - ws[1, eta, mu]) Tanh[eta - mu] - Tanh[eta]]]];
drift[s_, eta_, mu_] := ws[s, eta, mu] Tanh[eta + mu] + (1 - ws[s, eta, mu]) Tanh[eta - mu] - Tanh[eta];
Print["K3: Drift s=0, eta=3/10, mu=3/5: ", N[drift[0, 3/10, 3/5], 10], " ; s=1: ", N[drift[1, 3/10, 3/5], 10], " ; s=2: ", N[drift[2, 3/10, 3/5], 10]];
Print["K3: Nullstellen des Drifts in s (eta=3/10, mu=3/5, s in 0.001..6): ", Quiet[Table[s /. FindRoot[drift[s, 3/10, 3/5], {s, s0}], {s0, {0.5, 1.5, 3}}]]];
(* Summe der Familie: s=1 exakt, s=2 (cosh-Produkt) numerisch, s=0 *)
SF[s_, mv_] := Module[{mu = ArcTanh[mv], lp = Log[ws[s, 0, ArcTanh[mv]]], tot = 0, t, k = 1},
   While[k < 20000, lp += Log[ws[s, k mu, mu]]; t = 2 Exp[lp]; tot += t; If[t < 10^-16 tot, Break[]]; k++]; tot];
Do[Print["K3: m=", N[mv, 6], " Summe_s fuer s=0,1/2,1,2: ", N[Table[SF[sv, N[mv, 30]], {sv, {0, 1/2, 1, 2}}], 9]], {mv, {1/3, bs, mM}}];
(* K4 (i) Ensemble *)
ens[mv_, nmax_] := Module[{nodes = <|0 -> 1|>, out = {}, mu = ArcTanh[mv], Ez, w},
   Do[Ez = Total[KeyValueMap[#2 Tanh[#1 mu] &, nodes]]; AppendTo[out, Ez]; w = (1 + mv Ez)/2;
     nodes = Merge[{KeyMap[# + 1 &, nodes*w], KeyMap[# - 1 &, nodes*(1 - w)]}, Total], {j, nmax}]; out];
Print["K4(i): <z_j>, j=0..15, m=3/5 exakt: ", ens[3/5, 16]];
(* K4 (ii) Stromwechsel *)
Print["K4(ii): Summe_{r>=0} 2 C_r (ab)^(r+1) = ", Simplify[Sum[2 CatalanNumber[r] (a b)^(r + 1), {r, 0, Infinity}, Assumptions -> 0 < m < 1]], " (erwartet 1-m)"];
pT[n_, mv_] := Module[{res = 0, aa = (1 + mv)/2, bb = (1 - mv)/2, s1, S, ok},
  Do[S = Accumulate[seq]; s1 = seq[[1]];
    ok = AllTrue[S[[1 ;; n - 1]], # s1 > 0 &] && S[[n]] s1 <= 0;
    If[ok, res += ((aa^Count[seq, 1] bb^(n - Count[seq, 1]) + bb^Count[seq, 1] aa^(n - Count[seq, 1]))/2)], {seq, Tuples[{1, -1}, n]}]; res];
Print["K4(ii): Verlaufsaufzaehlung n<=12, m=3/5, Differenz zur Formel (n gerade): ",
  Table[pT[n, 3/5] - 2 CatalanNumber[(n - 2)/2] (a b /. m -> 3/5)^(n/2), {n, 2, 12, 2}], " ; n ungerade: ", Table[pT[n, 3/5], {n, 3, 11, 2}]];
Print["K4(ii): Tail P(T>k+1)-> m: Limit: ", N[1 - Sum[2 CatalanNumber[r] ((1 - (3/5)^2)/4)^(r + 1), {r, 0, 400}], 10], " (m=3/5)"];
(* K4 (iii) *)
Print["K4(iii): Normterm - (a^n+b^n), n=2..7: ", Table[FullSimplify[TrigToExp[2 (1/(2 Cosh[mu]))^n Cosh[n mu] - ((Exp[mu]/(2 Cosh[mu]))^n + (Exp[-mu]/(2 Cosh[mu]))^n)]], {n, 2, 7}]];
