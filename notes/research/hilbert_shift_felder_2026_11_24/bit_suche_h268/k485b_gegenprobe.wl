(* k485b (Gegenprobe H268, A2): komplexe Konjugation des Ladungssektors samt Stoerung, exakt bzw. hochgenau.
   Aufruf: wolframscript -file k485b_gegenprobe.wl > k485b_out.txt *)
T = {{0,0,1},{-1,0,0},{0,-1,0}};
Cm[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] T + Exp[-I d] T.T);
Kc = I {{0,-1,0},{1,0,1},{0,-1,0}}/Sqrt[2];   (* rein imaginaere hermitesche Stromrichtung (Typ K-2) *)
Print["A2a: Conjugate[C(r,d)] - C(r,-d) = ", Simplify[ComplexExpand[Conjugate[Cm[r, d]]] - Cm[r, -d], Element[{r, d}, Reals]] // Flatten // Union];
Print["A2b: Conjugate[s Kc] + s Kc = ", Simplify[ComplexExpand[Conjugate[s Kc]] + s Kc, Element[s, Reals]] // Flatten // Union];
Print["A2c: char. Polynom gleich: ", Simplify[ComplexExpand[CharacteristicPolynomial[Cm[r, d] + s Kc, t] - CharacteristicPolynomial[Cm[r, -d] - s Kc, t]], Element[{r, d, s, t}, Reals]]];
(* Beispiel: PMNS = Ue^dagger Un mit reellem Un; Konjugation -> |V|^2 gleich, J -> -J *)
Un = Orthogonalize[{{1, 0.3`30, 0.2`30}, {0.1`30, 1, -0.4`30}, {0.2`30, 0.5`30, 1}}];
ev[H_] := Module[{e = Eigensystem[H]}, Normalize /@ e[[2, Ordering[N[Abs[e[[1]]]]]]]];
H1 = N[Cm[13/10, 23/10] + 1/10 Kc, 30]; H2 = N[Cm[13/10, -23/10] - 1/10 Kc, 30];
V1 = Conjugate[ev[H1]] . Un; V2 = Conjugate[ev[H2]] . Un;   (* Zeilen von ev = Eigenvektoren, also Ue^dagger = Conjugate[ev] *)
J[V_] := Im[V[[1,1]] V[[2,2]] Conjugate[V[[1,2]]] Conjugate[V[[2,1]]]];
Print["A2d: Eigenwerte H1 / H2: ", N[Sort[N[Eigenvalues[H1]]], 12], " / ", N[Sort[N[Eigenvalues[H2]]], 12]];
Print["A2e: max ||V1|^2 - |V2|^2| = ", N[Max[Abs[Abs[V1]^2 - Abs[V2]^2]], 3], ";  J(V1) = ", N[J[V1], 12], ", J(V2) = ", N[J[V2], 12]];
