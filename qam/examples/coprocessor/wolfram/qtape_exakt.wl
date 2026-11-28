(* The first two qtape_tb rows of check_qtape.py, restricted to amplitudes 00 and 01. *)
h = {{1, 1}, {1, -1}}/Sqrt[2];
x = {{0, 1}, {1, 0}};
w = (1 + I)/Sqrt[2];
hdl = {{0, 1, 0, 0, 1, 0, 0, 0}, {1, 0, 0, 0, 0, 0, 0, -1}};
Do[
  spinor = FullSimplify[DiagonalMatrix[{1, w^sign}].h.{1, 0}];
  phase = FullSimplify[ComplexExpand[Im[Conjugate[spinor[[1]]] spinor[[2]]]]];
  decoded = Partition[hdl[[If[sign == 1, 1, 2]]], 4].Table[w^power, {power, 0, 3}]/Sqrt[2];
  difference = FullSimplify[If[phase > 0, x.spinor, spinor] - decoded];
  Print[InputForm[{sign, phase, difference}]],
  {sign, {1, -1}}
];
