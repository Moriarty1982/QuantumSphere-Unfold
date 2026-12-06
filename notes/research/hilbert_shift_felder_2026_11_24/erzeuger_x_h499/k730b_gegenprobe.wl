(* k730b Gegenprobe zu H499 (unabhaengig von Python implementiert): K1 (geschlossene Form, exakt/symbolisch + 40 Stellen), K3 (Symmetrie), Kernzahlen K2/K5.
   Ausfuehrung: Wolfram Language Evaluator (MCP); Ausgabe von Hand nach k730b_out.txt uebertragen. *)
prec = 40;
eps3 = Table[LeviCivitaTensor[3][[k, a, b]], {k, 3}, {a, 3}, {b, 3}];
Lk = Table[-I eps3[[k]], {k, 3}];
Ldot[v_] := Sum[v[[k]] Lk[[k]], {k, 3}];
ac[A_, B_] := A.B + B.A;
(* K1 symbolisch, kanonischer Rahmen *)
{L1, L2, L3} = Lk;
C0c = c IdentityMatrix[3] + d L3.L3 + b L3;
Xc = x1 p L1 - x2 p L2 + ac[L3, y1 p L1 - y2 p L2];
sol = Solve[Flatten[Simplify[I (Xc.C0c - C0c.Xc) - p L1]] == 0, {x1, x2, y1, y2}];
Print["K1 symbolisch: ", Simplify[sol]];
Print["K1: x2 - (g+ - g-)/2 : ", Simplify[(x2 /. sol[[1]]) - (1/(d + b) - 1/(d - b))/2], "; y2 - (g+ + g-)/2 : ", Simplify[(y2 /. sol[[1]]) - (1/(d + b) + 1/(d - b))/2]];
(* wirklicher Rahmen, 40 Stellen *)
phi = 395773407/10^10;
lam = 2/3; kap = N[lam 6 Sqrt[2/3] Sin[phi/2], prec]; a0 = N[-30 Pi/180 - phi/2, prec];
d0 = N[2 Pi/3 + Pi/12 - phi, prec];
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
Eb[i_, j_] := Normal[SparseArray[{i, j} -> 1, {3, 3}]];
E1 = I (-Eb[1, 2] + Eb[2, 1] + Eb[2, 3] - Eb[3, 2])/2;
E2 = I (Eb[1, 2] - Eb[2, 1] + Eb[2, 3] - Eb[3, 2])/(2 Sqrt[3]) - I (Eb[1, 3] - Eb[3, 1])/Sqrt[3];
Cmat[rho_, dd_] := IdentityMatrix[3] + rho/Sqrt[2] (Exp[I dd] T + Exp[-I dd] T.T);
C0 = N[Cmat[1, d0], prec]; P1 = N[kap (Cos[a0] E1 + Sin[a0] E2), prec];
nh = N[{1, 1, 1}/Sqrt[3], prec];
Dm = DiagonalMatrix[{1, -1, 1}];
CD = Dm.C0.Dm; PD = Dm.P1.Dm;
Bv = Table[Tr[Lk[[k]].PD]/2, {k, 3}];
Print["B (Basis D) = ", N[Bv, 12], "; n.B = ", N[nh.Bv, 5]];
b2 = Cross[Bv, nh];
lp = 1 + (-Cos[d0] + Sqrt[3] Sin[d0])/Sqrt[2]; lm = 1 + (-Cos[d0] - Sqrt[3] Sin[d0])/Sqrt[2]; l0 = 1 + Sqrt[2] Cos[d0];
gp = 1/(lp - l0); gm = 1/(lm - l0); al = (gp - gm)/2; be = (gp + gm)/2;
Lb = Ldot[b2]; Ln = Ldot[nh];
Xv = al Lb; Xt = be ac[Ln, Lb]; XD = Xv + Xt;
Print["K1: lambda0, lambda+, lambda- = ", N[{l0, lp, lm}, 15], "; Eigenwerte C0_D = ", N[Sort[Eigenvalues[CD]], 15]];
Print["K1: alpha = ", N[al, 20], ", beta = ", N[be, 20]];
Print["K1: max|i[X,C0]-P| = ", N[Max[Abs[Flatten[I (XD.CD - CD.XD) - PD]]], 5]];
hs[A_, B_] := Tr[ConjugateTranspose[A].B];
Print["K1: ||X|| = ", N[Sqrt[Abs[hs[XD, XD]]], 15], "; Bruchteil Vektor = ", N[Abs[hs[Xv, Xv]]/Abs[hs[XD, XD]], 15], "; Tensor = ", N[Abs[hs[Xt, Xt]]/Abs[hs[XD, XD]], 15]];
(* unabhaengig: X aus Eigenbasis *)
{ev, evec} = Eigensystem[CD]; ord = Ordering[ev]; ev = ev[[ord]]; V = Transpose[Normalize /@ evec[[ord]]];
Pt = ConjugateTranspose[V].PD.V;
Xt2 = Table[If[m == n, 0, -I Pt[[m, n]]/(ev[[n]] - ev[[m]])], {m, 3}, {n, 3}];
X2 = V.Xt2.ConjugateTranspose[V];
Print["K1: max|X_cf - X_Eigenbasis| = ", N[Max[Abs[Flatten[X2 - XD]]], 5]];
(* K3 symbolisch *)
nx = Sin[th] Cos[ph]; ny = Sin[th] Sin[ph]; nz = Cos[th];
Lnp = nx Lk[[1]] + ny Lk[[2]] + nz Lk[[3]];
q = {q1, q2, q3};
Print["K3: q.L.q = ", Simplify[q.Lnp.q], "; q.(Lnp.Lnp).q - (q.q - (n.q)^2) = ", Simplify[q.(Lnp.Lnp).q - (q.q - ({nx, ny, nz}.q)^2)]];
cd = Simplify[((1 - u1)/2 - (u2/(1 - u3)) (1 - ((1 - u3)/2)/(1 - u3)) - (1 - u2/(1 - u3)) (((1 - u3)/2)/(1 - u3)) u3) /. u1 -> 1 - u2 - u3];
Print["K3: Zaehler cos(delta_CP) = ", cd];
(* Mischung *)
K = 2/3; dnu = N[Pi/6 - phi, prec];
brann = Table[1 + Sqrt[6 K - 2] Cos[dnu + 2 Pi k/3], {k, 0, 2}];
lb = SortBy[brann, Abs]; cc = lb[[1]] - 1; bb2 = ((lb[[2]] - lb[[3]])^2 - cc^2)/8; bb = Sqrt[bb2];
Nh = {{1, bb, cc}, {bb, 1, -bb}, {cc, -bb, 1}};
{nev, nvec} = Eigensystem[Nh]; no = Ordering[nev, All, Abs[#1] < Abs[#2] &]; Un = Transpose[Normalize /@ nvec[[no]]];
mix[M_] := Module[{e, v, o, Ue, U, P2, s13, s12, s23, J, c12, c23, cosd, sind},
  {e, v} = Eigensystem[M]; o = Ordering[e, All, Abs[#1] < Abs[#2] &];
  Ue = Transpose[Normalize /@ v[[o]]]; U = ConjugateTranspose[Ue].Un; P2 = Abs[U]^2;
  s13 = P2[[1, 3]]; s12 = P2[[1, 2]]/(1 - s13); s23 = P2[[2, 3]]/(1 - s13);
  J = Im[U[[1, 1]] U[[2, 2]] Conjugate[U[[1, 2]]] Conjugate[U[[2, 1]]]];
  c12 = Sqrt[1 - s12]; c23 = Sqrt[1 - s23];
  cosd = (P2[[2, 1]] - s12 c23^2 - c12^2 s23 s13)/(2 Sqrt[s12 c12^2 s23 c23^2 s13]);
  sind = J/(Sqrt[s12 (1 - s12) s23 (1 - s23) s13] (1 - s13));
  {N[s12, 10], N[s13, 10], N[s23, 12], N[Mod[ArcTan[cosd, sind] 180/Pi, 360], 10]}];
Print["K5: C0 allein: ", mix[C0]];
Xorig[A_] := Dm.A.Dm;
Mexp[Xg_] := MatrixExp[I Xg].C0.MatrixExp[-I Xg];
Print["K5: nur Vektorteil: ", mix[Mexp[Xorig[Xv]]]];
Print["K5: nur Tensorteil: ", mix[Mexp[Xorig[Xt]]]];
Do[Print["K5: s = ", s, ": ", mix[Mexp[Xorig[Xv + s Xt]]]], {s, {0, 1/4, 1/2, 3/4, 1}}];
(* K2: zufaellige Drehungen (Euler), Mischung *)
SeedRandom[730];
Do[rot = RotationMatrix[RandomReal[{0, Pi}, WorkingPrecision -> 40], Normalize[RandomReal[{-1, 1}, 3, WorkingPrecision -> 40]]];
  Print["K2/K3: Drehung ", k, ": ", mix[rot.C0.Transpose[rot]]], {k, 5}];
(* Axiale Drehung: R C0 R^T = c + d L_n'^2 + b L_n'  mit n' = R n ; Test an einer Achse n' (Basis D) mit s12, s13 des Registers *)
np = Normalize[{0.561054, 0.56411, 0.605804}];
CDn = IdentityMatrix[3] + (Cos[d0] (2 IdentityMatrix[3] - 3 Ldot[np].Ldot[np]) + Sqrt[3] Sin[d0] Ldot[np])/Sqrt[2];
Print["K2: Achse n' (Basis D, aus Python-Minimum): ", mix[Dm.CDn.Dm]];
