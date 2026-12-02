(* k574b: Gegenprobe zu k574 (Test H347). Eigene Mischungsrechnung in Wolfram Language (nicht aus k525 uebernommen).
   Maschinengenauigkeit; eine erste Fassung mit 30 Stellen lief im Werkzeug in die Zeitgrenze (60 s) und wurde nicht ausgewertet.
   Eine zweite Fassung hatte fuer phi den Startwert 0.2 mit Schranken; FindRoot lief an den Rand (FindRoot::reged), phi war falsch.
   Hier: Sekantenstart 0.22, 0.225 ohne Schranken. *)
me = 0.51099895; mmu = 105.6583755; mtau = 1776.93; mZ = 91.1880; mW = 80.3625;
phiReg = 0.0395773407;
out = {}; pr[x__] := AppendTo[out, StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {x}]];
gl = mW/Sqrt[mZ^2 - mW^2]; bb = Sqrt[(gl - 1)/(gl + 1)];
pr["beta aus m_W: ", bb, " ; 1/2 ln 3 = ", N[Log[3]/2]];
kk = (me + mmu + mtau)/(Sqrt[me] + Sqrt[mmu] + Sqrt[mtau])^2;
pr["K aus den Massen: ", kk, " ; K - 2/3 = ", kk - 2/3];
rat[r2_, th_?NumericQ] := Module[{s = Table[1 + 2 Sqrt[r2] Cos[th + 2 Pi k/3], {k, 0, 2}], m}, m = Sort[s^2]; m[[1]]/m[[2]]];
phiOf[K_] := Pi/12 - (th /. FindRoot[rat[(3 K - 1)/2, th] == me/mmu, {th, 0.22, 0.225}, AccuracyGoal -> 14]);
phiB = phiOf[kk]; phiR = phiOf[2/3];
pr["phi bei K aus den Massen: ", phiB, " ; bei K = 2/3: ", phiR, " (Register 0.0395773407)"];
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}}; T2 = T . T;
em[i_, j_] := Normal[SparseArray[{{i, j} -> 1}, {3, 3}]];
K2 = I (-em[1, 2] + em[2, 1] + em[2, 3] - em[3, 2])/Sqrt[2]; E1 = K2/Sqrt[2];
E2 = I (em[1, 2] - em[2, 1] + em[2, 3] - em[3, 2])/(2 Sqrt[3]) - I (em[1, 3] - em[3, 1])/Sqrt[3];
cm[rho_, d_] := N[IdentityMatrix[3] + rho/Sqrt[2] (Exp[I d] T + Exp[-I d] T2)];
br[delta_, K_] := Table[1 + Sqrt[6 K - 2] Cos[delta + 2 Pi k/3], {k, 0, 2}];
nh[dnu_, sb_, K_] := Module[{l = SortBy[br[dnu, K], Abs], c, b}, c = l[[1]] - 1; b = sb Sqrt[Max[((l[[2]] - l[[3]])^2 - c^2)/8, 0]]; N[{{1, b, c}, {b, 1, -b}, {c, -b, 1}}]];
eigS[M_] := Module[{v, u, o}, {v, u} = Eigensystem[(M + ConjugateTranspose[M])/2]; o = Ordering[Abs[v]]; Transpose[u[[o]]]];
tgt = Sqrt[{me, mmu, mtau}]/Sqrt[mtau];
resC[rho_?NumericQ, d_?NumericQ, P_] := Module[{f = Sort[Abs[Eigenvalues[cm[rho, d] + P]]]}, {f[[1]]/f[[3]] - tgt[[1]], f[[2]]/f[[3]] - tgt[[2]]}];
startD = Pi/12 - phiReg + 2 Pi/3;
model[lam_?NumericQ, a0_?NumericQ, K_, phi_, s_, sb_, edge_] := Module[{kap, a, P, sol, ue, un, V, P2, s13, s12, s23, J, sd, rho, d},
   kap = lam 6 Sqrt[2/3] Sin[phi/2]; a = -a0 Degree + edge phi/2; P = N[s kap (Cos[a] E1 + Sin[a] E2)];
   sol = FindRoot[resC[rho, d, P] == {0, 0}, {{rho, 1., 1.1}, {d, startD, startD + 0.01}}, AccuracyGoal -> 12];
   ue = eigS[cm[rho, d] + P /. sol]; un = eigS[nh[Pi/6 - phi, sb, K]];
   V = ConjugateTranspose[ue] . un; P2 = Abs[V]^2; s13 = P2[[1, 3]]; s12 = P2[[1, 2]]/(1 - s13); s23 = P2[[2, 3]]/(1 - s13);
   J = Im[V[[1, 1]] V[[2, 2]] Conjugate[V[[1, 2]]] Conjugate[V[[2, 1]]]];
   sd = J/(Sqrt[s12 (1 - s12) s23 (1 - s23) s13] (1 - s13));
   {s12, s13, s23, sd}];
