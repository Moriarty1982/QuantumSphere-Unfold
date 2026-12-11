(* k830b: Wolfram-Gegenprobe zu k830 (Test H561). Exakt/symbolisch: (I) Teil a im vollen 16-dim Raum (Sedenionen, rationale Parameter),
   (II) 2x2-Bild, (III) P1 geschlossen, (IV) P2 (Rampe) geschlossen: Reflexion/Uebertragung, Nullstellen bei omega=1, kappa^2 in {5,8}, K_rho=2.
   Aufruf: wolframscript -file k830b_gegenprobe.wl > k830b_out.txt   (Print[...] gibt die Ergebnisse aus; Nullreste = Simplify[...] == 0 bzw. Zahl) *)

(* ---------- (I) Sedenionen (Cayley-Dickson wie im Python-Kopf), exakt ---------- *)
conj[x_List] := Join[{First[x]}, -Rest[x]];
mul[x_List, y_List] := If[Length[x] == 1, x y,
  With[{h = Length[x]/2}, With[{a = x[[;; h]], b = x[[h + 1 ;;]], c = y[[;; h]], d = y[[h + 1 ;;]]},
    Join[mul[a, c] - mul[conj[d], b], mul[d, a] + mul[b, conj[c]]]]]];
Eb = IdentityMatrix[16];
Lm[a_List] := Sum[a[[i]] Transpose[Table[mul[Eb[[i]], Eb[[j]]], {j, 16}]], {i, 16}];
L8 = Lm[Eb[[9]]]; R8 = Sum[Eb[[9, i]] Transpose[Table[mul[Eb[[j]], Eb[[i]]], {j, 16}]], {i, 16}];
G = -L8/2 - R8; Id = IdentityMatrix[16];
Lh[n_List] := Lm[Join[n, 0 n]];
e1 = {0, 1, 0, 0, 0, 0, 0, 0}; e2 = {0, 0, 1, 0, 0, 0, 0, 0};
Print["L8.L8 + 1 = 0: ", Simplify[L8 . L8 + Id] == 0*Id];
ClearAll[w, K, Kp, th];
(* rationale Wahl: omega = 1, K = 2, K_perp = 1 (kappa^2 = 5); Theta' = th symbolisch *)
w0 = 1; K0 = 2; Kp0 = 1; kap0 = Sqrt[5];
Mfull[om_, Kk_, Kpp_, thp_] := L8 . (I om Id + (Kk Lh[e1] + Kpp Lh[e2] + thp L8) . G);
M0 = Mfull[w0, K0, Kp0, 0];
mu1 = w0^2 - kap0^2/4; mu2 = w0^2 + 3 kap0^2/4;
PR = (M0 . M0 - mu1 Id)/(mu2 - mu1); PU = Id - PR;
Print["P_U idempotent: ", Simplify[PU . PU - PU] == 0*Id, "; tr P_U = ", Simplify[Tr[PU]]];
Rm = L8 . (K0 Lh[e1] + Kp0 Lh[e2]) . G; Iw = Rm/(kap0/2); Jm = I L8;
Print["I_w^2 P_U = -P_U: ", Simplify[(Iw . Iw + Id) . PU] == 0*Id];
Mth = Mfull[w0, K0, Kp0, th];
Print["[P_U, M(Theta')] = 0: ", Simplify[PU . Mth - Mth . PU] == 0*Id];
Print["G P_U = (1/2) L8 P_U: ", Simplify[G . PU - L8 . PU/2] == 0*Id];
Print["M(Theta') P_U = ((omega + I Theta'/2) J_m + (kappa/2) I_w) P_U: ", Simplify[(Mth - ((w0 + I th/2) Jm + (kap0/2) Iw)) . PU] == 0*Id];
Print["Gegenform s=-1 Rest (ungleich 0 erwartet): ", FullSimplify[(Mth - ((w0 - I th/2) Jm + (kap0/2) Iw)) . PU] == 0*Id];
Print["Eigenwerte G (Vielfachheit): ", Tally[Eigenvalues[G]]];
Print["det M(Theta') gesamt (Vergleich mit H554: ((2w+I th)^2 - kappa^2)^6 mal Restfaktor): ", Factor[Simplify[Det[Mth]]]];

(* ---------- (II) 2x2-Bild ---------- *)
ClearAll[om, ka, thp, d, Kr, De, nu, lam, mu];
sz = {{1, 0}, {0, -1}}; ep = {{0, 1}, {-1, 0}};
M2[om_, ka_, thp_] := (om + I thp/2) sz + (ka/2) ep;
Smat[t_] := DiagonalMatrix[{Exp[-I t/2], Exp[I t/2]}];
Print["S(th) M2(0) S(th)^-1 = Kopplung mit Phase e^{-+i th}: ", Simplify[Smat[t] . M2[om, ka, 0] . Inverse[Smat[t]]]];
Print["M2^2 = nu^2 1,  nu^2 = (om + I thp/2)^2 - ka^2/4: ", Simplify[M2[om, ka, thp] . M2[om, ka, thp] - ((om + I thp/2)^2 - ka^2/4) IdentityMatrix[2]]];

(* ---------- (III) P1: scharfer Knick ---------- *)
(* T_phi(P1) = exp(I Delta sz/2) = diag(e^{iD/2}, e^{-iD/2}); Aussen-Eigenvektoren v_nu = {ka/2, nu - om}, nu = +-I mu *)
va[om_, ka_] := {ka/2, I Sqrt[ka^2/4 - om^2] - om}; vb[om_, ka_] := {ka/2, -I Sqrt[ka^2/4 - om^2] - om};
V[om_, ka_] := Transpose[{va[om, ka], vb[om, ka]}];
Tc1[om_, ka_, De_] := Simplify[Inverse[V[om, ka]] . DiagonalMatrix[{Exp[I De/2], Exp[-I De/2]}] . V[om, ka]];
Print["P1: T_c(Delta) = ", Simplify[Tc1[1, Sqrt[5], De], Assumptions -> De \[Element] Reals]];
Do[ka0 = Sqrt[k2]; mu0 = Sqrt[ka0^2/4 - 1];
  Print["P1 kappa^2=", k2, ": T_bb = 0 -> Delta = ", Simplify[2 ArcTan[mu0]], " = ", N[2 ArcTan[mu0], 15], " ; T_aa = 0 -> Delta = 2 Pi - ", N[2 ArcTan[mu0], 15]];
  Print["   Kontrolle: T_c[[2,2]] bei Delta = 2 ArcTan[mu/omega]: ", Simplify[Tc1[1, ka0, 2 ArcTan[mu0]][[2, 2]]]];
  Print["   Kontrolle: T_c[[1,1]] bei Delta = 2 Pi - 2 ArcTan[mu/omega]: ", Simplify[Tc1[1, ka0, 2 Pi - 2 ArcTan[mu0]][[1, 1]]]], {k2, {5, 8}}];
(* reflexionsfrei (T_ba = 0): nur Delta = 0 mod 2 Pi *)
Print["P1: T_ba(Delta) = ", Simplify[Tc1[om, ka, De][[2, 1]], Assumptions -> {om > 0, ka > 2 om, De \[Element] Reals}], "  (null nur fuer sin(Delta/2) = 0)"];
(* oberhalb: omega > kappa/2: e^{i Delta} = (omega + lam)/(omega - lam) reell > 1 -> unloesbar *)
Print["P1 omega > kappa/2: Bedingung e^{I D} = (om+lam)/(om-lam), |rechts| = ", Simplify[Abs[(1 + 3/5)/(1 - 3/5)]], " (om=1, lam=3/5) > 1 = |e^{I D}|"];

(* ---------- (IV) P2: Rampe, Theta' = Kr auf [0,d], Delta = Kr d ---------- *)
Mi[om_, ka_, Kr_] := M2[om, ka, Kr];
nu2[om_, ka_, Kr_] := (om + I Kr/2)^2 - ka^2/4;
Tphi2[om_, ka_, Kr_, d_] := Cosh[Sqrt[nu2[om, ka, Kr]] d] IdentityMatrix[2] + Sinh[Sqrt[nu2[om, ka, Kr]] d]/Sqrt[nu2[om, ka, Kr]] Mi[om, ka, Kr];
Print["P2: exp(M_in d) = Cosh[nu d] 1 + Sinh[nu d]/nu M_in; Kontrolle gegen MatrixExp (om=1, ka=Sqrt[5], Kr=2, d=0.37): ",
  N[Norm[Tphi2[1, Sqrt[5], 2, 0.37] - MatrixExp[Mi[1, Sqrt[5], 2] 0.37]]]];
Tc2[om_, ka_, Kr_, d_] := Inverse[V[om, ka]] . Tphi2[om, ka, Kr, d] . V[om, ka];
(* Reflexionskoeffizienten als Formel (a = +I mu einlaufend): r_A = -T_ba/T_bb, r_B = -T_aa/T_ab *)
rA[om_, ka_, Kr_, d_] := -Tc2[om, ka, Kr, d][[2, 1]]/Tc2[om, ka, Kr, d][[2, 2]];
rB[om_, ka_, Kr_, d_] := -Tc2[om, ka, Kr, d][[1, 1]]/Tc2[om, ka, Kr, d][[1, 2]];
Print["P2: r_A(om, ka, Kr, d) = ", FullSimplify[rA[om, ka, Kr, d]]];
(* Auswertung c1: omega = 1, K_rho = 2, d = Log[3]/2 *)
Do[ka0 = Sqrt[k2]; d0 = Log[3]/2;
  Print["c1 kappa^2=", k2, ": |r_A| = ", N[Abs[rA[1, ka0, 2, d0]], 15], ", |r_B| = ", N[Abs[rB[1, ka0, 2, d0]], 15]];
  T2 = Smat[2 d0] . Tphi2[1, ka0, 2, d0]; tr = Tr[T2]; dis = tr^2 - 4 Det[T2];
  Print["   W2-D2: tr = ", N[tr, 15], ", disc = ", N[dis, 15], ", rel. = ", N[Abs[dis]/(Abs[tr]^2 + 4 Abs[Det[T2]]), 15]], {k2, {5, 8}}];
(* W2 (D2): tr(S(Delta) exp(M_in d)) geschlossen *)
trT[om_, ka_, Kr_, d_] := Simplify[Tr[Smat[Kr d] . Tphi2[om, ka, Kr, d]]];
Print["P2 W2-D2: tr(T_f) = ", trT[om, ka, Kr, d]];
(* c2: min |T_aa(d)|, min |T_ba(d)| ueber d in (0.05, 4 Pi] bei K_rho = 2 (Erwartung: > 0, keine Nullstelle) *)
Do[ka0 = Sqrt[k2];
  taa[dv_?NumericQ] := Abs[Tc2[1, ka0, 2, dv][[1, 1]]]; tba[dv_?NumericQ] := Abs[Tc2[1, ka0, 2, dv][[2, 1]]];
  Print["c2 kappa^2=", k2, ": min |T_aa| (d) = ", Min[Table[FindMinimum[taa[dv], {dv, s0}][[1]], {s0, 0.2, 12.5, 0.3}]],
        ", min |T_ba| (d) = ", Min[Table[FindMinimum[tba[dv], {dv, s0}][[1]], {s0, 0.2, 12.5, 0.3}]], "  (T_ba verschwindet nur bei Delta = 2 d = 0 mod 2 Pi nicht: Erwartung > 0)"], {k2, {5, 8}}];
(* 2D-Nullstellen aus der Python-Rechnung (d, K_rho) fuer T_aa = 0, omega = 1: Verifikation mit FindRoot *)
Do[ka0 = Sqrt[q[[1]]];
  f[dv_?NumericQ, Kv_?NumericQ] := Tc2[1, ka0, Kv, dv][[1, 1]];
  sol = FindRoot[{Re[f[dx, Kx]] == 0, Im[f[dx, Kx]] == 0}, {dx, q[[2]]}, {Kx, q[[3]]}, WorkingPrecision -> 30];
  Print["T_aa = 0 bei kappa^2=", q[[1]], ": (d, K_rho) = ", sol, "  |T_aa| = ", N[Abs[f[dx, Kx] /. sol], 5]],
  {q, {{5, 7.92962, -0.21377}, {5, 14.55737, -0.13796}, {8, 3.84245, -0.81282}}}];
(* Jacobi-Rang in den vier Parametern (d, Kr, om, ka) an der ersten Nullstelle (analytische Ableitung, Re/Im der Gradienten) *)
grad = D[Tc2[om, ka, Kr, d][[1, 1]], {{d, Kr, om, ka}}];
f5[dv_?NumericQ, Kv_?NumericQ] := Tc2[1, Sqrt[5], Kv, dv][[1, 1]];
sol0 = FindRoot[{Re[f5[dx, Kx]] == 0, Im[f5[dx, Kx]] == 0}, {dx, 7.92962}, {Kx, -0.21377}, WorkingPrecision -> 30];
g0 = N[grad /. {d -> (dx /. sol0), Kr -> (Kx /. sol0), om -> 1, ka -> Sqrt[5]}, 20];
Print["Jacobi (2x4) bei der ersten Nullstelle, singulaere Werte: ", SingularValueList[{Re[g0], Im[g0]}]];
Print["fertig"];
