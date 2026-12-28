(* k968b: Gegenprobe zu k968 (H693, OP1 global) — unabhängige Implementierung in Wolfram Language.
   Vorab: Vorab_H693_OP1_Global.md (Commit 8676e793). Fallstrick: N vor Sort. *)

root = "C:\\workspace\\Quantum-Sphera";
regPath = root <> "\\qam\\recipes\\data\\register_v5_16_0.json";
reg = Import[regPath, "JSON"];
raw = Import[regPath, "Text"];

tol = 5.*10^-8;

(* K0: Struktur + 7 LB-Items (k967-Logik) *)
entries = reg["entries"];
deps = reg["dependencies"];
ms = reg["model_state"];
setItems = Flatten[Values[deps][[All, "set"]] /. Missing -> {}];
betaTokens = {"counting", "beta_sym", "S2", "postulate J", "Casimir", "weight 2", "area"};
isBeta[s_String] := MemberQ[LowerCase /@ betaTokens, LowerCase[s]] || StringContainsQ[ToLowerCase[s], Alternatives @@ ToLowerCase /@ betaTokens];
allSet = Union[setItems];
loadBearing = Select[allSet, isBeta];
k0 = {Length[entries] == 27, Length[deps] == 15, Length[ms] == 21, Length[setItems] == 44, Length[loadBearing] == 7,
      StringContainsQ[raw, "beta_sym=0.5494056410"]};

(* Floats sammeln *)
vals = Reap[Sow[Nothing]; scan[o_] := Which[
  MatchQ[o, _Association], scan /@ Values[o],
  MatchQ[o, _List], scan /@ o,
  MatchQ[o, _?NumericQ], Sow[N[ o ]],
  MatchQ[o, _String], (Sow[N[#]] &) /@ ToExpression /@ StringCases[o, RegularExpression["[0-9]+(?:\\.[0-9]+)?(?:[eE][+-]?[0-9]+)?"]] /. {Failure -> Nothing}
  ]; scan[reg]; ][[2, 1]];

beta = 0.54940564097452899867;
bs10 = 0.5494056410;
gammaL = Cosh[2 ArcTanh[beta]];
gammaM = 2*0.118766478982960;
tokens = <|
  "beta_sym_voll" -> beta, "beta_sym_10" -> bs10, "K_2_3" -> 2/3,
  "eps_artanh_beta" -> ArcTanh[beta], "beta_sq" -> beta^2,
  "gamma_L" -> N[gammaL], "gamma_M" -> N[gammaM], "ln3" -> N[Log[3]],
  "pi_4" -> N[Pi/4], "half" -> 0.5|>;

(* Kandidaten *)
tv = Values[tokens];
cands = Union[Join[N /@ vals, N /@ tv]];
Do[cands = Union[Join[cands, {a + b, a - b, a*b, a/b, 2 a, a/2, a^2, Sqrt[Abs[a]]}]], {a, N /@ tv}, {b, N /@ tv}];
(* kombiniere nur Token-Paare, um Explosion zu vermeiden *)
cands = Union[Join[N /@ vals, N /@ tv,
  Flatten[Table[{a + b, a - b, a*b, a/b}, {a, N /@ tv}, {b, N /@ tv}]],
  Flatten[{2 #, #/2, #^2, Sqrt[Abs[#]]} & /@ (N /@ tv)]]];

targets = <|
  "beta_sym_voll" -> beta, "K_2_3" -> N[2/3], "eps" -> N[ArcTanh[beta]],
  "beta_sq" -> N[beta^2], "gamma_M" -> N[gammaM]|>;
shifts = {0., 0.5, -0.5};

hits = Table[
  {tname, Length[Select[Flatten[Table[c + sh, {c, cands}, {sh, shifts}]], Abs[# - tv] <= tol &]]},
  {tname, tv} /. Thread[Keys[targets] -> Values[targets]], {tname, Keys[targets]}];
(* einfacher: *)
hits = Table[{tname, Count[Flatten[Table[c + sh, {c, cands}, {sh, shifts}]], x_ /; Abs[x - targets[tname]] <= tol]}, {tname, Keys[targets]}];

(* H693b: K=2/3 aus H683-Zutaten *)
js = {1/2, 1, 3/2};
kVars = {N[(Total[js])^2/(2 Total[js (js + 1)])], N[(Total[js])^2/Total[js (js + 1)]]};
js2 = {1/2, 1/2, 1, 3/2};
kVars = Join[kVars, {N[(Total[js2])^2/(2 Total[js2 (js2 + 1)])], N[(Total[js2])^2/Total[js2 (js2 + 1)]]}];
kFollows = AnyTrue[kVars, Abs[# - 2/3] <= tol &];

epsRecon = N[1/2 ArcCosh[gammaL]];
epsIdent = Abs[epsRecon - N[ArcTanh[beta]]] < 10^-12;

Print["K0_pass = ", If[AllTrue[k0, TrueQ], 1, 0]];
Print["n_load_bearing = ", Length[loadBearing]];
Print["n_cands = ", Length[cands]];
Do[Print["hits[", t, "] = ", h], {t, h} /. hits];
Print["k_follows_from_H683 = ", If[kFollows, 1, 0]];
Print["eps_recon_ident = ", If[epsIdent, 1, 0]];

out = {"K0_pass" -> If[AllTrue[k0, TrueQ], 1, 0], "n_load_bearing" -> Length[loadBearing],
  "n_cands" -> Length[cands], "hits" -> Association[hits], "k_follows_from_H683" -> If[kFollows, 1, 0],
  "eps_recon_ident" -> If[epsIdent, 1, 0]};
Export[FileNameJoin[{Directory[], "k968b_out.txt"}], StringRiffle[KeyValueMap[(ToString[#1] <> " = " <> ToString[#2]) &, out], "\n"], "Text"];
Export[FileNameJoin[{Directory[], "k968b_daten.json"}], out, "JSON"];
Quit[]
