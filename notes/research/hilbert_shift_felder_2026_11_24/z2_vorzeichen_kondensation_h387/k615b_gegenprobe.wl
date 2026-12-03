(* k615b (Gegenprobe zu k615, Test H387): unabhaengige Wolfram-Rechnung. Teil A: HS-Kanaltabelle, Teil B3: Gesamtpotential symbolisch. Ausgabe: k615b_out.txt *)
z = {ph, ch}; One = IdentityMatrix[2]; Cm = DiagonalMatrix[{1, -1}]; L8 = {{0, -1}, {1, 0}}; JB = L8.Cm;
Pp = (One + JB)/2; Pm = (One - JB)/2;
qf[M_] := Expand[z.M.z]; hs[A_, B_] := Tr[Transpose[A].B];
on[mats_] := Module[{out = {}, M2},
  Do[M2 = M; Do[M2 = M2 - hs[X, M2] X, {X, out}]; If[Simplify[hs[M2, M2]] =!= 0, AppendTo[out, M2/Sqrt[hs[M2, M2]]]], {M, mats}]; out];
th = {Cos[t], Sin[t]};
chan = {{"{1}", {One}}, {"{C}", {Cm}}, {"{JB}", {JB}}, {"{L8}", {L8}}, {"{1,JB}", {One, JB}}, {"{1,C}", {One, Cm}}, {"{1,C,JB}", {One, Cm, JB}}, {"{1,C,JB,L8}", {One, Cm, JB, L8}}, {"{P+}", {Pp}}, {"{P-}", {Pm}}};
Print["=== A ==="];
Do[
 Module[{nm = c[[1]], X = on[c[[2]]], qs, hh, Vh, sol, Vm, cl, Vt, d1, d2, sols, crit},
  qs = qf /@ X; hh = Array[h, Length[X]];
  Vh = gam Total[hh qs] + lam Total[hh^2];
  sol = First@Solve[Thread[(D[Vh, #] & /@ hh) == 0], hh];
  Vm = Simplify[Vh /. sol]; cl = -gam^2/(4 lam) Total[qs^2];
  Vt = Simplify[(-gp Total[qs^2]) /. {ph -> Cos[t], ch -> Sin[t]}];
  d1 = Simplify[D[Vt, t] /. t -> Pi/4]; d2 = Simplify[D[Vt, {t, 2}] /. t -> Pi/4];
  Print[nm, ": HS-Rest ", Simplify[Vm - cl], "; sum q^2 = ", Factor[Total[qs^2]], "; V_ind(t) = ", Vt, "; V'(pi/4) = ", d1, "; V''(pi/4) = ", d2 /. gp -> 1];
  Module[{mono = CoefficientRules[Expand[-gp Total[qs^2]], {ph, ch}], a, b, c31, c13, cc},
   a = Coefficient[Expand[-gp Total[qs^2]], ph, 4]; cc = Coefficient[Expand[-gp Total[qs^2]], ch, 4];
   b = Coefficient[Coefficient[Expand[-gp Total[qs^2]], ph, 2], ch, 2]; c31 = Coefficient[Coefficient[Expand[-gp Total[qs^2]], ph, 3], ch, 1];
   Print["   Monome a = ", a, ", c31 = ", c31, ", b = ", b, ", c = ", cc, "; 2a - b = ", Simplify[2 a - b], "; Min t in [0,2Pi) (g=1): ",
     Quiet@Check[NMinimize[{Vt /. gp -> 1, 0 <= t <= Pi/2}, t][[2]], "n/a"]]]
 ], {c, chan}];
Print["Vollstaendig: sum q^2 (4 Kanaele) - |z|^4 = ", Simplify[Total[(qf /@ on[{One, Cm, JB, L8}])^2] - (ph^2 + ch^2)^2]];
Print["Kontrolle 2a-b = 4 beta: V = al |z|^4 + be <C>^2 -> 2a-b = ", Simplify[With[{V = al (ph^2 + ch^2)^2 + be (ph^2 - ch^2)^2}, 2 Coefficient[Expand[V], ph, 4] - Coefficient[Coefficient[Expand[V], ph, 2], ch, 2]]]];
Print["=== B2 (Lambda) ==="];
Lam = (l1 One + lC Cm + lJ JB)/Sqrt[2];
Print["Eigenwerte Lambda: ", Simplify[Eigenvalues[Lam]], "; JB.Lam.JB - Lam = ", Simplify[JB.Lam.JB - Lam]];
Print["=== B3 ==="];
Xs = on[{One, JB}]; qs = qf /@ Xs; ls = Simplify[hs[#, Lam]] & /@ Xs;
VL = Expand[gam Total[ls qs] - gp Total[qs^2]];
Vtot = Simplify[(mu2 (ph^2 + ch^2) + a0 (ph^2 + ch^2)^2 - gp Total[qs^2]) /. {ph -> r Cos[t], ch -> r Sin[t]}];
Print["V_tot(r,t) (ohne Lambda) = ", Vtot];
Print["dV/dt = ", Factor[D[Vtot, t]], "; d2V/dt2 (pi/4) = ", Simplify[D[Vtot, {t, 2}] /. t -> Pi/4], "; Kritische t: ", Reduce[D[Vtot, t] == 0 && 0 <= t < 2 Pi && r > 0 && gp > 0, t]];
rs = Solve[(D[Vtot /. t -> Pi/4, r]) == 0, r];
Print["r* bei pi/4: ", rs, "; Hesse: ", Simplify[({{D[Vtot, r, r], D[Vtot, r, t]}, {D[Vtot, r, t], D[Vtot, t, t]}} /. t -> Pi/4) /. rs[[2]]]];
Print["K bei t = pi/4: ", 1/(3 Cos[Pi/4]^2)];
{aa, bb, cc} = {Coefficient[#, ph, 4], Coefficient[Coefficient[#, ph, 2], ch, 2], Coefficient[#, ch, 4]} &[Expand[a0 (ph^2 + ch^2)^2 - gp Total[qs^2]]];
Print["r63: lambda = ", aa, ", kappa = ", bb, ", lambda_B = ", cc, "; kappa/lambda(x = a0/gp): ", Simplify[(bb/aa) /. a0 -> x gp]];
Print["kappa < 0: ", Reduce[bb < 0 && gp > 0, a0], "; beschraenkt (lambda > 0, kappa > -2 lambda): ", Reduce[aa > 0 && bb > -2 aa && gp > 0, a0]];
VLt = Simplify[(VL + mu2 (ph^2 + ch^2) + a0 (ph^2 + ch^2)^2) /. {ph -> r Cos[t], ch -> r Sin[t]}];
Print["Mit J_B-symmetrischem Lambda: dV/dt = ", Factor[D[VLt, t]], "; bei pi/4: ", Simplify[D[VLt, t] /. t -> Pi/4], "; bei 3Pi/4: ", Simplify[D[VLt, t] /. t -> 3 Pi/4]];
Print["V_tot(P+) = ", Simplify[(mu2 (ph^2 + ch^2) + a0 (ph^2 + ch^2)^2 - gp qf[Pp]^2) /. {ph -> r Cos[t], ch -> r Sin[t]}], "; d2/dt2 (pi/4) = ", Simplify[D[(-gp qf[Pp]^2) /. {ph -> r Cos[t], ch -> r Sin[t]}, {t, 2}] /. t -> Pi/4]];
Print["FERTIG"];
