(* k502b: Gegenprobe zu H285. Felddublett aus r70 als 6-Vektor (E, B), eigene Vertreter (Meridian: E = (1,0,0), B = (cos th, -sin th, 0);
   Rand: E parallel B), Hoehe h = E.B/u, t = tan(th/2).
   Aufruf: wolframscript -file k502b_gegenprobe.wl (keine Argumente). Ausgabe: k502b_out.txt
   Gelaufen am 29.11.2026 ueber den Wolfram-Language-Evaluator in zwei Bloecken (W1-W3 symbolisch, W4-W8 Zahlen). *)
cr[n_] := {{0, -n[[3]], n[[2]]}, {n[[3]], 0, -n[[1]]}, {-n[[2]], n[[1]], 0}};
z3 = ConstantArray[0, {3, 3}]; i3 = IdentityMatrix[3];
dd = ArrayFlatten[{{z3, i3}, {-i3, z3}}];
nn[n_] := ArrayFlatten[{{z3, cr[n]}, {-cr[n], z3}}];
hh[f_] := Module[{e = f[[1 ;; 3]], b = f[[4 ;; 6]]}, e . b/((e . e + b . b)/2)];
bs[f_] := Module[{e = f[[1 ;; 3]], b = f[[4 ;; 6]]}, (e . e - b . b)/(e . e + b . b)];

(* W1: Moebius-Wirkung auf der Hoehenlinie *)
th = 2 ArcTan[t];
fm = {1, 0, 0, Cos[th], -Sin[th], 0};
Print["W1 Meridian-Vertreter: Hoehe - (1-t^2)/(1+t^2) = ", FullSimplify[hh[fm] - (1 - t^2)/(1 + t^2)], "; b_S = ", Simplify[bs[fm]]];
fb = MatrixExp[eta nn[{0, 0, 1}]] . fm;
tp = (t + Tanh[eta])/(1 + t Tanh[eta]);
Print["   Schub laengs n = +z: Hoehe' - h((t + tanh eta)/(1 + t tanh eta)) = ", FullSimplify[hh[fb] - (1 - tp^2)/(1 + tp^2), {t > 0, eta > 0}], "; b_S' = ", FullSimplify[bs[fb]]];
Print["   Poynting z-Komponente des Meridian-Vertreters: ", FullSimplify[Cross[fm[[1 ;; 3]], fm[[4 ;; 6]]][[3]]]];
fr = {Cos[ph], 0, 0, Sin[ph], 0, 0} /. ph -> Pi/4 - ArcTan[t];
Print["   Rand-Vertreter: Hoehe - (1-t^2)/(1+t^2) = ", FullSimplify[hh[fr] - (1 - t^2)/(1 + t^2)], "; Poynting = ", Cross[fr[[1 ;; 3]], fr[[4 ;; 6]]]];
fd = MatrixExp[al dd] . fr;
ta = (t + Tan[al])/(1 - t Tan[al]);
Print["   Dualitaetsdrehung: Hoehe' - h((t + tan a)/(1 - t tan a)) = ", FullSimplify[hh[fd] - (1 - ta^2)/(1 + ta^2)], "; Poynting' = ", FullSimplify[Cross[fd[[1 ;; 3]], fd[[4 ;; 6]]]]];
Print["   numerisch (t = 0.3, eta = 0.4, al = 0.2): ", N[{hh[fb] - (1 - tp^2)/(1 + tp^2), hh[fd] - (1 - ta^2)/(1 + ta^2)} /. {t -> 3/10, eta -> 2/5, al -> 1/5}, 10]];

(* W2: Kommutatoren *)
vi[f_] := (1 + t^2)/2 D[f, t]; vk[f_] := (1 - t^2)/2 D[f, t]; vj[f_] := t D[f, t];
Print["W2 Kommutatoren auf g[t]: [Vi,Vk]+Vj = ", Simplify[vi[vk[g[t]]] - vk[vi[g[t]]] + vj[g[t]]], "; [Vj,Vi]+Vk = ", Simplify[vj[vi[g[t]]] - vi[vj[g[t]]] + vk[g[t]]],
  "; [Vj,Vk]+Vi = ", Simplify[vj[vk[g[t]]] - vk[vj[g[t]]] + vi[g[t]]]];
jj = {{1, 0}, {0, -1}}; ii = {{0, 1}, {-1, 0}}; kk = jj . ii; cm[a_, b_] := a . b - b . a;
Print["   Matrizen (halbe Einheiten): [i/2,k/2] - j/2 = ", cm[ii/2, kk/2] - jj/2, "; [j/2,i/2] - k/2 = ", cm[jj/2, ii/2] - kk/2, "; [j/2,k/2] - i/2 = ", cm[jj/2, kk/2] - ii/2];
Print["   [Vj, d/dt] + d/dt = ", Simplify[vj[D[g[t], t]] - D[vj[g[t]], t] + D[g[t], t]], "; [Vj, t^2 d/dt] - t^2 d/dt = ", Simplify[vj[t^2 D[g[t], t]] - t^2 D[vj[g[t]], t] - t^2 D[g[t], t]]];

(* W3: Riccati *)
sol = A Tan[Sqrt[A B] s]/Sqrt[A B];
Print["W3 Riccati: d/ds - (A + B t^2) = ", FullSimplify[D[sol, s] - (A + B sol^2)], "; Grenzwert B -> 0: ", Limit[sol, B -> 0]];

