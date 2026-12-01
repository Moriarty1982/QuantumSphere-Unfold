(* Exact checks in orthonormal orbit coordinates from H300. *)
omega = (-1 + I Sqrt[3])/2;
cycle = {{0, 0, 1}, {1, 0, 0}, {0, 1, 0}};
phases = DiagonalMatrix[{1, omega, omega^2}];
rot = {{-1/2, -Sqrt[3]/2}, {Sqrt[3]/2, -1/2}};
block[matrices_] := ArrayFlatten[Table[
   If[j == k, matrices[[j]], ConstantArray[0, {Length[matrices[[j]]], Length[matrices[[k]]]}]],
   {j, Length[matrices]}, {k, Length[matrices]}]];
check[label_, g_, z_] := Module[{theta = omega g, id = IdentityMatrix[7], p, dimensions},
  p = FullSimplify[ConjugateTranspose[z].z];
  dimensions = Table[7 - MatrixRank[FullSimplify[theta - omega^k id]], {k, 0, 2}];
  Print[label, ": grades=", dimensions, ", support=", MatrixRank[p], ", max=", 3 Min[dimensions],
    ", exact residuals=", FullSimplify[
      {z.theta - omega theta.z, MatrixPower[z, 3] - p, p.p - p}] == ConstantArray[0, {3, 7, 7}]];
];
Print["Full-carrier determinant phase: ", FullSimplify[omega^7]];
check["N", block[{cycle, cycle, {{1}}}], block[{phases, phases, {{0}}}]];
check["G, fixed dimension 1", block[{cycle, rot, rot}], block[{phases, ConstantArray[0, {4, 4}]}]];
check["G, fixed dimension 3", block[{cycle, IdentityMatrix[2], rot}],
  block[{phases, ConstantArray[0, {4, 4}]}]];
