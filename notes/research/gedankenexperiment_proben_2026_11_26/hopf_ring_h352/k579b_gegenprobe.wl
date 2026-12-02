(* k579b: unabhaengige Gegenprobe zu H352 in Wolfram Language (zwei Aufrufe wegen 60-s-Grenze des Dienstes; Ausgabe in k579b_out.txt).
   Teil 1 exakt: Einlaufwinkel psi_A, tan psi_A, cos^2 psi_A, Drehung von A nach B, tau fuer w = 0, +-1; Liste K-b.
   Teil 2 Verschlingung: Linie (Drehwinkel aus der x^3-Kurve, Ringwinkel aus s) auf einem Standardtorus R = 3, r = 1 (andere Einbettung als k579,
   gleiche Isotopieklasse), Hals mit festem psi, Gauss-Summe zweier Kopien (Versatz 90 Grad), 240 Stuetzstellen. *)

(* ---- Teil 1 ---- *)
c = 1/Sqrt[2]; a = {0, c, c}; e1 = {1, 0, 0}; e2 = Cross[a, e1];
p[t_] := {Cos[45 Degree t^3] Cos[90 Degree t], Cos[45 Degree t^3] Sin[90 Degree t], Sin[45 Degree t^3]};
d = Simplify[D[p[t], t] /. t -> -1];
psiA = FullSimplify[ArcTan[d . e1, d . e2]];
Print["psi_A exakt = ", psiA, " = ", N[psiA/Degree, 10], " Grad"];
Print["tan psi_A = ", FullSimplify[(d . e2)/(d . e1)], "; cos^2 psi_A = ", FullSimplify[Cos[psiA]^2]];
Print["Drehung von A nach B = -2 psi_A = ", N[-2 psiA/Degree, 10], " Grad; tau fuer w = 0, +1, -1: ", N[{2 psiA, 2 psiA + 2 Pi, 2 psiA - 2 Pi}/Degree, 8]];
B = 0.5494056; gL = (1 + B^2)/(1 - B^2); h = 1/Sqrt[3.];
ps = N[ArcTan[3/Sqrt[2]]];
cl = {ps, ps/Pi, 1 - ps/Pi, (Pi - 2 ps)/(2 Pi), 2/11., 9/11., 3/Sqrt[2.], Cos[ps], Sin[ps]};
zl = {B, B^2, h, gL, gL/2, 1/gL, B Sqrt[3], 1 - B Sqrt[3], 2 - gL, ArcTanh[B], ArcTanh[h], ArcTanh[B]/ArcTanh[h], 0.25};
rel = Flatten[Table[Abs[x/z - 1], {x, cl}, {z, zl}]];
Print["K-b: ", Length[rel], " Vergleiche, Treffer < 10^-3: ", Count[rel, r_ /; r < 10^-3], "; kleinste relative Abweichung = ", NumberForm[Min[rel], 4]];

(* ---- Teil 2 (eigener Aufruf) ---- *)
c = N[1/Sqrt[2]]; a = {0., c, c}; e1 = {1., 0, 0}; e2 = Cross[a, e1];
p[t_] := {Cos[Pi/4 t^3] Cos[Pi/2 t], Cos[Pi/4 t^3] Sin[Pi/2 t], Sin[Pi/4 t^3]};
psA = -ArcTan[3/Sqrt[2.]]; R0 = 3.; hals = 0.3;
tor[phi_, psi_] := {(R0 + Cos[psi]) Cos[phi], (R0 + Cos[psi]) Sin[phi], Sin[psi]};
ts = N[Range[-1 + 10^-4, 1 - 10^-4, 2/240]];
unwrap[l_] := FoldList[#1 + Mod[#2 - #1 + Pi, 2. Pi] - Pi &, First[l], Rest[l]];
sv = (p[#] . a) & /@ ts; psiv = unwrap[ArcTan[p[#] . e1, p[#] . e2] & /@ ts];
linie[tauDeg_, delta_] := Module[{tau = tauDeg Degree // N, phis, psis, psB, w, fh, bo},
  phis = (Pi - hals/2) sv; psis = psiv + tau (sv + 1)/2;
  psB = Last[psis]; w = Round[(psB - First[psis])/(2 Pi)];
  fh = N[Most[Rest[Subdivide[Pi - hals/2, Pi + hals/2, 20]]]];
  bo = If[Abs[psB - (First[psis] + 2 Pi w)] > 10^-2, N[Most[Rest[Subdivide[psB, First[psis] + 2 Pi w, 40]]]], {}];
  {N[Join[MapThread[tor, {phis, psis + delta}], tor[#, psB + delta] & /@ fh, tor[N[Pi + hals/2], # + delta] & /@ bo]], w, N[(psB - (First[psis] + 2 Pi w))/Degree]}];
gauss2[X_, Y_] := Module[{X2 = RotateLeft[X], Y2 = RotateLeft[Y], mx, my, dx, dy, B1, rv, q, s = 0.},
  mx = (X + X2)/2; my = (Y + Y2)/2; dx = X2 - X; dy = Y2 - Y; B1 = Transpose[dy];
  Do[rv = Transpose[my]; rv = {mx[[i, 1]] - rv[[1]], mx[[i, 2]] - rv[[2]], mx[[i, 3]] - rv[[3]]}; q = dx[[i]];
   s += Total[((q[[2]] B1[[3]] - q[[3]] B1[[2]]) rv[[1]] + (q[[3]] B1[[1]] - q[[1]] B1[[3]]) rv[[2]] + (q[[1]] B1[[2]] - q[[2]] B1[[1]]) rv[[3]])/(rv[[1]]^2 + rv[[2]]^2 + rv[[3]]^2)^(3/2)], {i, Length[mx]}];
  s/(4 Pi)];
Do[With[{L0 = linie[tau, 0.], L1 = linie[tau, N[Pi/2]]},
   Print["tau = ", NumberForm[tau, {7, 3}], " Grad: w = ", L0[[2]], ", Rest (Knick) = ", NumberForm[L0[[3]], {6, 3}], " Grad, Punkte ", Length[L0[[1]]], ", Verschlingung (Versatz 90) = ", NumberForm[gauss2[L0[[1]], L1[[1]]], {5, 3}]]],
  {tau, N[{2 psA, 2 psA + 2 Pi, 2 psA - 2 Pi, Pi}/Degree]}];
