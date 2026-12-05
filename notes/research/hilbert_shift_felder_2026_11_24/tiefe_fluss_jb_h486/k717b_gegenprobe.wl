(* k717b Gegenprobe H486, Wolfram Language (zustandslos). K1 vollstaendig, K3 (24 Kombinationen), K5. K2 (numerischer Turm) NICHT in Wolfram umgesetzt (nur Python k717).
   Konvention wie k717: t = xe/x0, rho(S) f = -(xe d0 f + x0 de f), Fluss f o e^{-sS}. Geschuetzte Symbole vermieden (xz statt x0-Variablenname-Kollision nicht noetig; E, I, K, N, C, D, S nicht als Namen). *)
Sh = {{0, 1}, {1, 0}};
(* beta_sym aus Zaehlsumme N=2, Casimir-Flaeche^2 = k(k+2)/3, gamma = -Log2[x], beta = Sqrt[(gamma-1)/(gamma+1)] *)
fsum[x_?NumericQ] := Sum[2 x^Sqrt[k (k + 2)/3], {k, 1, 300}];
xsol = x /. FindRoot[fsum[x] == 1, {x, 0.27}, WorkingPrecision -> 30, AccuracyGoal -> 20];
gam = -Log[2, xsol]; bsym = Sqrt[(gam - 1)/(gam + 1)];
Print["K5 x = ", N[xsol, 15], "; gamma = ", N[gam, 15], "; beta_sym = ", N[bsym, 15], "; |beta - 0.5494056| = ", N[Abs[bsym - 0.5494056], 5]];
Print["K5 1/2 Log[3] = ", N[Log[3]/2, 15], "; ArcTanh[1/2] = ", N[ArcTanh[1/2], 15], "; Differenz exakt: ", Simplify[ArcTanh[1/2] - Log[3]/2], "; beta_sym - 1/2 Log[3] = ", N[bsym - Log[3]/2, 8]];
(* K1a *)
Do[
  g = MatrixExp[sg s Sh]; gc = Cosh[s] IdentityMatrix[2] + sg Sinh[s] Sh;
  Print["K1a sg=", sg, " MatrixExp - (cosh 1 + sg sinh S) = ", Simplify[g - gc // ExpToTrig]];
  v = gc . {1, tt}; tp = Simplify[v[[2]]/v[[1]]];
  Print["K1a t' = ", tp, "; Differenz zu (t + sg Tanh s)/(1 + sg t Tanh s): ", Simplify[(tp - (tt + sg Tanh[s])/(1 + sg tt Tanh[s])) // TrigToExp]];
  Print["K1a Bild von t=0 bei s=ArcTanh[b]: ", Simplify[(tp /. tt -> 0) /. s -> ArcTanh[b]], "; numerisch b=beta_sym: ", N[(tp /. tt -> 0) /. s -> ArcTanh[bsym], 12]];
  Print["K1a Fixpunkte: ", Solve[(tt + sg Tanh[s])/(1 + sg tt Tanh[s]) == tt, tt], "; Bild t=oo: ", Limit[(tt + sg Tanh[s])/(1 + sg tt Tanh[s]), tt -> Infinity]],
  {sg, {1, -1}}];
Print["K1a ArcTanh[1/beta_sym] = ", N[ArcTanh[1/bsym], 12], " (Realteil ", N[Re[ArcTanh[1/bsym]], 12], ", Im/Pi = ", N[Im[ArcTanh[1/bsym]]/Pi, 6], "); ArcTanh[beta_sym] = ", N[ArcTanh[bsym], 12]];
Print["K1a Reell: Reduce[Tanh[s]==1/beta_sym, s, Reals] = ", Reduce[Tanh[s] == 1/bsym, s, Reals]];
(* K1b *)
rS[F_] := Expand[-(xe D[F, xz] + xz D[F, xe])];
EE[F_] := Expand[xz D[F, xz] + xe D[F, xe]];
Dw[F_] := Expand[EE[F] + w F];
Pe[F_] := Expand[D[F, xe]];
Ke[F_] := Expand[2 xe (EE[F] + w F) - (xz^2 + xe^2) D[F, xe]];
Do[
  mons = Table[xz^(k - i) xe^i, {i, 0, k}];
  Print["K1b k=", k, ": Dw m/m - (k+w) = ", Union[Simplify[Dw[#]/# - (k + w)] & /@ mons], "; [rho(S),Dw] = ", Union[Simplify[rS[Dw[#]] - Dw[rS[#]]] & /@ mons],
    "; Grade d_e: ", Union[Exponent[Pe[#] /. {xz -> u, xe -> u}, u] & /@ mons], " (soll ", k - 1, "); Grade K_e: ", Union[Exponent[Ke[#] /. {xz -> u, xe -> u}, u] & /@ mons], " (soll ", k + 1, ")"],
  {k, 1, 8}];
Print["K1b [rho(S), d_e] F = ", Simplify[rS[Pe[Fn[xz, xe]]] - Pe[rS[Fn[xz, xe]]]]];
Print["K1b [rho(S), K_e] F = ", Simplify[rS[Ke[Fn[xz, xe]]] - Ke[rS[Fn[xz, xe]]]]];
Print["K1b [rho(S), D_w] F = ", Simplify[rS[Dw[Fn[xz, xe]]] - Dw[rS[Fn[xz, xe]]]]];
mons4 = Flatten[Table[xz^(d - i) xe^i, {d, 0, 4}, {i, 0, d}]]; cf = Array[ff, Length[mons4]]; Fg = cf . mons4;
resid = Expand[aa Dw[Fg] + bb Pe[Fg] + cc Ke[Fg] - rS[Fg]];
eqs = DeleteCases[Union[Flatten[Table[Coefficient[Coefficient[resid, xz, i], xe, j] , {i, 0, 4}, {j, 0, 4}]]], 0];
eqs2 = DeleteCases[Union[Flatten[Table[Coefficient[e, cf[[m]]], {e, eqs}, {m, Length[cf]}]]], 0];
Print["K1b Ansatz a Dw + b d_e + c K_e = rho(S): Gleichungen ", Length[eqs2], "; Loesungen {a,b,c} (w beliebig): ", Solve[eqs2 == 0 /. List -> And, {aa, bb, cc}] ];
Print["K1b Solve[..., {a,b,c,w}] (w mitgeloest): ", Solve[And @@ (# == 0 & /@ eqs2), {aa, bb, cc, w}]];
Print["K1b Eigenwerte rho_k(S) auf Sym^k: ", Table[Sort[Eigenvalues[Transpose[Table[Coefficient[rS[xz^(k - ii) xe^ii], xz^(k - r) xe^r], {ii, 0, k}, {r, 0, k}]]]], {k, 1, 8}]];
(* K3 *)
exps = {"a=k" -> (# &), "a=k+1" -> (# + 1 &), "a=Sqrt[k(k+2)]" -> (Sqrt[# (# + 2)] &), "a=k/2" -> (#/2 &), "a=(k+1)/2" -> ((# + 1)/2 &), "a=Sqrt[k(k+2)]/2" -> (Sqrt[# (# + 2)]/2 &)};
wts = {"Intensitaet" -> 2, "Amplitude" -> 1};
win = {0.549074, 0.549784};
rows = {};
Do[Do[Do[
   af = ex[[2]]; cx = wt[[2]];
   ge = ex[[1]];
   If[ge == "a=k" || ge == "a=k/2", 
     q = 1/(nn + 1); r = If[ge == "a=k", 1, 1/2]; eta = Log[nn + 1]/(cx r),
     If[ge == "a=k+1" || ge == "a=(k+1)/2",
       q = (-1 + Sqrt[1 + 4 nn])/(2 nn); r = If[ge == "a=k+1", 1, 1/2]; eta = -Log[q]/(cx r),
       eta = ee /. FindRoot[Sum[nn Exp[-cx af[k] ee], {k, 1, 400}] == 1, {ee, 0.5}, WorkingPrecision -> 30, AccuracyGoal -> 20]]];
   (* Kontrolle der Summe bei eta *)
   chk = Sum[nn Exp[-cx af[k] N[eta, 40]], {k, 1, 600}] - 1;
   AppendTo[rows, {nn, wt[[1]], ge, N[eta, 13], N[Tanh[eta], 13], win[[1]] <= N[eta] <= win[[2]], win[[1]] <= N[Tanh[eta]] <= win[[2]], N[chk, 3]}],
   {ex, exps}], {wt, wts}], {nn, {2, 1}}];
Print["K3 Spalten: N, Gewicht, Exponent, eta, tanh eta, eta im Fenster, tanh eta im Fenster, Summenrest-1"];
Scan[Print["K3 ", #] &, rows];
Print["K3 Zahl Kombinationen: ", Length[rows], "; Treffer beta=eta: ", Count[rows, r_ /; r[[6]]], " ", Select[rows, #[[6]] &][[All, {1, 2, 3}]], "; Treffer beta=tanh eta: ", Count[rows, r_ /; r[[7]]], " ", Select[rows, #[[7]] &][[All, {1, 2, 3}]]];
Print["K3 Hauptvariante exakt: Solve[2 qq/(1-qq) == 1, qq] = ", Solve[2 qq/(1 - qq) == 1, qq], "; eta = ", Log[3]/2, " = ", N[Log[3]/2, 15], "; tanh eta = ", FullSimplify[Tanh[Log[3]/2]]];
