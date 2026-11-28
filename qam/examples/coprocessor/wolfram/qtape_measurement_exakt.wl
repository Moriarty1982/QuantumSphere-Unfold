identity = IdentityMatrix[2];
h = {{1, 1}, {1, -1}}/Sqrt[2];
x = {{0, 1}, {1, 0}};
z = DiagonalMatrix[{1, -1}];
p0 = DiagonalMatrix[{1, 0}];
p1 = DiagonalMatrix[{0, 1}];
cx = KroneckerProduct[identity, p0] + KroneckerProduct[x, p1];
bell = FullSimplify[cx.KroneckerProduct[identity, h].{1, 0, 0, 0}];
Do[
  projected = KroneckerProduct[identity, If[bit == 0, p0, p1]].bell;
  final = FullSimplify[KroneckerProduct[If[bit == 0, x, z], identity].projected];
  Print[InputForm[{bit, FullSimplify[Conjugate[projected].projected], final}]],
  {bit, {0, 1}}
];
