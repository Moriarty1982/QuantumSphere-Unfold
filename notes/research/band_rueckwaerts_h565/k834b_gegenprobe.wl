(* k834b: Wolfram-Gegenprobe zu k834 (H565) fuer a, b, c, e. Unabhaengig von der Python-Rechnung, exakt/symbolisch wo moeglich. *)
phi = 395773/10^7;
tau0 = -2 ArcTan[3/Sqrt[2]]; cc = tau0/(2 Pi); x0 = 4 + cc;
Print["S cos(tau0)==-7/11: ", FullSimplify[Cos[tau0] == -7/11], "  x0=", N[x0, 20], "  beta=", N[2/x0, 20]];
wlo = 2/(54978/10^5); whi = 2/(54907/10^5);
Print["Fenster x in [", N[wlo, 15], ", ", N[whi, 15], "]  x0 im Fenster: ", wlo <= N[x0, 30] <= whi];
rm[m_, x_] := m x - Round[m x];
(* b *)
Print["b: r_m(x0), m=1..4: ", Table[N[rm[m, x0], 12], {m, 1, 4}]];
Print["b: C' alpha*|r_1| fuer alpha=Pi,2Pi: ", N[{Pi, 2 Pi} Abs[rm[1, x0]], 10]];
Print["b: D rel. Abweichungen (m,alpha,q): ",
 Flatten[Table[{m, a, q, N[(a Abs[rm[m, x0]] - q phi)/(q phi), 6]}, {m, 1, 4}, {a, {Pi, 2 Pi}}, {q, {1, 3}}], 2] // Short[#, 6] &];
(* a: exakte Zentren *)
cB = Sort[Flatten[Table[(n + 1/2)/m, {m, {1, 2, 4}}, {n, 0, 10 m + 1}]]]; cB = Select[cB, 1 <= # <= 10 &];
cC = Select[Range[1, 10], Mod[#, 3] != 0 &];
cCp = Select[Union[Flatten[Table[n + s g/a, {a, {Pi, 2 Pi}}, {g, {Pi/4, Pi/6, Pi/12}}, {n, 0, 11}, {s, {1, -1}}]]], 1 <= # <= 10 &];
cD = Select[Flatten[Table[(n + s q phi/a)/m, {m, 1, 4}, {a, {Pi, 2 Pi}}, {q, {1, 3}}, {n, 0, 10 m + 1}, {s, {1, -1}}]], 1 <= # <= 10 &];
Print["a: Anzahlen B,C,C',D (B/D mit Duplikaten wie Python-Liste): ", {Length[cB], Length[cC], Length[cCp], Length[cD]}];
Print["a: Python meldet B 63, C 7, C' (siehe k834_out), D 720"];
Print["a: Einsetzprobe B: ", AllTrue[cB, Max[Abs[rm[1, #]], Abs[rm[2, #]], Abs[rm[4, #]]] == 1/2 &]];
Print["a: C' Anzahl (aus Python-Liste mit Duplikaten ggf. groesser): ", Length[cCp]];
Print["a: Dichte D = ", Length[cD]/9.];
(* c: Schnitt mit dem Fenster *)
tolB = 1/100;
Print["c: B-Zentren im erweiterten Fenster: ", Select[cB, wlo - tolB/4 <= # <= whi + tolB/4 &]];
Print["c: C-Zentren nahe Fenster: ", Select[cC, wlo - 1/100 <= # <= whi + 1/100 &]];
Print["c: C'-Zentren nahe Fenster: ", Select[cCp, wlo - 1/100 <= # <= whi + 1/100 &]];
Print["c: D-Zentren nahe Fenster (+-0.02): ", N[Select[cD, wlo - 2/100 <= # <= whi + 2/100 &], 12]];
(* exakter Test der Intervallschnitte: B-Intervall m=4 um 3.625: [3.6225,3.6275] *)
Print["c: Schnitt B m=4 Intervall [3.6225,3.6275] mit Fenster leer: ", N[3.6275, 10] < N[wlo, 10]];
dI = Function[{m, a, q}, With[{t = q phi/a}, Table[{(n - t 101/100)/m, (n - t 99/100)/m}, {n, 1, 11 m}]]];
Print["c: D-Toleranzintervalle, die das Fenster schneiden: ",
 Flatten[Table[Select[Join[dI[m, a, q], Table[{(n + t 99/100)/m, (n + t 101/100)/m} /. t -> q phi/a, {n, 1, 11 m}]], #[[1]] <= whi && #[[2]] >= wlo &], {m, 1, 4}, {a, {Pi, 2 Pi}}, {q, {1, 3}}], 3]];
(* e *)
near[l_] := With[{y = First[SortBy[l, Abs[N[# - x0, 30]] &]]}, {N[y, 15], N[2/y, 10], N[Abs[y - x0], 10]}];
Print["e: OP2 B: ", near[cB]];
Print["e: OP3 C: ", near[cC], "  C': ", near[cCp]];
Print["e: OP4 D: ", near[cD]];
