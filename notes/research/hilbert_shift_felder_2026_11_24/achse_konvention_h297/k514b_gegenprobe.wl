(* k514b / H297: unabhängige Gegenprobe in Wolfram Language (exakt).
   Andere Formulierung als k514: komplexes Feld z = E + i B, s = z.z, Abbildungen als
   J_B z = i Conjugate[z], T z = Conjugate[z], Dualitätsdrehung z -> Exp[-I a] z (D: a = Pi/2 bzw. z -> i z bis auf Vorzeichen).
   Zustand: b_S = Re s/2u, b_C = Im s/2u, u = z.Conjugate[z]/2.
   Ausgabe: Liste von Zeilen, abgelegt in k514b_out.txt. Kernel ist zustandslos; ganzes Skript in einem Aufruf. *)
out = {};
say[x_] := AppendTo[out, x];
chk[name_, cond_] := say["[" <> If[TrueQ[cond], "ok", "FEHLER"] <> "] " <> name];
fmt[x_] := ToString[x, InputForm];

uOf[z_] := Simplify[ComplexExpand[z . Conjugate[z]]/2];
sOf[z_] := Simplify[ComplexExpand[z . z]];
bS[z_] := Simplify[ComplexExpand[Re[sOf[z]]]/(2 uOf[z])];
bC[z_] := Simplify[ComplexExpand[Im[sOf[z]]]/(2 uOf[z])];
JB[z_] := I Conjugate[z];
TT[z_] := Conjugate[z];
DD[z_] := I z;
par[z_] := -Conjugate[z];  (* Parität: E -> -E, B -> B *)

(* allgemeines Feld *)
ev = {e1, e2, e3}; mv = {m1, m2, m3};
zg = ev + I mv;
$Assumptions = Element[{e1, e2, e3, m1, m2, m3, bt, al, eta, th, bs, bc}, Reals] && 0 < bt < 1 && eta > 0;
cz[z_] := ComplexExpand[z];

say["W1 Wirkung der Abbildungen auf (b_S, b_C), allgemeines Feld"];
chk["J_B: (b_S, b_C) -> (-b_S, b_C)", Simplify[{bS[cz[JB[zg]]] + bS[zg], bC[cz[JB[zg]]] - bC[zg]}] === {0, 0}];
chk["T:   (b_S, b_C) -> (b_S, -b_C)", Simplify[{bS[cz[TT[zg]]] - bS[zg], bC[cz[TT[zg]]] + bC[zg]}] === {0, 0}];
chk["D:   (b_S, b_C) -> (-b_S, -b_C)", Simplify[{bS[cz[DD[zg]]] + bS[zg], bC[cz[DD[zg]]] + bC[zg]}] === {0, 0}];
chk["Parität: (b_S, b_C) -> (b_S, -b_C)", Simplify[{bS[cz[par[zg]]] - bS[zg], bC[cz[par[zg]]] + bC[zg]}] === {0, 0}];
pflux[z_] := Simplify[Cross[ComplexExpand[Re[z]], ComplexExpand[Im[z]]]];
chk["E x B: J_B kehrt um, T kehrt um, D erhält",
  Simplify[pflux[cz[JB[zg]]] + pflux[zg]] === {0, 0, 0} && Simplify[pflux[cz[TT[zg]]] + pflux[zg]] === {0, 0, 0} &&
   Simplify[pflux[cz[DD[zg]]] - pflux[zg]] === {0, 0, 0}];

say["W2 Frames auf b_S: R {1,0,0}, M E + i beta e_y, P, T; Gewichte"];
zR = {1, 0, 0}; zM = {1, I bt, 0}; zP = {1, I, 0}; zT = {bt, I, 0};
x = bt^2;
pE[z_] := Simplify[(1 + bS[z])/2];   (* Port von C_T: Anteil E^2/2u *)
pH[z_] := Simplify[(1 + bC[z])/2];   (* Port von C_HC: |E+B|^2/4u *)
say["  p_+(C_T):  R " <> fmt[pE[zR]] <> ", M " <> fmt[pE[zM]] <> ", P " <> fmt[pE[zP]] <> ", T " <> fmt[pE[zT]]];
say["  p_+(C_HC): R " <> fmt[pH[zR]] <> ", M " <> fmt[pH[zM]] <> ", P " <> fmt[pH[zP]] <> ", T " <> fmt[pH[zT]]];
chk["Gewichte 1 : x auf C_T (1, 1/(1+x), 1/2, x/(1+x))",
  Simplify[{pE[zR] - 1, pE[zM] - 1/(1 + x), pE[zP] - 1/2, pE[zT] - x/(1 + x)}] === {0, 0, 0, 0}];
