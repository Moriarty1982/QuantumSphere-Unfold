(* k935b (Test H660): Wolfram-Gegenprobe zu k935. Unabhaengige Loesung aller endlichen Kombinationen (30 Stellen).
   Eingabe aus dem Bestand: Sortenzahlen T_n fuer n = 4..8 aus H640 (dort in Wolfram geprueft), n = 9..11 aus der H640-Formel (k935);
   fuer n >= 12 log2 T_n = log2(4^R - 1) - (n - 3) log2 6 (Naeherung, Abweichung laut k935 unter 10^-40 fuer n = 12..16); fuer n >= 20 log2(4^R - 1) = 2R. Aufruf: wolframscript -file k935b_gegenprobe.wl *)
prec = 50;
c[k_] := Sqrt[k (k + 2)/3];
sorten = <|4 -> 1, 5 -> 2, 6 -> 7, 7 -> 111, 8 -> 561431, 9 -> 395378127675455,
  10 -> 1215572012606234165045140493561151,
  11 -> 68939620268749640050803865293428932679723535625892944052850218850943999|>;
L["A", n_] := Which[n < 4, Missing[], n < 20, Log2[4^(2^(n - 4)) - 1], True, 2^(n - 3)];
L["B", n_] := If[n < 4, Missing[], 2^(n - 4) Log2[3]];
L["C", n_] := Which[n < 4, Missing[], KeyExistsQ[sorten, n], Log2[sorten[n]], n < 20, Log2[4^(2^(n - 4)) - 1] - (n - 3) Log2[6], True, 2^(n - 3) - (n - 3) Log2[6]];
L["D", n_] := If[n < 1, Missing[], n];
L["E", n_] := If[n < 3, Missing[], (n - 3) Log2[6]];
L["F", n_] := If[n < 4, Missing[], n - 4];
versatz = <|"M1" -> 3, "M2" -> 0|>;
(* Glieder: Liste {Gewicht, Flaeche} fuer k = 1..K *)
glieder[form_, f_, m_, K_] := Module[{v = versatz[m], out = {}, l, l1, ks = Missing[]},
  Do[
   l = L[f, k + v]; l1 = L[f, k + v + 1];
   Which[
    form == "F1", If[! MissingQ[l], AppendTo[out, {2^l, c[k]}]],
    form == "F2", If[! MissingQ[l] && l > 0, AppendTo[out, {l, c[k]}]],
    form == "F3", If[! MissingQ[l] && l > 0, If[MissingQ[ks], ks = l]; AppendTo[out, {2, l/ks}]],
    form == "F4", If[! MissingQ[l] && ! MissingQ[l1], AppendTo[out, {2^(l1 - l), c[k]}]],
    form == "F5", If[! MissingQ[l] && ! MissingQ[l1] && l > 0, AppendTo[out, {l1/l, c[k]}]]],
   {k, 1, K}];
  out];
loese[form_, f_, m_, K_, g0_] := Module[{gl = N[glieder[form, f, m, K], prec], g},
  g /. FindRoot[Total[gl[[All, 1]] 2^(-g gl[[All, 2]])] == 1, {g, SetPrecision[g0, prec]}, WorkingPrecision -> prec, AccuracyGoal -> 35]];
sF1E[gg_?NumericQ] := NSum[6^(k - 3) 2^(-gg c[k]), {k, 1, Infinity}, WorkingPrecision -> prec, Method -> "EulerMaclaurin"];
beta[g_] := Sqrt[(g - 1)/(g + 1)];
(* Kontrolle: Zaehlregel S2 *)
gL = g /. FindRoot[NSum[2 2^(-g c[k]), {k, 1, Infinity}, WorkingPrecision -> prec, NSumTerms -> 400] == 1, {g, 186/100}, WorkingPrecision -> prec];
Print["gamma_L = ", NumberForm[N[gL, 30], 30]];
Print["beta_sym = ", NumberForm[N[beta[gL], 30], 30]];
Print["halfln3 = ", NumberForm[N[Log[3]/2, 30], 30]];
(* Teil 1: 36 Kombinationen mit endlicher Loesung aus k935 (K = Zahl der Glieder in k935, Startwert; Wolfram summiert
   bis k = K + 20 und rechnet die Wurzel selbst). *)
