(* H379 / k607, Hauptrechnung Wolfram: Sind K = 2/3 (Koide) und lambda = 2/3 (Anteil der Kopien, H261) dieselbe Aussage? *)
say[l_, v_] := Print[l, " = ", ToString[v, InputForm]];
(* Allgemein: N Einheitsvektoren w_k im R^d mit straffem Rahmen Sum w w^T = (N/d) Id; Wurzeln s_k = 1 + r w_k.u, |u| = 1 *)
Kof[s_] := Total[s^2]/Total[s]^2;
tan2[s_] := Module[{m = Mean[s]}, Total[(s - m)^2]/(Length[s] m^2)];
(* A1: Ebene, Z_N-Kopien *)
wP[n_] := Table[{Cos[2 Pi k/n], Sin[2 Pi k/n]}, {k, 0, n - 1}];
Do[Module[{w = wP[n], fr, s, K, t2},
   fr = Simplify[Sum[Outer[Times, w[[k]], w[[k]]], {k, n}]];
   s = Table[1 + r w[[k]] . {Cos[dd], Sin[dd]}, {k, n}];
   K = FullSimplify[Kof[s]]; t2 = FullSimplify[tan2[s]];
   say["A1 N = " <> ToString[n] <> " (d = 2): Rahmen, lambda = d/N, K(r), tan^2 theta(r), K bei tan theta = 1",
     {fr, 2/n, K, t2, FullSimplify[K /. r -> Sqrt[2]]}]], {n, 3, 8}];
(* A2: hoehere d, regulaeres Simplex N = d + 1 *)
simplex[d_] := Module[{e = IdentityMatrix[d + 1], c, v, b},
   c = Table[1, d + 1]/(d + 1); v = (# - c) & /@ e; b = Orthogonalize[Table[v[[i]], {i, d}]];
   Normalize[b . #] & /@ v];
Do[Module[{w = simplex[d], n = d + 1, fr, uu, s, K, t2, rs},
   fr = Simplify[Sum[Outer[Times, w[[k]], w[[k]]], {k, n}]];
   uu = Normalize[Table[Prime[i], {i, d}]];
   s = Table[1 + r w[[k]] . uu, {k, n}];
   K = Simplify[Kof[s]]; t2 = Simplify[tan2[s]];
   rs = r /. First[Solve[t2 == 1 && r > 0, r]];
   say["A2 d = " <> ToString[d] <> ", N = " <> ToString[n] <> ": Rahmen = (N/d) Id?, lambda = d/N, K(r), tan^2 theta(r), r bei 45 Grad, K dort, K - lambda",
     {fr == (n/d) IdentityMatrix[d], d/n, K, t2, rs, Simplify[K /. r -> rs], Simplify[(K /. r -> rs) - d/n]}]], {d, 2, 5}];
say["A3 allgemein (geschlossen): K = (1 + r^2/d)/N, tan^2 theta = r^2/d => K = 1/(N cos^2 theta); lambda = d/N", "siehe A1, A2"];
(* B1: Dublettanteil der Basisvektoren der Kopien (reelle Fourierbasis, N = 3) gegen Dublettanteil des Wurzelvektors bei 45 Grad *)
f = Table[{1, Sqrt[2] Cos[2 Pi k/3], Sqrt[2] Sin[2 Pi k/3]}/Sqrt[3], {k, 0, 2}];
say["B1 Kopien-Basis f_k orthonormal? f.f^T", Simplify[f . Transpose[f]]];
say["B1 Dublettanteil je f_k (= lambda?)", Simplify[Table[Total[f[[k, 2 ;;]]^2], {k, 3}]]];
say["B1 Dublettanteil des Wurzelvektors bei 45 Grad (Kernanteil gleich Dublettanteil)", Module[{s = Table[1 + Sqrt[2] Cos[x + 2 Pi k/3], {k, 0, 2}], c}, c = Total[s]/Sqrt[3]; Simplify[1 - c^2/Total[s^2]]]];
(* B2: K = lambda als Bedingung an theta *)
say["B2 K = lambda <=> 1/(N cos^2 theta) = d/N <=> cos^2 theta", Solve[1/(n c2) == d/n, c2]];
say["B2 fuer d = 2: theta in Grad", ArcCos[Sqrt[1/2]] 180/Pi];
say["B2 Gegenbeispiele: bei theta = 45 Grad ist K - lambda = (2 - d)/N, fuer d = 2..5 und N = d + 1", Table[(2 - d)/(d + 1), {d, 2, 5}]];
(* B3: H290: F = Kern + Richtung mit gleichen Normen, |F|^2 = 2 (45 Grad) gegen Rahmenkonstante N/d = 3/2 *)
say["B3 |F|^2 bei 45 Grad (Einheits-Kern + Einheits-Richtung) und Rahmenkonstante N/d", {1 + 1, 3/2}];
say["B3 Der Faktor 1/Sqrt[2] in (F/Sqrt[2])^3 = -1 ist die Norm des 45-Grad-Vektors, 2/3 = 1/(N/d) der Kehrwert der Rahmenkonstante; gleich?", 1/2 == 2/3];
(* C: Daten (H347), nur Vertraeglichkeit *)
say["C lambda_rueck - K_rueck und z", Module[{dl = 0.7083 - 0.66666446, s = Sqrt[0.0561^2 + 0.00000508^2]}, {dl, s, dl/s}]];