chk["C_HC zeigt 1/2 für alle vier", {pH[zR], pH[zM], pH[zP], pH[zT]} === {1/2, 1/2, 1/2, 1/2}];
chk["p_+ als Energieanteil: E^2/(2u) allgemein", Simplify[(1 + bS[zg])/2 - ev . ev/(ev . ev + mv . mv)] === 0];
chk["C_HC-Port allgemein: |E+B|^2/(4u)", Simplify[(1 + bC[zg])/2 - (ev + mv) . (ev + mv)/(2 (ev . ev + mv . mv))] === 0];
pt[z_] := {bS[z], bC[z]};
chk["J_B: M <-> T, P fest, R -> Gegenpol",
  Simplify[pt[cz[JB[zM]]] - pt[zT]] === {0, 0} && Simplify[pt[cz[JB[zT]]] - pt[zM]] === {0, 0} && pt[cz[JB[zP]]] === pt[zP] && pt[cz[JB[zR]]] === {-1, 0}];
chk["D: M <-> T, P fest", Simplify[pt[cz[DD[zM]]] - pt[zT]] === {0, 0} && Simplify[pt[cz[DD[zT]]] - pt[zM]] === {0, 0} && pt[cz[DD[zP]]] === pt[zP]];
chk["T und Parität lassen R, M, P, T fest",
  And @@ Flatten[Table[{Simplify[pt[cz[TT[z]]] - pt[z]] === {0, 0}, Simplify[pt[cz[par[z]]] - pt[z]] === {0, 0}}, {z, {zR, zM, zP, zT}}]]];

say["W3 Frames auf b_C (r70): |E| = |B|, Winkel th; Parität und T tauschen M und T, J_B lässt fest"];
zc[t_] := {1, 0, 0} + I {Cos[t], Sin[t], 0};
chk["b_S = 0, b_C = cos th", Simplify[pt[zc[th]]] === {0, Cos[th]}];
chk["J_B fest; T, D, Parität: b_C -> -b_C",
  Simplify[pt[cz[JB[zc[th]]]]] === {0, Cos[th]} && Simplify[pt[cz[TT[zc[th]]]]] === {0, -Cos[th]} &&
   Simplify[pt[cz[DD[zc[th]]]]] === {0, -Cos[th]} && Simplify[pt[cz[par[zc[th]]]]] === {0, -Cos[th]}];