kombis = {{"F1","D","M1",67,4.4897942757}, {"F1","D","M2",210,2.6046893162}, {"F1","E","M1",446,4.8879603262}, {"F1","F","M1",357,2.2464446298}, {"F2","A","M1",222,2.5603491539}, {"F2","B","M1",249,2.4687748638}, {"F2","C","M1",370,2.2323506423}, {"F2","D","M1",71,2.6988254332}, {"F2","D","M2",107,1.8078494782}, {"F2","E","M1",76,2.5515368691}, {"F2","E","M2",142,1.3610837947}, {"F2","F","M1",135,1.4325678678}, {"F3","A","M1",6,1.3518757815}, {"F3","A","M2",6,1.3518757815}, {"F3","B","M1",7,1.4880380717}, {"F3","B","M2",7,1.4880380717}, {"F3","C","M1",6,1.2735886110}, {"F3","C","M2",6,1.2735886110}, {"F3","D","M1",169,2.5055285621}, {"F3","D","M2",67,1.5849625007}, {"F3","E","M1",67,1.5849625007}, {"F3","E","M2",67,1.5849625007}, {"F3","F","M1",67,1.5849625007}, {"F3","F","M2",67,1.5849625007}, {"F4","D","M1",98,1.8646997646}, {"F4","D","M2",98,1.8646997646}, {"F4","E","M1",61,3.0370139840}, {"F4","E","M2",113,1.6237105345}, {"F4","F","M1",98,1.8646997646}, {"F5","A","M1",92,1.9902174768}, {"F5","B","M1",98,1.8646997646}, {"F5","C","M1",119,1.5289994306}, {"F5","D","M1",129,1.4163400861}, {"F5","D","M2",106,1.7167267064}, {"F5","E","M1",106,1.7167267064}, {"F5","F","M1",148,1.2335523637}};
Do[{form, f, m, K, g0} = kb; g = loese[form, f, m, K + 20, g0];
  Print["beta_", form, "_", f, "_", m, " = ", NumberForm[N[beta[g], 25], 25]], {kb, kombis}];

(* Teil 2: lange Summen unter M2 direkt (Glieder ab k = 4 bzw. 5 bei C, bis K + 23) *)
prec2 = 40;
lC[n_] := L["C", n]; lA[n_] := L["A", n]; lB[n_] := L["B", n];
sol[f_, ks_, g0_] := Module[{w = N[f /@ ks, prec2], a = N[c /@ ks, prec2]},
  beta[gg /. FindRoot[Total[Exp[Log[w] - gg a Log[2]]] == 1, {gg, SetPrecision[g0, prec2]}, WorkingPrecision -> prec2]]];
Print["beta_F1_F_M2 = ", NumberForm[N[sol[2^(# - 4) &, Range[4, 2650], 1.8021729019], 25], 25]];
Print["beta_F2_A_M2 = ", NumberForm[N[sol[lA, Range[4, 1485], 1.8582923682], 25], 25]];
Print["beta_F2_B_M2 = ", NumberForm[N[sol[lB, Range[4, 1780], 1.8369766689], 25], 25]];
Print["beta_F2_C_M2 = ", NumberForm[N[sol[lC, Range[5, 1700], 1.8423200374], 25], 25]];

(* Teil 3: F1-E-M2 (Gewicht 6^(k-3), k >= 3) mit NSum bis unendlich *)
sF[gg_?NumericQ] := NSum[6^(k - 3) 2^(-gg c[k]), {k, 3, Infinity}, WorkingPrecision -> 30, Method -> "EulerMaclaurin"];
g1 = gg /. FindRoot[sF[gg] == 1, {gg, 44792165961/10^10, 44792165962/10^10}, WorkingPrecision -> 30];
Print["beta_F1_E_M2 = ", NumberForm[N[beta[g1], 20], 20]];
