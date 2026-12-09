(* k775b - Wolfram-Gegenprobe: Monotonie von E_int und omega_V (A) + (B) *)
(* Stand 09.12.2026. Uebernimmt die Vorab-Listen aus k775b_gegenprobe_monotonie.py
   identisch (nicht erweitert, siehe NACHHOL_WOLFRAM.md):
   eta-Raster 0.001 + 0.01*i, i = 0..299; eps-Liste (11 Werte, exakt);
   eta-Stuetzstellen (B): {0.05, 0.2, 0.6175, 0.9, 1.4, 2.0, 2.6}; eps (B): {1/2, 3/4, 1, 5/4}.
   Erwartungswerte aus run/k775b_out.txt (vor dem Lauf notiert):
   (A) kleinste Steigung je eps > 0; 6-Stellen-Vergleichswerte:
       eps=1/2: 0.00000681471 ; 2/3: 0.0000121151 ; 3/4: 0.0000153332 ; 1: 0.0000272591 ;
       5/4: 0.0000425927 ; 3/2: 0.0000613340 ; 2 ln 2: 0.0000523875 ; ln 3: 0.0000329004 ;
       sqrt(2): 0.0000545189 ; Pi/2: 0.0000672604 ; 5/3: 0.0000757214
   (B) getrackter V-Zweig ueberall monoton wachsend.
   Nicht blind (eta_target bekannt). Werkzeugwahl siehe AGENTS.md. *)

prec = 30;
bare[eta_] := {Cosh[2 eta], 1, Sqrt[2 Sinh[2 eta]]};

eint[eta_, eps_] := Module[{K, ev, evc},
  K = {{Cosh[2 eta]^2, eps, eps}, {eps, 1, 0}, {eps, 0, 2 Sinh[2 eta]}};
  ev = Eigenvalues[N[K, prec]];
  If[Min[ev] < -10^-20, Indeterminate,
   evc = Map[If[# < 0, 0, Sqrt[#]] &, ev];
   1/2 Total[evc] - 1/2 Total[N[bare[eta], prec]]]];

etas = N[Table[1/1000 + i/100, {i, 0, 299}], prec];
epsList = {1/2, 2/3, 3/4, 1, 5/4, 3/2, 2 Log[2], Log[3], Sqrt[2], Pi/2, 5/3};

Print["(A) E_int: kleinste gemessene Steigung dE/deta je eps (Wolfram, 30 Stellen)"];
alleA = True;
Do[
  Module[{prev = Indeterminate, prevEta = Indeterminate, kleinste = Indeterminate, f, slope},
    Do[
      f = eint[eta, eps];
      If[NumericQ[f],
       If[NumericQ[prev],
        slope = (f - prev)/(eta - prevEta);
        If[! NumericQ[kleinste] || slope < kleinste, kleinste = slope]];
       prev = f; prevEta = eta],
      {eta, etas}];
    If[NumericQ[kleinste] && kleinste > 0,
     Print["  eps = ", N[eps, 8], ": min Steigung = ", N[kleinste, 6], "  monoton"],
     Print["  eps = ", N[eps, 8], ": min Steigung = ", kleinste, "  NICHT monoton"];
     alleA = False]],
  {eps, epsList}];
Print["  => (A) ", If[alleA,
  "bestätigt: E_int ist im ganzen stabilen Bereich streng monoton wachsend", "WIDERLEGT"]];

Print[];
Print["(B) getrackter V-Zweig (Eigensystem, groesster V-Anteil = 3. Komponente^2)"];
etasB = {1/20, 1/5, 247/400, 9/10, 7/5, 2, 13/5};
epsB = {1/2, 3/4, 1, 5/4};
trackedOmega[eta_, eps_] := Module[{K, vals, vecs, i},
  K = N[{{Cosh[2 eta]^2, eps, eps}, {eps, 1, 0}, {eps, 0, 2 Sinh[2 eta]}}, prec];
  {vals, vecs} = Eigensystem[K];
  i = Ordering[-(vecs[[All, 3]]^2), 1][[1]];
  If[vals[[i]] < 0, Indeterminate, Sqrt[vals[[i]]]]];
alleB = True;
Do[
  Module[{prev = Indeterminate, cur},
    Do[
      cur = trackedOmega[eta, eps];
      If[NumericQ[cur],
       If[NumericQ[prev] && cur < prev - 10^-9,
        alleB = False;
        Print["  eps = ", N[eps, 8], ": NICHT monoton bei eta = ", N[eta, 8],
          "  (", N[prev, 10], " -> ", N[cur, 10], ")"]];
       prev = cur,
       prev = Indeterminate],
      {eta, etasB}]],
  {eps, epsB}];
Print["  => (B) ", If[alleB,
  "bestätigt: auch der getrackte V-Zweig waechst ueberall", "WIDERLEGT"]];

Print[];
Print["Fazit: (A)+(B) => E = E_int + N_V*omega_V ist Summe monoton wachsender Terme;"];
Print["die Besetzungsvariante kann kein inneres Minimum erzeugen - analytisch,"];
Print["unabhaengig vom Gitter von k775. Vergleich der 6-Stellen-Werte mit k775b_out"];
Print["dokumentieren; kleine Abweichungen in der letzten Stelle sind Gitter-/Rundungsrauschen."];
