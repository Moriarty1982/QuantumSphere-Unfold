(* k784 - Wolfram-Gegenprobe: Wandeinheit (i-b), Gitter aus der Ganghoehe, Tiefe als Schranke *)
(* Stand 09.12.2026. Erwartungswerte VOR dem Lauf notiert (aus run/k784_out.txt und k784b):
   beta(r=1,k=4) = 0.549417509080936107578387704768...  (korrekte 30. Stelle: ...768)
   Gitter A und B: einziger Fenster-Treffer (r=1, k=4); Gitter C: kein Treffer
   Blatt-Zeile n = 8; Sensitivitaet beta(1/2) = 0.6096747212261577927451639... kein Fenster
   Nicht blind (beta/Fenster sind Bestand); geprueft werden die Identitaeten und
   Abzaehlungen auf Wolfram-Basis. Werkzeugwahl siehe AGENTS.md. *)

tau0 = -2 ArcTan[3/Sqrt[2]];
d = Log[3]/2;
tau0n = N[tau0, 60];
dn = N[d, 60];

Print["W1 Ganghoehe p = 2 Pi/K = Pi (K = 2): ", Simplify[2 Pi/2 - Pi] === 0];

Print["W2 Ungleichungen exakt: 1/2 < d = ", FullSimplify[1/2 < Log[3]/2],
  " ; ln 3 > 1 = ", FullSimplify[Log[3] > 1], " ; 3 > E = ", FullSimplify[3 > E]];

Print["W3 ceiling(2d)/2 = ", Ceiling[N[2 d, 50]]/2, "   (Erwartung 1)   ;   ceiling(4d)/4 = ",
  Ceiling[N[4 d, 50]]/4, "   (Erwartung 3/4)"];

beta1 = 2/(4 + tau0/(2 Pi));
Print["W4 Anker-Identitaet exakt: 8 Pi/beta - 2 tau0 - 16 Pi = ",
  FullSimplify[8 Pi/beta1 - 2 tau0 - 16 Pi]];

Print["W5 beta(r=1,k=4) = ", N[beta1, 30]];

val1 = N[beta1, 50];
Print["W6 im Fenster [0.54907; 0.54978]: ", 54907/100000 <= val1 <= 54978/100000];

(* Gitter-Scans: k per Ceiling bei 50 Stellen, beta bei 50 Stellen, Fenster exakt *)
kMin[w_] := Ceiling[N[2 Sqrt[2] w - tau0/(2 Pi), 50]];
betaOf[w_] := Module[{k = kMin[w]}, {k, N[2 w, 50]/(k + tau0n/(2 N[Pi, 60]))}];

scan[liste_] := Module[{res = {}, k, b},
  Do[
    If[N[w, 50] < dn, Continue[]];
    {k, b} = betaOf[w];
    If[54907/100000 <= b <= 54978/100000, AppendTo[res, {w, k, N[b, 20]}]],
    {w, liste}];
  res];

gA = Table[z/2, {z, 1, 10}];
gB = Table[z/4, {z, 1, 20}];
gC = Select[Table[z/4, {z, 1, 20}], OddQ[4 #] &];

tA = scan[gA]; tB = scan[gB]; tC = scan[gC];
Print["W7 Gitter A Treffer (w, k, beta): ", tA, "   (Erwartung: nur {1, 4, 0.5494175...})"];
Print["W8 Gitter B Treffer (w, k, beta): ", tB, "   (Erwartung: nur {1, 4, 0.5494175...})"];
Print["W9 Gitter C Treffer: ", tC, "   (Erwartung: leer)"];

(* Sensitivitaet *)
{kH, bH} = betaOf[1/2];
Print["W10 beta(1/2), k = ", kH, ": ", N[bH, 30], "  im Fenster: ",
  54907/100000 <= bH <= 54978/100000, "   (Erwartung: k = 2, 0.6096747... , kein Treffer)"];

(* Blatt-Zeile: 4 Pi/beta = tau0 + n Pi  ->  n = 8 *)
nBlatt = FullSimplify[(4 Pi/beta1 - tau0)/Pi];
Print["W11 Blatt-Zeile n = ", nBlatt, "   (Erwartung 8)"];

Print["Fazit: Erwartungen bestätigt, wenn W2 alle True, W3 = 1 und 3/4, W4 = 0,"];
Print["W6 True, W7/W8 genau der eine Treffer, W9 leer, W10 kein Treffer, W11 = 8."];
