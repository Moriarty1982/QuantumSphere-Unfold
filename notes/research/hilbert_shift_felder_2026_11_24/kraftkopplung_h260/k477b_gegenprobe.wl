(* k477b (Gegenprobe H260): Kraft F = 6 sin(6 delta) do/ddelta (V = cos 6 delta), Vergleich mit dem Versatz, exakt.
   Aufruf: wolframscript -file k477b_gegenprobe.wl > k477b_out.txt *)
o[d_] := Table[Cos[d + 2 Pi kk/3], {kk, 0, 2}]; dod[d_] := D[o[t], t] /. t -> d;
F[d_] := 6 Sin[6 d] dod[d];
Print["H260: F(pi/6) = ", F[Pi/6], ";  F(pi/6 - x) / dod(pi/6 - x) = ", FullSimplify[F[Pi/6 - x]/dod[Pi/6 - x]] // Union];
Print["H260: Delta o / dod(pi/6 - x/2) = ", FullSimplify[(o[Pi/6 - x] - o[Pi/6])/dod[Pi/6 - x/2]] // Union];
Print["H260: |F|/|Delta o| = ", FullSimplify[Norm[F[Pi/6 - x]]/Norm[o[Pi/6 - x] - o[Pi/6]], 0 < x < 1/10], ", Reihe ", Normal[Series[FullSimplify[Norm[F[Pi/6 - x]]/Norm[o[Pi/6 - x] - o[Pi/6]], 0 < x < 1/10], {x, 0, 2}]], ", bei x = phi: ", N[(Norm[F[Pi/6 - x]]/Norm[o[Pi/6 - x] - o[Pi/6]]) /. x -> 0.0395773407`20, 10]];