reg = model[2/3, 30, 2/3, phiReg, 1, 1, -1];
pr["Registerpunkt: s12, s13, s23, sin delta = ", reg, " (k525: 0.30405, 0.02180, 0.49449, +0.97989)"];
s12d = 0.3036; s13d = 0.02248;
chi[m_] := ((m[[1]] - s12d)/0.0064)^2 + ((m[[2]] - s13d)/0.00056)^2;
f[lam_?NumericQ, a0_?NumericQ] := model[lam, a0, kk, phiB, 1, 1, -1][[1 ;; 2]] - {s12d, s13d};
sol2 = FindRoot[f[lam, a0] == {0, 0}, {{lam, 0.70, 0.71}, {a0, 28., 29.}}, AccuracyGoal -> 9];
back = model[lam /. sol2, a0 /. sol2, kk, phiB, 1, 1, -1];
pr["rueckwaerts: lambda = ", lam /. sol2, " ; a0 = ", a0 /. sol2, " Grad ; dort s12, s13, s23, sin delta = ", back];
mirA = model[lam /. sol2, -(a0 /. sol2) - phiB/Degree, kk, phiB, 1, -1, -1];
pr["s_b = -1 mit a -> -a (a0 -> -a0 - x in Grad), erste Fassung der Gegenprobe, KEIN Spiegelzweig: s12, s13, s23, sin delta = ", mirA];
mir = model[lam /. sol2, -180 - (a0 /. sol2) - phiB/Degree, kk, phiB, 1, -1, -1];
pr["Spiegelzweig (s_b = -1, a -> 180 Grad - a, d. h. a0 -> -180 - a0 - x = ", Mod[-180 - (a0 /. sol2) - phiB/Degree, 360], " Grad): s12, s13, s23, sin delta = ", mir];
edge = model[2/3, 30, kk, phiB, 1, 1, 1];
pr["Kante +1 bei gesetzten lambda, a0: s12, s13, s23 = ", edge[[1 ;; 3]], " ; chi2 = ", chi[edge]];
regB = model[2/3, 30, kk, phiB, 1, 1, -1];
pr["Register-Bits bei gesetzten lambda, a0 (K, phi rueckwaerts): s12, s13, s23 = ", regB[[1 ;; 3]], " ; chi2 = ", chi[regB]];
sneg = model[-(lam /. sol2), (a0 /. sol2), kk, phiB, -1, 1, -1];
pr["s = -1 mit lambda -> -lambda: s12, s13, s23, sin delta = ", sneg];
pr["Omega_m = beta^2 = ", bb^2];
q = SortBy[br[Pi/6 - phiB, kk], #^2 &]^2;
pr["Delta m2_21/Delta m2_31 = ", (q[[2]]^2 - q[[1]]^2)/(q[[3]]^2 - q[[1]]^2), " ; Messung ", 7.537*^-5/2.511*^-3];
StringRiffle[out, "\n"] <> "\nMeldungen: " <> ToString[$MessageList]
