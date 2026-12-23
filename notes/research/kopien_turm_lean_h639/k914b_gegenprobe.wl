(* k914b (Test H639, Kriterium d): unabhaengige Umsetzung in der Wolfram Language, exakt ueber Q(Sqrt[3]).
   Lokal: wolframscript -file k914b_gegenprobe.wl (Teil g liest dann die ganze CSV von k913).
   Im MCP-Werkzeug (zustandslos) wurde je Aufruf der Block "Definitionen" vor den Aufruf gesetzt.
   Ein Element von Q(Sqrt[3]) ist ein Paar {p, q} = p + q Sqrt[3]; p, q duerfen ganze Spalten
   (ein Eintrag je Tupel bzw. Fall) sein: dieselben Rekursionen rechnen dann alle Faelle zugleich. *)
(* ===== Definitionen ===== *)
pr[n_, v_] := Print[n <> " = " <> ToString[v, InputForm]];
np = 0; nf = 0;
chk[n_, v_, e_] := (pr[n, v]; If[v === e, np++, nf++; Print["# FAIL " <> n]]);
tm[x_, y_] := {x[[1]] y[[1]] + 3 x[[2]] y[[2]], x[[1]] y[[2]] + x[[2]] y[[1]]};
h1[x_] := Take[x, Length[x]/2]; h2[x_] := Drop[x, Length[x]/2];
cj[x_] := If[Length[x] == 1, x, Join[cj[h1[x]], -h2[x]]];
mul[x_, y_] := If[Length[x] == 1, {tm[x[[1]], y[[1]]]},
  Module[{a = h1[x], b = h2[x], c = h1[y], d = h2[y]},
   Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
dm[x_, y_] := If[Length[x] == 1, {tm[x[[1]], y[[1]]]},
  Module[{a = h1[x], b = h2[x], c = h1[y], d = h2[y]},
   Join[dm[a, c] - dm[d, b], -dm[d, a] - dm[b, c]]]];
kn[x_, y_] := If[Length[x] == 1, {tm[x[[1]], y[[1]]]},
  Module[{a = h1[x], b = h2[x], c = h1[y], d = h2[y]},
   Join[kn[a, c] + kn[d, b], kn[d, a] - kn[b, c]]]];
ten[x_, u_] := Flatten[Table[tm[ua, xc], {ua, u}, {xc, x}], 1];
dt[x_, y_] := Total[MapThread[tm, {x, y}]];
(* komplexe Zahl {re, im} *)
cm[z_, w_] := {tm[z[[1]], w[[1]]] - tm[z[[2]], w[[2]]], tm[z[[1]], w[[2]]] + tm[z[[2]], w[[1]]]};
cq[z_] := {z[[1]], -z[[2]]}; mI[z_] := {-z[[2]], z[[1]]}; mNI[z_] := {z[[2]], -z[[1]]};
chi[v_] := If[Length[v] == 2, {{v[[1]], v[[2]]}},
  Module[{p = chi[h1[v]], q = mI /@ chi[h2[v]]}, Join[p + q, p - q]]];
ci[z_, h_] := If[Length[z] == 1, {z[[1, 1]], z[[1, 2]]},
  Module[{a = h1[z], b = h2[z]}, Join[ci[h (a + b), h], ci[h (mNI /@ (a - b)), h]]]];
alle[j_] := Tuples[{0, 1, 2, 3}, 2^j];
(* Spalten: fuer jedes Tupel (Zeile von t) die Werte mit mu = 2 (ganzzahlig): 0, {2,0}, {-1, Sqrt3}, {-1,-Sqrt3} *)
wcols[t_] := Table[With[{c = t[[All, s]]},
   {{Developer`ToPackedArray[{0, 2, -1, -1}[[c + 1]]], ConstantArray[0, Length[c]]},
    {ConstantArray[0, Length[c]], Developer`ToPackedArray[{0, 0, 1, -1}[[c + 1]]]}}], {s, Length[First[t]]}];
(* U = ci mit h = 1 und mu = 2 = 2R u  (R = 2^j, jede der j Stufen verdoppelt, mu verdoppelt) *)
Ucols[t_] := ci[wcols[t], 1];
rows[U_] := Transpose[Join[U[[All, 1]], U[[All, 2]]]];

(* ===== Aufruf 1: a, b, c, d(Norm), F (j = 0..3) ===== *)
Do[Module[{R = 2^j, t, U, D0, r, W, s, S1, F1, F2, F3, rw, x},
  t = Rest[alle[j]]; U = Ucols[t]; D0 = 2 R; rw = rows[U];
  chk["a_loesungen_j" <> ToString[j], Length[DeleteDuplicates[rw]], 4^R - 1];
  r = Total[Unitize[t], {2}];
  chk["a_oktonionisch_j" <> ToString[j], Length[DeleteDuplicates[Pick[rw, r, R]]], 3^R];
  If[j >= 2, Do[chk["b_anzahl_j" <> ToString[j] <> "_r" <> ToString[k], Count[r, k], Binomial[R, k] 3^k], {k, R}]];
  W = dm[U, U];
  chk["c_verletzt_j" <> ToString[j], Total[Unitize[Total[Abs[rows[W - D0 U]], {2}]]], 0];
  s = dt[U, U];
  chk["d_norm_abw_j" <> ToString[j], Total[Unitize[Abs[R s[[1]] - r D0^2] + Abs[s[[2]]]]], 0];
  F1 = Sum[i U[[i]], {i, D0}];
  F2 = Sum[i^2 tm[U[[i]], U[[i]]], {i, D0}];
  F3 = tm[F1, tm[F1, F1]];
  pr["F1_rat_j" <> ToString[j], Total[F1[[1]]]/D0]; pr["F1_w3_j" <> ToString[j], Total[F1[[2]]]/D0];
  pr["F2_rat_j" <> ToString[j], Total[F2[[1]]]/D0^2]; pr["F2_w3_j" <> ToString[j], Total[F2[[2]]]/D0^2];
  pr["F3_rat_j" <> ToString[j], Total[F3[[1]]]/D0^3]; pr["F3_w3_j" <> ToString[j], Total[F3[[2]]]/D0^3];
  ], {j, 0, 3}];
(* Gegenprobe j = 0..2 mit symbolischem Sqrt[3] und mu = 1, h = 1/2 *)
Module[{sci, w, u},
  w = {0, 1, -1/2 + Sqrt[3]/2 I, -1/2 - Sqrt[3]/2 I};
  sci[z_] := If[Length[z] == 1, {ComplexExpand[Re[z[[1]]]], ComplexExpand[Im[z[[1]]]]},
    Module[{a = h1[z], b = h2[z]}, Join[sci[Expand[(a + b)/2]], sci[Expand[-I (a - b)/2]]]]];
  Do[u = sci[w[[# + 1]]] & /@ alle[j];
   With[{U = Ucols[alle[j]]},
    chk["a_sqrt3_gleich_paare_j" <> ToString[j],
     Count[u - Transpose[(#[[1]] + Sqrt[3] #[[2]])/2^(j + 1) & /@ U] // Expand, x_ /; x =!= ConstantArray[0, 2^(j + 1)]], 0]],
   {j, 0, 2}]];
Print["PASS " <> ToString[np] <> ", FAIL " <> ToString[nf]];

(* ===== Aufruf 2: d (Gram, Multiplikativitaet, Umkehrung), e, f ===== *)
SeedRandom[914];
rq[n_] := {RandomInteger[{-9, 9}, n]/RandomInteger[{1, 6}, n], RandomInteger[{-9, 9}, n]/RandomInteger[{1, 6}, n]};
rv[len_, n_] := Table[rq[n], len];
dev[a_] := Module[{m = Flatten[a, ArrayDepth[a] - 2]}, Count[Total[Abs[m]], x_ /; x != 0]];
Do[Module[{R = 2^j, N0 = 60, v, w, z, cv},
  v = rv[2 R, N0]; w = rv[2 R, N0]; z = Table[{rq[N0], rq[N0]}, R]; cv = chi[v];
  pr["d_zufallsvektoren_j" <> ToString[j], N0];
  chk["d_gram_abw_j" <> ToString[j], dev[{Total[tm[#[[1]], #[[1]]] + tm[#[[2]], #[[2]]] & /@ cv] - R dt[v, v]}], 0];
  chk["d_chi_dirMul_abw_j" <> ToString[j], dev[chi[dm[v, w]] - MapThread[cq[cm[#1, #2]] &, {cv, chi[w]}]], 0];
  chk["d_chiInv_chi_abw_j" <> ToString[j], dev[ci[cv, 1/2] - v], 0];
  chk["d_chi_chiInv_abw_j" <> ToString[j], dev[chi[ci[z, 1/2]] - z], 0]], {j, 0, 3}];
Do[Module[{m = 2^k, a, b, col, x, y, sg, t},
  a = Flatten[Table[ConstantArray[i, m], {i, 0, m - 1}]]; b = Flatten[ConstantArray[Range[0, m - 1], m]];
  col[ix_] := Table[{Developer`ToPackedArray[Boole[Thread[ix == c]]], ConstantArray[0, m^2]}, {c, 0, m - 1}];
  x = col[a]; y = col[b];
  sg = (-1)^(Total[IntegerDigits[#, 2]] & /@ BitOr[a, b]);
  t = col[BitXor[a, b]];
  chk["e_vorzeichen_abw_k" <> ToString[k], dev[dm[x, y] - ({sg #[[1]], #[[2]]} & /@ t)], 0]], {k, 0, 6}];
Do[Module[{m = 2^k, n = 20, p, q, v, w, z, pq, im, re, one},
  z = {ConstantArray[0, n], ConstantArray[0, n]};
  p = Prepend[rv[7, n], z]; q = Prepend[rv[7, n], z]; v = rv[m, n]; w = rv[m, n];
  pq = mul[p, q]; im = ReplacePart[pq, 1 -> z]; re = Prepend[ConstantArray[z, 7], pq[[1]]];
  pr["f_faelle_k" <> ToString[k], n];
  chk["f_struktur_abw_k" <> ToString[k], dev[mul[ten[p, v], ten[q, w]] - (ten[im, dm[v, w]] + ten[re, kn[v, w]])], 0];
  chk["f_kern_abw_k" <> ToString[k], dev[kn[v, v] - Prepend[ConstantArray[z, m - 1], dt[v, v]]], 0]], {k, 1, 4}];
(* Kontrolle, dass dev Abweichungen zaehlt *)
pr["kontrolle_dev_zaehlt", dev[dm[rv[2, 5], rv[2, 5]] - rv[2, 5]]];
Print["PASS " <> ToString[np] <> ", FAIL " <> ToString[nf]];

(* ===== Aufruf 3: h (Produktregel) und g (Vergleich mit k913) ===== *)
SeedRandom[914];
stern = {{0, 0, 0, 0}, {0, 1, 3, 2}, {0, 3, 2, 1}, {0, 2, 1, 3}};
Do[Module[{all = alle[j], s, t, st, m},
  If[j < 2, {s, t} = Transpose[Tuples[all, 2]], s = RandomChoice[all, 2000]; t = RandomChoice[all, 2000]];
  m = Length[s]; st = Table[stern[[s[[i, c]] + 1, t[[i, c]] + 1]], {i, m}, {c, 2^j}];
  pr["h_paare_j" <> ToString[j], m];
  (* U = 2R u: M(U_s, U_t) = 2R U_(s*t) *)
  chk["h_produktregel_abw_j" <> ToString[j], dev[dm[Ucols[s], Ucols[t]] - 2^(j + 1) Ucols[st]], 0]], {j, 0, 3}];
(* g: u aus den Codes mit den Konventionen von k913 (chi_sigma(f_a) = Produkt sigma_(bit) * I^popcount), mu = 1 *)
csv = FileNameJoin[{DirectoryName[$InputFileName], "..", "kopien_turm_satz_h638", "k913_loesungen_n7.csv"}];
stichprobe = {"100000200","300130300","400021202","402023020","411200030","430101001","501302101","503120120","511303003","520230023","530230023","600112322","602133033","610031311","612211003","620322022","622223020","631003121","632300212","702212333","711023322","712032132","713213130","721133302","722233101","723301311","731133120","732211031","733302213","811321212","812222322","813211312","821122232","821331112","822233311","823132122","831122222","832111111","832311323","833212331"};
zeilen = If[StringQ[$InputFileName] && $InputFileName =!= "" && FileExistsQ[csv],
   StringJoin /@ Rest[Import[csv, "CSV", "Numeric" -> False]], stichprobe];
Module[{S, chiS, idem, mine, tt, r, code, u, pos, ok = 0, bad = 0, badr = 0, nul = 0},
  S = Tuples[{1, -1}, 3];
  chiS = Table[Times @@ Pick[sig, Table[BitGet[a, b], {b, 1, 3}], 1] I^DigitCount[a, 2, 1], {sig, S}, {a, 0, 15}];
  idem[c_] := Module[{tv = {0, 1, -1/2 + I Sqrt[3]/2, -1/2 - I Sqrt[3]/2}[[c + 1]]},
    Table[Expand[ComplexExpand[Re[Sum[tv[[s]] Conjugate[chiS[[s, a]]], {s, 8}]]]/8], {a, 16}]];
  tt = alle[3]; With[{U = Ucols[tt]}, mine = AssociationThread[rows[U], tt]];
  Do[r = FromDigits[StringTake[z, 1]]; code = ToExpression /@ Characters[StringDrop[z, 1]];
   u = 16 idem[code];
   u = Join[u /. Sqrt[3] -> 0, Coefficient[u, Sqrt[3]]];
   If[r == 0, nul++,
    If[KeyExistsQ[mine, u], ok++; If[Count[mine[u], x_ /; x != 0] != r, badr++], bad++]], {z, zeilen}];
  pr[If[Length[zeilen] == 40, "g_stichprobe_zeilen", "g_csv_zeilen"], Length[zeilen]]; pr["g_null_in_csv", nul]; pr["g_gefunden", ok];
  chk["g_nicht_gefunden", bad, 0]; chk["g_r_abweichend", badr, 0]];
Print["PASS " <> ToString[np] <> ", FAIL " <> ToString[nf]];
