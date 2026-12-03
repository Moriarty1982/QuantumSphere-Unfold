(* k610b: Wolfram-Gegenprobe zu H382 (Teile 1, 3, exakte Teile von 4 und 5); g>0, chi>0 *)
$Assumptions = g > 0 && chi > 0 && Element[eps, Reals] && Element[z, Reals];
H = {{0, g, chi}, {g, 0, chi}, {chi, chi, eps}};
Print["1a Eigenwerte eps=0,chi=g: ", Eigenvalues[H /. {eps -> 0, chi -> g}]];
Print["1b H(1,1,2)-3g(1,1,2) bei eps=2g,chi=g: ", Simplify[(H /. {eps -> 2 g, chi -> g}).{1, 1, 2} - 3 g {1, 1, 2}]];
schur = g + 2 chi^2/(z - eps);
Print["1c Schur Summenkanal: ", schur, "  Differenz: ", -g];
Print["1d (Schur(3g)-3g)(3g-eps)-2(chi^2-g(3g-eps)) = ", Simplify[((schur /. z -> 3 g) - 3 g)*(3 g - eps) - 2 (chi^2 - g (3 g - eps))]];
psi = {1, 1, Sqrt[2]}/2;
Print["3a H psi-(g+Sqrt2 chi) psi: ", Simplify[H.psi - (g + Sqrt[2] chi) psi], "  Solve eps: ", Solve[Simplify[H.psi - (g + Sqrt[2] chi) psi][[3]] == 0, eps]];
Print["3b S(psi): ", psi[[1]]^2 + psi[[2]]^2 - psi[[3]]^2, "  z=3g -> chi: ", Solve[g + Sqrt[2] chi == 3 g, chi]];
H3 = H /. {eps -> g, chi -> Sqrt[2] g};
Print["3d Spektrum: ", Eigenvalues[H3], "  Rang(H3-3g): ", MatrixRank[H3 - 3 g IdentityMatrix[3]], "  Nullraum: ", NullSpace[H3 - 3 g IdentityMatrix[3]]];
Print["3e Schur (z=3g): ", Simplify[schur /. {z -> 3 g, eps -> g, chi -> Sqrt[2] g}]];
(* Eigenvektoren allgemein, S=0 *)
vecs = Eigenvectors[H]; vals = Eigenvalues[H];
Print["3h S je Eigenvektor (symbolisch, eps=g): ", Simplify[(Normalize[#] /. eps -> g) & /@ Eigenvectors[H /. eps -> g]]];
Eb = {{g, Sqrt[2] chi}, {Sqrt[2] chi, eps}};
ev = Eigenvectors[Eb]; 
mm = Simplify[ (#[[1]]^2 - #[[2]]^2)/(#.#) & /@ ev];
Print["4 m_j (gerade Eigenvektoren): ", mm, "  m=0 <=> eps: ", Solve[mm[[1]] == 0, eps]];
Print["4 Entartung -g: ", Factor[Det[Eb + g IdentityMatrix[2]]], "  Schnitt W-Kurve: ", Solve[{chi^2 == g (g + eps), chi^2 == g (3 g - eps)}, {eps, chi}]];
(* Zeitabhaengigkeit gerader Bloch-z: S_even(t) konstant nur Eigenzustand -> Kohaerenzkoeffizient S_12 *)
th = ArcTan[(g - eps)/2, Sqrt[2] chi];
Print["4 S_12 (gerade Eigenvektoren) = -Sin[2 theta] mit tan: ", Simplify[ev[[1]].{{1, 0}, {0, -1}}.ev[[2]]/Sqrt[(ev[[1]].ev[[1]]) (ev[[2]].ev[[2]])]]];
(* 5 *)
Print["5ii d=0: ", Solve[Eb[[1, 1]] == Eb[[2, 2]], eps], "  W: chi/g=", Simplify[Sqrt[g (3 g - g)]/g]];
Print["5iii V12=g/2, Vperp=Sqrt2 chi: ", 2 g psi[[1]] psi[[2]], " ", 2 chi (psi[[1]] + psi[[2]]) psi[[3]], "  Gleich: ", Solve[2 g psi[[1]] psi[[2]] == 2 chi (psi[[1]] + psi[[2]]) psi[[3]], chi]];
Print["5iii allg.: ", Solve[{g == 2 Sqrt[2] chi t, t Sqrt[2] chi == zz - g}, {t, zz}]];
Print["5iv Spur gerade Ebene g+eps=0 -> W chi: ", Solve[chi^2 == g (3 g - (-g)), chi], "  ganze Triade eps=0 -> ", Solve[chi^2 == g 3 g, chi]];
Print["5v: ", Solve[{(z - g) == chi, z - eps == 2 chi, z == 3 g}, {z, eps, chi}], "  Pruefung chi^2-g(3g-eps) = ", Simplify[(chi^2 - g (3 g - eps)) /. {chi -> 2 g, eps -> -g}]];
