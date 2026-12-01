(* k536b: Gegenprobe zu k536 (Test H312), Wolfram Language, exakt. Eigene 2x2-Darstellung und eigenes Wandprodukt. *)
pr[x__] := Print[x];
(* --- Teil A: 2x2-Darstellung i^2 = -1, j^2 = +1, k = j i *)
ii = {{0, -1}, {1, 0}}; jj = {{1, 0}, {0, -1}}; kk = jj . ii; id = IdentityMatrix[2];
ep = (id + jj)/2; em = (id - jj)/2; np = em . ii . ep; nm = ep . ii . em;
pr["A1 Ordnungssatz: ", Table[{X . ep == em . X . ep, ep . X == ep . X . em, ep . X . ep == 0 id, X . ep + ep . X == X, (X . ep) . (X . ep) == 0 id}, {X, {ii, kk}}]];
pr["A1 n+ = (i - k)/2: ", np == (ii - kk)/2, "; n- = (i + k)/2: ", nm == (ii + kk)/2, "; (A n+ + B n-)^2 = ", Simplify[(A np + B nm) . (A np + B nm)]];
(* Reversion: i, j fest, k -> -k; in dieser Darstellung x -> j.Transpose[x].j *)
rev[x_] := jj . Transpose[x] . jj;
pr["A2 Reversion: rev(i) = i, rev(j) = j, rev(k) = -k: ", {rev[ii] == ii, rev[jj] == jj, rev[kk] == -kk}, "; rev(n+) = n-: ", rev[np] == nm];
(* Spinorform *)
sx = PauliMatrix[1]; sy = PauliMatrix[2]; sz = PauliMatrix[3];
f[e_, b_] := (e + I b) . {sx, sy, sz}/2;
rot = RotationMatrix[{{0, 0, 1}, {a1, a2, a3}}] /. {a1 -> 2/7, a2 -> 3/7, a3 -> 6/7};
n3 = rot . {1, 0, 0}; e3 = rot . {0, 1, 0}; b3 = rot . {0, 0, 1};
ff = f[e3, b3]; Pp = (IdentityMatrix[2] + n3 . {sx, sy, sz})/2; Pm = (IdentityMatrix[2] - n3 . {sx, sy, sz})/2;
pr["A3 Nullfeld mit E x B = n (gedrehtes Dreibein): f^2 = 0: ", Simplify[ff . ff] == 0 IdentityMatrix[2], "; f = P+ f P-: ", Simplify[ff - Pp . ff . Pm] == 0 IdentityMatrix[2]];
pr["A3 Zerlegung f(E = y, B = t z) = (1+t)/2 f(+x) + (1-t)/2 f(-x): ", Simplify[f[{0, 1, 0}, {0, 0, t}] - (1 + t)/2 f[{0, 1, 0}, {0, 0, 1}] - (1 - t)/2 f[{0, 1, 0}, {0, 0, -1}]] == 0 IdentityMatrix[2]];
beta = 5494056/10000000; gam = 18646998/10000000;
pr["A3 Gegenwelle/Welle fuer M: ", N[(1 - beta)/(1 + beta), 8], "; Energieanteil ", N[((1 - beta)/(1 + beta))^2/(1 + ((1 - beta)/(1 + beta))^2), 8], "; fliessend ", N[2 beta/(1 + beta^2), 8]];
(* --- Teil B *)
ad[x_] := MatrixExp[eta jj/2] . x . MatrixExp[-eta jj/2];
pr["B1 Ad(exp(eta j/2)): n+ -> ", Simplify[ad[np] . PseudoInverse[np] // Tr], " n+, n- -> ", Simplify[ad[nm] . PseudoInverse[nm] // Tr], " n-"];
ric[t_] := A + B t^2;
pr["B2 t -> 1/t: tau' = ", Simplify[D[1/t, t] ric[t] /. t -> 1/tau], ";  t -> -1/t: tau' = ", Simplify[D[-1/t, t] ric[t] /. t -> -1/tau], ";  t -> -t: tau' = ", Simplify[-ric[t] /. t -> -tau], ";  t -> lam t: tau' = ", Simplify[lam ric[t] /. t -> tau/lam]];
(* Wandprodukt *)
cj[x_] := Prepend[-Rest[x], First[x]];
mul[x_, y_, gs_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, c, d, g = Last[gs], in = Most[gs]},
    a = Take[x, h]; b = Drop[x, h]; c = Take[y, h]; d = Drop[y, h];
    Join[mul[a, c, in] + g mul[cj[d], b, in], mul[d, a, in] + mul[b, cj[c], in]]]];
