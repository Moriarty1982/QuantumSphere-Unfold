(* H371 / k599c, Nachtrag (Wolfram): Abgleich der Tiefen-sl(2) mit der Zwei-Wand-Algebra aus H276 (Spiegel j, Verdrehung i). *)
say[l_, v_] := Print[l, " = ", ToString[v, InputForm]];
dm = {{1/2, 0}, {0, -1/2}}; pm = {{0, 0}, {1, 0}}; km = {{0, -1}, {0, 0}};
cm[x_, y_] := x.y - y.x;
say["c1: [D,P] = -P, [D,K] = K, [P,K] = 2D in 2x2-Darstellung", {cm[dm, pm] == -pm, cm[dm, km] == km, cm[pm, km] == 2 dm}];
j = {{1, 0}, {0, -1}}; i = {{0, 1}, {-1, 0}}; m2 = {{0, 1}, {1, 0}};
say["c2: Wandalgebra: j^2, i^2, m2^2 (Spiegel, Verdrehung, zweiter Spiegel = j.i)", {j.j, i.i, m2.m2, j.i == m2}];
usq[x_] := (x.x)[[1, 1]];
kil[x_] := 4 Tr[x.x];
say["c3: D = j/2, P+K = -i, P-K = m2, P = (m2 - i)/2", {dm == j/2, pm + km == -i, pm - km == m2, pm == (m2 - i)/2}];
say["c4: u^2 (X^2 = u^2 * 1) fuer D, P, P+K, P-K", {usq[dm], usq[pm], usq[pm + km], usq[pm - km]}];
say["c4: X^2 skalar?", And @@ (DiagonalMatrixQ[#.#] && (#.#)[[1, 1]] == (#.#)[[2, 2]] & /@ {dm, pm, pm + km, pm - km})];
say["c5: Killing 4 Tr(X^2) = 8 u^2: D, P, P+K, P-K", {kil[dm], kil[pm], kil[pm + km], kil[pm - km]}];
say["c6: Fluss exp(s D): Spiegel-Lesart e^{+-s/2}; exp(s P) = 1 + s P (Null-Lesart, linear); exp(s(P+K)) periodisch",
  {MatrixExp[s dm], MatrixExp[s pm], Simplify[MatrixExp[s (pm + km)]]}];
say["c7: Kern-Streckeigenwerte unter dem Feld (w = 3/2): wachsend m + 3/2, abfallend -m - 2 + 3/2; Summe", Simplify[(m + 3/2) + (-m - 2 + 3/2)]];
say["c7: mit Lesart w = 1: Summe", Simplify[(m + 1) + (-m - 2 + 1)]];