say["W4 Dublett: C_T = Bild von C_HC unter der Dualitätsdrehung um 45 Grad"];
s0 = IdentityMatrix[2]; sx = {{0, 1}, {1, 0}}; sy = {{0, -I}, {I, 0}}; sz = {{1, 0}, {0, -1}};
cH = (s0 + sx)/2; aH = (s0 - sx)/2; cT = (s0 + sz)/2; aT = (s0 - sz)/2;
rot[a_] := {{Cos[a], Sin[a]}, {-Sin[a], Cos[a]}};
sol = Select[{Pi/4, -Pi/4}, Simplify[Transpose[rot[#]] . cH . rot[#] - cT] === {{0, 0}, {0, 0}} &];
say["  Winkel mit R^T C_HC R = C_T: " <> fmt[sol]];
rq = rot[First[sol]];
chk["J_B -> T, T -> -J_B, sigma_y fest",
  Simplify[Transpose[rq] . sx . rq] === sz && Simplify[Transpose[rq] . sz . rq] === -sx && Simplify[Transpose[rq] . sy . rq] === sy];
chk["C R_a C = cos a C für C_T und C_HC",
  Simplify[cT . rot[al] . cT - Cos[al] cT] === {{0, 0}, {0, 0}} && Simplify[cH . rot[al] . cH - Cos[al] cH] === {{0, 0}, {0, 0}}];
say["  kleinstes n mit (3/4)^n < 1/256: " <> fmt[First[Select[Range[60], (3/4)^# < 1/256 &]]]];

say["W5 r27.1(b),(c) mit C_T"];
rho[s_, c_] := (s0 + s sz + c sx)/2;
ns[r_, cc_, aa_] := cc . r . cc + aa . r . aa;
stp[r_, a_, cc_, aa_] := ns[Transpose[rot[a]] . r . rot[a], cc, aa];
bl[r_] := Simplify[{Tr[r . sz], Tr[r . sx]}];
r1 = stp[rho[1, 0], Pi/6, cT, aT];
say["  von R, alpha = Pi/6: b = " <> fmt[bl[r1]] <> ", Eigenwerte " <> fmt[Eigenvalues[r1]] <>
   ", Entropie " <> fmt[N[-Total[# Log2[#] & /@ Eigenvalues[r1]], 10]] <> " bit"];
chk["Hopf-Zustand", bl[r1] === {1/2, 0} && Sort[Eigenvalues[r1]] === {1/4, 3/4}];
rk = stp[rho[1, 0], ArcTan[bt], cT, aT];
chk["Kickwinkel arctan beta: b_S = (1-x)/(1+x), Überleben 1/(1+x)",
  Simplify[bl[rk] - {(1 - x)/(1 + x), 0}] === {0, 0} &&
   Simplify[Tr[cT . Transpose[rot[ArcTan[bt]]] . rho[1, 0] . rot[ArcTan[bt]]] - 1/(1 + x)] === 0];
chk["allgemein: ein Schritt gibt (b_S cos 2a - b_C sin 2a, 0) oder mit anderem Drehsinn; zweiter Schritt Faktor cos 2a",
  Simplify[bl[stp[rho[bs, 0], al, cT, aT]] - {bs Cos[2 al], 0}] === {0, 0} && Simplify[bl[stp[rho[bs, bc], al, cT, aT]][[2]]] === 0];
chk["r70.2(c): nicht selektiv = (b_S, b_C) -> (b_S, 0)", Simplify[ns[rho[bs, bc], cT, aT] - rho[bs, 0]] === {{0, 0}, {0, 0}}];

say["W6 r28.1 mit gesteuertem W (Kronecker-Produkt, Teilspur), V1 und Bestand"];
ptr[m_] := Table[Sum[m[[2 (i - 1) + k, 2 (j - 1) + k]], {k, 2}], {i, 2}, {j, 2}];
meas[rs_, rd_, w_, pp_, pm_] := Module[{uu = KroneckerProduct[pp, s0] + KroneckerProduct[pm, w]},
   ptr[uu . KroneckerProduct[rs, rd] . ConjugateTranspose[uu]]];
dfac[rs_, red_, pp_, pm_] := Simplify[Norm[Flatten[pp . red . pm]]/Norm[Flatten[pp . rs . pm]]];
r6 = rot[Pi/6];
doCase[lab_, pp_, pm_, ref_, tref_, ops_] := Module[{sys = Transpose[r6] . ref . r6, res, dev, resb},
   res = Table[dfac[sys, meas[sys, tref, o[[2]], pp, pm], pp, pm], {o, ops}];
   dev = sy . sys . sy;
   resb = Table[dfac[sys, meas[sys, dev, o[[2]], pp, pm], pp, pm], {o, Most[ops]}];
   say["  " <> lab <> ": Bezugszustand D = " <> fmt[Thread[ops[[All, 1]] -> res]] <> "; Tachyon als Bild: " <>
     fmt[Thread[Most[ops][[All, 1]] -> resb]] <> "; Portgewichte " <>
     fmt[Simplify[{Tr[meas[sys, tref, ops[[1, 2]], pp, pm] . pp], Tr[meas[sys, tref, ops[[1, 2]], pp, pm] . pm]}]]];
   {res, resb}];
c1 = doCase["Bestand (C_HC, Tachyon b_C = -1)", cH, aH, rho[0, 1], rho[0, -1], {{"J_B", sx}, {"T", sz}, {"C=-1", -s0}}];
c2 = doCase["V1 (C_T, Tachyon b_S = -1)", cT, aT, rho[1, 0], rho[-1, 0], {{"J_B", sx}, {"T", sz}, {"C=-1", -s0}}];
chk["Bestand: ideal über T; Bild des Systems 1/2 über J_B, Sqrt[3]/2 über T", c1 === {{1, 0, 1}, {1/2, Sqrt[3]/2}}];
chk["V1: ideal über J_B; Bild des Systems Sqrt[3]/2 über J_B, 1/2 über T", c2 === {{0, 1, 1}, {Sqrt[3]/2, 1/2}}];
swap = {{1, 0, 0, 0}, {0, 0, 1, 0}, {0, 1, 0, 0}, {0, 0, 0, 1}};
usw = Cos[th] IdentityMatrix[4] - I Sin[th] swap;
rr = rho[bs, bc];
redsw = ptr[usw . KroneckerProduct[rr, sy . rr . sy] . ConjugateTranspose[usw]];
chk["r28.1(c): Teiltausch gibt b -> cos(2 th) b", FullSimplify[bl[redsw] - Cos[2 th] {bs, bc}] === {0, 0}];

say["W7 Schub quer zum reinen E-Feld (r70.1(b) auf b_S)"];
g = Cosh[eta]; v = {0, 0, Tanh[eta]};
e0 = {1, 0, 0}; b0 = {0, 0, 0};
eb = g (e0 + Cross[v, b0]); bb = g (b0 - Cross[v, e0]);
zb = eb + I bb;
chk["b_S = sech 2eta, b_C = 0", FullSimplify[bS[zb] - Sech[2 eta]] === 0 && bC[zb] === 0];
chk["b_3 = |E x B|/u = tanh 2eta", FullSimplify[Norm[Cross[eb, bb]]/uOf[zb] - Tanh[2 eta], eta > 0] === 0];
chk["|B|/|E| = tanh eta", FullSimplify[Norm[bb]/Norm[eb] - Tanh[eta], eta > 0] === 0];
chk["sech(2 artanh beta) = (1-x)/(1+x)", FullSimplify[Sech[2 ArcTanh[bt]] - (1 - x)/(1 + x), 0 < bt < 1] === 0];
chk["cos(2 arctan beta) = (1-x)/(1+x)", FullSimplify[Cos[2 ArcTan[bt]] - (1 - x)/(1 + x)] === 0];

say["W8 V2: C_HC bleibt Port, Frames auf b_S"];
v2a = stp[rho[1, 0], Pi/6, cH, aH];
v2k = stp[rho[1, 0], ArcTan[bt], cH, aH];
say["  ein Schritt bei Pi/6 von R: b = " <> fmt[bl[v2a]] <> "; bei arctan beta: b = " <> fmt[FullSimplify[bl[v2k], 0 < bt < 1]]];
chk["nicht Hopf: |b| = Sqrt[3]/2 auf der Achse b_C", Abs /@ bl[v2a] === {0, Sqrt[3]/2}];
chk["Weg 2 endet bei |b_C| = 2 beta/(1+x) = b_3(M)", FullSimplify[Abs[bl[v2k][[2]]] - 2 bt/(1 + x), 0 < bt < 1] === 0];
chk["nicht selektiver Schritt ohne Drehung: R -> b = 0", bl[ns[rho[1, 0], cH, aH]] === {0, 0}];

say["W9 Zahlen bei beta_sym = 0.5494056"];
nb = 5494056/10000000;
say["  1/(1+x) = " <> fmt[N[1/(1 + nb^2), 10]] <> ", 1/gamma_L = " <> fmt[N[(1 - nb^2)/(1 + nb^2), 10]] <>
   ", b_3(M) = " <> fmt[N[2 nb/(1 + nb^2), 10]] <> ", Kickwinkel = " <> fmt[N[ArcTan[nb]/Degree, 10]] <> " Grad, Winkel vom Pol = " <>
   fmt[N[ArcCos[(1 - nb^2)/(1 + nb^2)]/Degree, 10]] <> " Grad"];
say["Fehlerzeilen: " <> fmt[Count[out, s_String /; StringStartsQ[s, "[FEHLER]"]]] <> ", ok-Zeilen: " <> fmt[Count[out, s_String /; StringStartsQ[s, "[ok]"]]]];
StringRiffle[out, "\n"]