unit[n_, a_] := UnitVector[n, a + 1];
LL[gs_, x_] := Transpose[Table[mul[x, unit[2^Length[gs], b], gs], {b, 0, 2^Length[gs] - 1}]];
RR[gs_, x_] := Transpose[Table[mul[unit[2^Length[gs], b], x, gs], {b, 0, 2^Length[gs] - 1}]];
muster[n_] := Select[Tuples[{-1, 1}, n], Last[#] == 1 &];
Do[
  Module[{dim = 2^Length[gs], h, Le, Re, Dd, ev, Vm, Vp, sq, pair, rk, xp, xm, u, ker, bsp},
   h = dim/2; Le = LL[gs, unit[dim, h]]; Re = RR[gs, unit[dim, h]]; Dd = Le - Re;
   ev = Tally[Eigenvalues[Dd]];
   Vm = NullSpace[Dd + 2 IdentityMatrix[dim]]; Vp = NullSpace[Dd - 2 IdentityMatrix[dim]];
   sq = Table[Symbol["c" <> ToString[q]], {q, Length[Vm]}];
   pair = Table[First[mul[Vm[[a]], Vp[[b]], gs] + mul[Vp[[b]], Vm[[a]], gs]], {a, Length[Vm]}, {b, Length[Vp]}];
   rk = MatrixRank[pair];
   bsp = If[Length[Vm] >= 2,
     xp = Vm[[1]] + 2 Vm[[2]]; ker = NullSpace[{Table[First[mul[xp, Vp[[b]], gs] + mul[Vp[[b]], xp, gs]], {b, Length[Vp]}]}];
     xm = First[ker] . Vp; u = xp + xm;
     {"|u^2| = ", Max[Abs[mul[u, u, gs]]], ", exp(s L_u) 1 = 1 + s u: ", Simplify[MatrixExp[s LL[gs, u]] . unit[dim, 0] - unit[dim, 0] - s u] == ConstantArray[0, dim]},
     {"Null-Kegel = zwei Strahlen"}];
   pr["B3/B4 Muster ", gs, ": Eigenwerte von ad_e ", ev, "; allgemeines Element des Raums zu -2 hat Quadrat 0: ",
    Expand[mul[sq . Vm, sq . Vm, gs]] == ConstantArray[0, dim], "; e x = -x, x e = +x dort: ", {Le . (sq . Vm) == -(sq . Vm), Re . (sq . Vm) == sq . Vm} // Simplify,
    "; Rang der Paarung ", rk, "; ", Sequence @@ bsp]],
  {gs, Join[muster[2], muster[3], muster[4]]}];
(* --- Teil C *)
gen = om ii - kap/2 em; ntr = gen - Tr[gen]/2 id;
pr["C2a spurfreier Teil = om i + (kap/4) j: ", Simplify[ntr - om ii - kap/4 jj] == 0 id, "; Quadrat = ", Simplify[(ntr . ntr)[[1, 1]]], "; Hinweg-Block ", ntr[[2, 1]], ", Rueckweg-Block ", -ntr[[1, 2]]];
psi = Simplify[MatrixExp[s gen /. kap -> 4 om] . {1, 0}];
pr["C2a am Null-Punkt kap = 4 om: Verhaeltnis von R aus = ", Simplify[psi[[2]]/psi[[1]]], "; bei om = 1, s = p0: ", N[(Log[3]/2)/(1 + Log[3]/2), 8]];
rd[q_?NumericQ] := Module[{p = MatrixExp[Log[3]/2 (ii - q/2 em)] . {1, 0}}, p[[2]]/p[[1]]];
pr["C2a eingestellter Punkt: kap/om mit Ablesung = p0: ", N[q /. FindRoot[rd[q] == Log[3]/2, {q, 0.5, 1}, WorkingPrecision -> 20], 8]];
Ab = {{0, -2}, {2, -Gam}};
pr["C2b Grenzfall der Scheibe: Diskriminante ", Factor[Discriminant[CharacteristicPolynomial[Ab, x], x]], "; bei Gam = 4: nilpotenter Teil ", (Ab /. Gam -> 4) + 2 id, ", Kern ", NullSpace[(Ab /. Gam -> 4) + 2 id]];
les[g_?NumericQ] := Module[{v = MatrixExp[Log[3]/2 (Ab /. Gam -> g)] . {1, 0}}, Sqrt[(1 - v[[1]])/(1 + v[[1]])]];
pr["C2b Wurzel-Ablesung bei p0 fuer Gam = 0, 1, 2, 4, 8: ", N[les /@ {0, 1, 2, 4, 8}, 8], "; gleich p0 bei Gam = ", N[g /. FindRoot[les[g] == Log[3]/2, {g, 0.5, 1.5}, WorkingPrecision -> 20], 8]];
(* C3 Sprungoperator n+ *)
rho = {{r11[s], r12[s]}, {r21[s], r22[s]}};
lind = np . rho . Transpose[np] - (Transpose[np] . np . rho + rho . Transpose[np] . np)/2;
sol = DSolve[Join[Thread[Flatten[D[rho, s]] == Flatten[lind]], {r11[0] == 1, r12[0] == 0, r21[0] == 0, r22[0] == 0}], {r11, r12, r21, r22}, s][[1]];
pr["C3 Sprungoperator n+: p+ = ", r11[s] /. sol, ", p-/p+ = ", Simplify[(r22[s]/r11[s]) /. sol], "; bei s = p0: ", Simplify[(r22[s]/r11[s]) /. sol /. s -> Log[3]/2], " = ", N[Sqrt[3] - 1, 8]];
(* --- Teil D *)
pr["D t* = 1/Sqrt|B/A|, ln t*, Schritte jenseits von P: ", Table[{r, N[1/Sqrt[Abs[r]], 8], N[Log[1/Sqrt[Abs[r]]], 6], N[Log[1/Sqrt[Abs[r]]]/(-Log[beta]), 5]}, {r, {-42/10000, 18/10000, 86/10000}}]];
(* --- Teil E *)
pr["E [L_e, R_e] = 0 in allen Mustern mit 2 bis 4 Waenden: ", And @@ Table[Module[{dim = 2^Length[gs], Le, Re}, Le = LL[gs, unit[dim, dim/2]]; Re = RR[gs, unit[dim, dim/2]]; Le . Re == Re . Le], {gs, Join[Tuples[{-1, 1}, 2], Tuples[{-1, 1}, 3], Tuples[{-1, 1}, 4]]}]];
