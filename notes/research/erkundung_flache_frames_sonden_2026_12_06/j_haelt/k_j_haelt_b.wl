(* Erkundung „Warum J nach 5 Takten hält“: Mittel-Operator C̄ = (C − A C A)/2 exakt (A = S/√15). Daten inline (S, τ wie k766_daten.json). *)
(* S, tau wie in ../wahl_bei_null_h534/k766b_gegenprobe.wl *)
Am = S/Sqrt[15]; Cm = DiagonalMatrix[tau]/4; Cb = Expand[(Cm - Am.Cm.Am)/2];
r1 = (Expand[Am.Am] == -IdentityMatrix[16]); r2 = (Expand[Cb.Am - Am.Cb] == ConstantArray[0, {16, 16}]);
cp = Factor[Expand[CharacteristicPolynomial[3600 Cb, x]]];
ToString[{r1, r2, cp}, InputForm]
