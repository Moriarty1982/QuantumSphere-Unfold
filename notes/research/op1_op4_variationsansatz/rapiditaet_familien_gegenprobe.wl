ClearAll[t, x, r, a, b, j, s, w, theta, xi, e, u1, u2, p1, p2];
orbital = r (xi^2 Cos[theta]^2-(xi^2-1));
branch = {Cos[theta]^2 -> 1-1/xi^2, Sin[theta]^2 -> 1/xi^2};
Print["Rest des Gramterms: ", Factor[orbital /. branch]];
Print["Ableitungen des Referenzterms: ", FullSimplify[{D[orbital,xi], D[orbital,r]} /. branch, xi>1]];
chi = {u1,u2}; phi = {p1,p2};
norm = (chi.chi) (phi.phi);
q = (chi.phi)^2;
rot = {{Cos[t],-Sin[t]},{Sin[t],Cos[t]}}.DiagonalMatrix[{1,s}];
Print["O(2)-Reste von Norm und Ueberlapp: ",
  Table[FullSimplify[(((rot.chi).(rot.chi)) ((rot.phi).(rot.phi)) - norm) /. s->sign, Element[t,Reals]],{sign,{-1,1}}]];
Print["O(2)-Reste des Gramterms: ",
  Table[FullSimplify[(((rot.chi).(rot.phi))^2-q) /. s->sign, Element[t,Reals]],{sign,{-1,1}}]];
massBlock = {{w a+4 j a/xi^2,-2 j xi Sqrt[a b]}, {-2 j xi Sqrt[a b],j xi^4 b}};
Print["Determinantenrest des gemischten Winkelblocks: ", FullSimplify[Det[massBlock]-w j a xi^4 b,a>0 && b>0 && xi>1]];
angleEnergy = j/2 (xi^2 x-(xi^2-1))^2 + e r x;
Print["Stationaere Abweichung y-X fuer den erlaubten Zusatz: ",
  FullSimplify[(x-(1-1/xi^2)) /. First[Solve[D[angleEnergy,x]==0,x]],xi>1 && j>0]];
b0=5494056/10000000;
values = {xi -> 1/Sqrt[1-b0^2],a -> 2 b0^2/(1-b0^2),b -> 8 b0^2(1-b0^2),j -> 1,w -> 1};
Print["Massquadrate im Beispiel: ", N[Sort[Eigenvalues[massBlock /. values]],14]];