(* W4-W8: Zahlen *)
Clear[t, th];
p0 = Log[3]/2;
gl = g /. FindRoot[NSum[2^(1 - g Sqrt[n (n + 2)/3]), {n, 1, Infinity}, WorkingPrecision -> 30] == 1, {g, 1.8647}, WorkingPrecision -> 25];
bsym = Sqrt[(gl - 1)/(gl + 1)]; x = bsym^2;
les[b_, p_] := Which[b > 0, Tan[Sqrt[b] p]/Sqrt[b], b < 0, Tanh[Sqrt[-b] p]/Sqrt[-b], True, p];
rot[t_, a_] := (t + Tan[a])/(1 - t Tan[a]); boo[t_, e_] := (t + Tanh[e])/(1 + t Tanh[e]);
wechsel[s_, a_, n_] := Nest[boo[rot[#, a s/n], (1 - a) s/n] &, 0, n];
Print["W4 gamma_L = ", N[gl, 8], ", beta_sym = ", N[bsym, 8], ", x = ", N[x, 7], ", 1/beta = ", N[1/bsym, 7], ", 1/gamma_L = ", N[1/gl, 6], ", (1-x)/(1+x) = ", N[(1 - x)/(1 + x), 6]];
Print["W5 Wechsel bei s = p0, gleiche Gewichte, N = 10, 100, 1000, 10000: Fehler t - s = ", Table[N[wechsel[N[p0, 30], 1/2, n] - p0, 4], {n, {10, 100, 1000, 10000}}]];
Print["   Gewichte a = 0.3, 0.5, 0.7, N = 2000: Wechsel ", Table[N[wechsel[N[p0, 30], a, 2000], 6], {a, {3/10, 1/2, 7/10}}], "; Formel t' = 1 + (2a - 1) t^2: ", Table[N[les[2 a - 1, p0], 6], {a, {3/10, 1/2, 7/10}}]];
bz = b /. FindRoot[Tan[Sqrt[b] N[p0, 25]]/Sqrt[b] == bsym, {b, 0.002}, WorkingPrecision -> 20];
Print["W6 Zaehlpostulat: t(p0) = beta_sym verlangt B/A = ", N[bz, 5], "; Gegenpol bei s = ", N[Pi/(2 Sqrt[bz]), 6], " (", N[Pi/(2 Sqrt[bz])/p0, 4], " Wandtiefen)"];
Print["   Fenster B/A aus beta in [0.549074; 0.549784]: ", Table[b /. FindRoot[les[b, N[p0]] == bb, {b, -0.01, 0.02}, Method -> "Brent"], {bb, {0.549074, 0.549784}}]];
Print["   Gegenpol bei B = 0.0086, 0.5: ", N[Pi/(2 Sqrt[{0.0086, 0.5}]), 6], "; T (t = 1/beta) erreicht bei B = 0.0018, 0.0086, 0.5 in s = ", Table[N[ArcTan[Sqrt[b]/bsym]/Sqrt[b], 5], {b, {0.0018, 0.0086, 0.5}}]];
Print["   fester Punkt 1/Sqrt[-B] bei B = -0.5, -x, -0.0042: ", N[1/Sqrt[{0.5, x, 0.0042}], 6], "; (Pi/2L)^2 fuer L = 1/beta, 5, 10, 16.94, 37, 100: ", N[(Pi/(2 {1/bsym, 5, 10, 16.94, 37, 100}))^2, 6]];
Print["   L mit (Pi/2L)^2 = 0.0086: ", N[Pi/(2 Sqrt[0.0086]), 5], " = ", N[Pi/(2 Sqrt[0.0086])/p0, 4], " Wandtiefen"];
ss[al_] := Pi^4/90 - Pi^2 al^2/12 + Pi al^3/12 - al^4/48;
Print["W7 Casimir: geschlossene Form gegen Summe cos(n al)/n^4 bei al = 1, 3: ", Table[N[ss[a] - NSum[Cos[n a]/n^4, {n, 1, Infinity}, Method -> "AlternatingSigns", WorkingPrecision -> 30], 3], {a, {1, 3}}],
  " und ueber PolyLog bei al = 1, 3, 4: ", Table[Chop[N[ss[a] - Re[PolyLog[4, Exp[I a]]], 12]], {a, {1, 3, 4}}]];
Print["   S(0) = ", ss[0], ", S(Pi) = ", Simplify[ss[Pi]], ", S'(Pi) = ", Simplify[D[ss[a], a] /. a -> Pi], ", S''(Pi) = ", Simplify[D[ss[a], {a, 2}] /. a -> Pi], ", S''(0) = ", D[ss[a], {a, 2}] /. a -> 0];
Print["   S(Pi + d) - S(Pi) = ", Expand[ss[Pi + d] - ss[Pi]], "; bei d = 0.1, 0.5, 1: ", N[Expand[ss[Pi + d] - ss[Pi]] /. d -> {1/10, 1/2, 1}, 5]];
lst = {{1, 1}, {1, x}, {x, 1}, {3, 1}, {1, 3}, {1, 2}, {2, 1}};
Print["W8 Gewichtsliste a : b, B/A = (a - b)/(a + b), t(p0): ", Table[{N[(w[[1]] - w[[2]])/(w[[1]] + w[[2]]), 6], N[les[(w[[1]] - w[[2]])/(w[[1]] + w[[2]]), p0], 6]}, {w, lst}]];
Print["   im Fenster [0.549074; 0.549784]: ", Table[0.549074 <= les[(w[[1]] - w[[2]])/(w[[1]] + w[[2]]), N[p0]] <= 0.549784, {w, lst}]];
