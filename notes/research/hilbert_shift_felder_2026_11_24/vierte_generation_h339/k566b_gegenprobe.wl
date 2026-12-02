(* k566b (H339): unabhaengige Gegenprobe in Wolfram Language, exakt. Eigenes Cayley-Dickson-Produkt. *)
cj[x_] := Join[{First[x]}, -Rest[x]];
cd[x_, y_] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, Return[x y]]; h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
  Join[cd[a, c] - cd[cj[d], b], cd[d, a] + cd[b, cj[c]]]];
ev[i_] := UnitVector[16, i + 1];
TT = Table[cd[ev[i], ev[j]], {i, 0, 15}, {j, 0, 15}];
mul[x_, y_] := Sum[x[[i]] y[[j]] TT[[i, j]], {i, 16}, {j, 16}];
com[x_, y_] := mul[x, y] - mul[y, x];
u[t_, q_] := Join[Cos[t] q[[;; 8]], Sin[t] q[[;; 8]]];
Lm = Transpose[Table[mul[ev[8], ev[i]], {i, 0, 15}]]; Rm = Transpose[Table[mul[ev[i], ev[8]], {i, 0, 15}]];
Gm = -Lm/2 - Rm; I2 = 2 Gm;

(* so(n)-Struktur wie k512 *)
alg[n_] := Module[{edges = Subsets[Range[n], {2}], J, CF},
  J = Table[Normal[SparseArray[{{p[[1]], p[[2]]} -> I, {p[[2]], p[[1]]} -> -I}, {n, n}]], {p, edges}];
  CF = Flatten[Table[If[x == y, Nothing, {x, y} -> Table[Re[Tr[ConjugateTranspose[I J[[g]]] . (J[[x]] . J[[y]] - J[[y]] . J[[x]])]]/2, {g, Length[J]}]],
     {x, Length[J]}, {y, Length[J]}], 1];
  {edges, CF}];
rest2[U_, sg_] := Module[{edges, CF, Y, Ls, Rs, lam},
  {edges, CF} = alg[Length[U]];
  Y = Table[com[U[[p[[1]]]], U[[p[[2]]]]]/2, {p, edges}];
  Ls = Flatten[Table[com[Y[[r[[1, 1]]]], Y[[r[[1, 2]]]]], {r, CF}]];
  Rs = Flatten[Table[sg Sum[r[[2, g]] I2 . Y[[g]], {g, Length[Y]}], {r, CF}]];
  lam = Simplify[Ls . Rs/(Rs . Rs)];
  {FullSimplify[(Ls - lam Rs) . (Ls - lam Rs)/(Ls . Ls)], FullSimplify[lam]}];

n0 = ev[1]; n1 = ev[2]; n2 = ev[4]; n3 = mul[mul[n0, n1], n2];
Print["n3 = (n0 n1) n2 = ", n3 . Range[0, 15], " (Index mit Vorzeichen)"];
d = Pi/12;
U3 = {u[-d, n0], u[2 Pi/3 - d, n1], u[4 Pi/3 - d, n2]};
Print["Kontrolle drei Felder am Baum, sigma=+1: {Rest^2, lambda} = ", rest2[U3, 1]];
Print["H295 T4 reproduziert: viertes Feld u(a3, n3), Rest^2 symbolisch in a3: ", rest2[Append[U3, u[a3, n3]], 1]];
Print["T1(c) Z4-Lage alpha_k = a0 + k pi/2, sigma=+1, symbolisch in a0: ", rest2[Table[u[a0 + k Pi/2, {n0, n1, n2, n3}[[k + 1]]], {k, 0, 3}], 1]];
Print["T1(c) Z4-Lage, sigma=-1: ", rest2[Table[u[a0 + k Pi/2, {n0, n1, n2, n3}[[k + 1]]], {k, 0, 3}], -1]];

