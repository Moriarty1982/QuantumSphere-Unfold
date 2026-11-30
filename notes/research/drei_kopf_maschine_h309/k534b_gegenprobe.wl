(* k534b: Wolfram-Gegenprobe zu H310. Kreuzungsgleichung, Zahl der Kanaele, Schwellen, Regel 110 auf wachsendem Ring. *)
out = {};
pr[s__] := AppendTo[out, StringJoin[ToString /@ {s}]];
phi = {0, 2 Pi/3, 4 Pi/3}; (* L1, L2, S *)

(* C-A1 herleiten: Ort von S bei t1 gleich Ort von Kopf j bei t2, mit a = t1 + phiS, b = t2 + phij = Pi - a + 2 Pi n *)
ort[t_, ph_] := {lam t + Cos[t + ph], Sin[t + ph]};
t2loes = t2 /. First[Solve[t2 + phj == Pi - (t1 + phS) + 2 Pi n, t2]];
rest = FullSimplify[(ort[t2loes, phj] - ort[t1, phS]) /. t1 -> a - phS, Element[n, Integers]];
pr["C-A1 Hoehe gleich (Rest y): ", InputForm[rest[[2]]]];
pr["C-A1 Rest x = ", InputForm[FullSimplify[rest[[1]]]], "  (null <=> 2 Cos[a] = lam (Pi - 2 a + phS - phj + 2 Pi n))"];

zahl[lam_, j_] := Module[{dphi = phi[[3]] - phi[[j]], c = 0, g},
   Do[g[a_] := 2 Cos[a] - lam (Pi - 2 a + dphi + 2 Pi n);
     c += Length[Select[a /. NSolve[g[a] == 0 && -Pi/2 < a < Pi/2, a, Reals, WorkingPrecision -> 30] /. a -> {},
        NumericQ[#] && (Pi - 2 # + dphi + 2 Pi n) > 10^-9 &]], {n, -4, Ceiling[2/(lam 2 Pi)] + 3}]; c];
Do[pr["C1 lambda = ", lam, ": Kanaele L1, L2, S selbst = ", InputForm[Table[zahl[lam, j], {j, 1, 3}]]],
  {lam, {4, 2, 1 + 1/1000, 1/2, 3/10, 1/5, 1/10, 1/20}}];

(* Schwellen: Beruehrung g = 0, g' = 0  =>  Sin[a] = lam, 2 Sqrt[1 - lam^2] = lam (Pi - 2 ArcSin[lam] + dphi + 2 Pi n) *)
schw[j_, n_] := Module[{dphi = phi[[3]] - phi[[j]], r},
   r = Quiet[FindRoot[2 Sqrt[1 - l^2] == l (Pi - 2 ArcSin[l] + dphi + 2 Pi n), {l, 1/(Pi (Abs[n] + 1))}, WorkingPrecision -> 20]];
   N[l /. r, 6]];
pr["Schwellen L1 (n = 0..4, mit dphi = 4Pi/3): ", InputForm[Table[schw[1, n], {n, 0, 4}]]];
pr["Schwellen L2 (n = 0..4, mit dphi = 2Pi/3): ", InputForm[Table[schw[2, n], {n, 0, 4}]]];
pr["Schwellen S selbst (n = 1..5): ", InputForm[Table[schw[3, n], {n, 1, 5}]], "; n = 0: lam = 1 exakt (a = Pi/2): ",
   FullSimplify[(2 Sqrt[1 - l^2] - l (Pi - 2 ArcSin[l])) /. l -> 1] == 0];
pr["Grenzlage lam -> Infinity: a -> ", InputForm[{a /. First[Solve[Pi - 2 a + (4 Pi/3 - 0) - 2 Pi == 0, a]],
    a /. First[Solve[Pi - 2 a + (4 Pi/3 - 2 Pi/3) - 2 Pi == 0, a]]}], " fuer L1, L2 (Ausnahmelagen vom Typ SL)"];

(* Teil S: Regel 110, Ring mit Naht (c Zellen je Schritt an fester Stelle) gegen unbegrenztes Band *)
saat = {1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1};  (* endet mit 1: Lauf 1 endete mit 0, die Kante lag dadurch eine Zelle daneben *)
steps = 300; n0 = 60;
ref = CellularAutomaton[110, {saat, 0}, steps];  (* waechst nur nach links; rechte Kante der Saat fest *)
kante = Last[Flatten[Position[ref[[1]], 1]]];
lauf[c_] := Module[{ring = Join[ConstantArray[0, n0 - Length[saat]], saat], naht = 20, erste = None, re, soll, mein, len},
   re = n0;
   Do[ring = CellularAutomaton[110, ring, 1][[2]];
     If[c > 0, ring = Join[ring[[;; naht]], ConstantArray[0, c], ring[[naht + 1 ;;]]]; re += c];
     len = Min[t + Length[saat], Length[ring], kante];
     mein = Table[ring[[Mod[re - i - 1, Length[ring]] + 1]], {i, 0, len - 1}];
     soll = Table[ref[[t + 1, kante - i]], {i, 0, len - 1}];
     If[erste === None && mein =!= soll, erste = t], {t, 1, steps}]; erste];
pr["Kontrolle Referenz: Breite ", Length[ref[[1]]], ", Kante ", kante, ", rechte Kante bleibt fest: ", Max[Flatten[Position[ref[[-1]], 1]]] <= kante];
Do[pr["S Ring N0 = 60, Naht fest, c = ", c, ": erste Abweichung bei Schritt ", lauf[c]], {c, 0, 3}];
StringRiffle[out, "\n"]
