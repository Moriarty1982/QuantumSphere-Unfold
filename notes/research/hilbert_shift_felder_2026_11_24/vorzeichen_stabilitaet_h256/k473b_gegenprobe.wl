(* k473b (Gegenprobe H256): Vorzeichenwahl aus E = ||C + P||^2, exakt. Eigener Aufbau (C wie k370b), unabhaengig von k473.
   Aufruf: wolframscript -file k473b_gegenprobe.wl > k473b_out.txt *)
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
Cm[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] T + Exp[-I d] Transpose[T]);
E2[i_, j_] := Normal[SparseArray[{{i + 1, j + 1} -> 1}, {3, 3}]];
jj[a_, b_] := I (E2[a, b] - E2[b, a]);
ip[A_, B_] := ComplexExpand[Re[Tr[ConjugateTranspose[A].B]]];
Print["<C, j01>, <C, j12>, <C, j02> = ", FullSimplify[{ip[Cm[r, d], jj[0, 1]], ip[Cm[r, d], jj[1, 2]], ip[Cm[r, d], jj[0, 2]]}, Element[{r, d}, Reals]]];
Print["<C^2, j01> = ", FullSimplify[ip[Cm[r, d].Cm[r, d], jj[0, 1]], Element[{r, d}, Reals]]];
Print["E(+) - E(-) fuer P = q j01: ", FullSimplify[ComplexExpand[Tr[ConjugateTranspose[Cm[r, d] + q jj[0, 1]].(Cm[r, d] + q jj[0, 1])] - Tr[ConjugateTranspose[Cm[r, d] - q jj[0, 1]].(Cm[r, d] - q jj[0, 1])]], Element[{r, d, q}, Reals]]];
Print["||H||^2 = Tr H^2 = Summe Eigenwerte^2 fuer hermitesches H (Identitaet, Probe zufaellig): ", Module[{h = RandomComplex[{-1 - I, 1 + I}, {3, 3}]}, h = h + ConjugateTranspose[h]; Chop[Tr[ConjugateTranspose[h].h] - Total[Eigenvalues[h]^2]]]];
xx = 0.0395773407`20; de = Pi/12 - xx + 2 Pi/3;
Print["delta_e = ", N[de/Degree, 10], " Grad, sin delta_e = ", N[Sin[de], 10], "; <C,j01>(rho=1) = ", N[Sqrt[2] Sin[de], 10], "; <C^2,j01>(rho=1) = ", N[ip[Cm[1, de], jj[0, 1]] /. {} , 10], " / ", N[ip[Cm[1, de].Cm[1, de], jj[0, 1]], 10]];
Print["Wahl s = -Sign[<C,P>]: s = ", -Sign[N[Sqrt[2] Sin[de]]], "; verworfener Zweig (-delta_e): s = ", -Sign[N[Sqrt[2] Sin[-de]]]];
Print["G_anti-Lage von -j01: ", N[ArcTan[ip[(-jj[0, 1] + jj[1, 2])/2, -jj[0, 1] + (jj[0,1]+jj[1,2]+jj[0,2])/3], ip[(jj[0, 1] + jj[1, 2] - 2 jj[0, 2])/(2 Sqrt[3]), -jj[0, 1] + (jj[0,1]+jj[1,2]+jj[0,2])/3]]/Degree]];