(* T1 gleiche Phase fuer alle vier (H295 nachtraeglich (i)) und zwei Gegenbeispiele *)
Print["T1 gleiche Phase a, sigma=+1: ", rest2[Table[u[a, {n0, n1, n2, n3}[[k + 1]]], {k, 0, 3}], 1]];
Print["T1 gleiche Phase a, sigma=-1: ", rest2[Table[u[a, {n0, n1, n2, n3}[[k + 1]]], {k, 0, 3}], -1]];
Print["T1 Phasen {a, a, a, a + Pi/2}, sigma=+1: ", rest2[{u[a, n0], u[a, n1], u[a, n2], u[a + Pi/2, n3]}, 1]];
Print["T1 Phasen {a, a+Pi/3, a+2Pi/3, b} (Kopienlage + vierte frei): sigma=+1: ", rest2[{u[a, n0], u[a + Pi/3, n1], u[a + 2 Pi/3, n2], u[b, n3]}, 1]];

(* T2 Automorphismus *)
P[t_, x_] := Module[{a = x[[;; 8]], b = x[[9 ;;]], ra, rb, a2, b2}, ra = a[[1]]; rb = b[[1]]; a[[1]] = 0; b[[1]] = 0;
   a2 = Cos[t] a - Sin[t] b; b2 = Sin[t] a + Cos[t] b; a2[[1]] = ra; b2[[1]] = rb; Join[a2, b2]];
xs = Array[p, 16]; ys = Array[q, 16];
defect = Expand[TrigReduce[P[t, mul[xs, ys]] - mul[P[t, xs], P[t, ys]]]];
cs2 = DeleteDuplicates[Flatten[Table[Coefficient[Coefficient[defect[[k]], xs[[i]]], ys[[j]]], {k, 16}, {i, 16}, {j, 16}]]];
cs2 = DeleteDuplicates[Simplify /@ Select[cs2, # =!= 0 &]];
Print["T2 Defekt-Koeffizienten: ", cs2];
Print["T2 Nullstellen in [0, 2pi): ", Reduce[And @@ Thread[cs2 == 0] && 0 <= t < 2 Pi, t]];

(* T3 Koide nach unten, exakt *)
me = 51099895/100000000; mmu = 1056583755/10000000; mtau = 177693/100;
kq[s_, r1_, r2_] := (s + r1 + r2)^2 - 3/2 (s^2 + r1^2 + r2^2);
Print["T3 Kontrolle K(e,mu,tau) = ", N[(me + mmu + mtau)/(Sqrt[me] + Sqrt[mmu] + Sqrt[mtau])^2, 10]];
s0 = s /. Solve[kq[s, Sqrt[me], Sqrt[mmu]] == 0, s];
Print["T3 (m0, e, mu): Wurzeln ", N[s0, 10], " -> m0 [MeV] = ", N[s0^2, 10]];
sx = s /. Solve[kq[s, Sqrt[mmu], Sqrt[mtau]] == 0, s];
Print["T3 Kontrolle (x, mu, tau): x [MeV] = ", N[sx^2, 10]];
rn = {-1958/10000, 9440/10000, 22518/10000}; munu = 5011/100/rn[[3]]^2;
Print["T3 K(nu) = ", N[Total[rn^2]/Total[rn]^2, 6], ", mu_nu^2 = ", N[munu, 6], " meV"];
sn = s /. Solve[kq[s, rn[[1]], rn[[2]]] == 0, s];
Print["T3 Neutrinos (m0, nu1, nu2): Wurzeln ", N[sn, 6], " -> m0 [meV] = ", N[sn^2 munu, 6]];
Print["T3 Brannen gleiche Phase (vier Felder einer Kopie): K = ", Simplify[(4 (1 + Sqrt[2] Cos[dd])^2)/(4 (1 + Sqrt[2] Cos[dd]))^2]];
Print["T3 Brannen-Periode: Cos[d + 2 Pi (k + 3)/3] - Cos[d + 2 Pi k/3] = ", Simplify[Cos[dd + 2 Pi (k + 3)/3] - Cos[dd + 2 Pi k/3], Element[k, Integers]]];

(* T4 Higgs *)
A12[tau_] := 2 (tau + (tau - 1) ArcSin[Sqrt[tau]]^2)/tau^2;
At = A12[125.1^2/(4 172.5^2)];
Print["T4 A_1/2(top) = ", At, ";  Limit tau->0: ", Limit[A12[tau], tau -> 0], ";  sigma(gg->h)/SM mit t', b' schwer: ", ((At + 2 4/3)/At)^2];
