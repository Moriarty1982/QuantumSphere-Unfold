(* k892b: Gegenprobe zu H619 in Wolfram Language (laeuft im Cloud-Container; lokal kein Wolfram).
   Irrationale Rotation c = ArcCos[-7/11]/(2 Pi): CF, Dreier-Satz (3 Luecken), Diskrepanz, Naht-Rueckkehr. *)

c = ArcCos[-7/11]/(2 Pi);
N = 10000;

(* CF und Naeherungsbrueche *)
cf = ContinuedFraction[c, 20];
conv = Convergents[cf];
Print["CF(c) = ", cf];
Print["q_j = ", Denominator /@ conv];

(* Dreier-Satz: Luecken der Punktfolge {z*c}, z=0..N-1 *)
pts = Sort[FractionalPart[Range[0, N - 1]*c]];
gaps = Differences[Append[pts, 1 + First[pts]]];
(* Achtung: letzte Luecke = 1 - Last + First *)
gaps = Join[Differences[pts], {1 - Last[pts] + First[pts]}];
uq = Union[Round[gaps, 10^-12]];
Print["Anzahl verschiedene Luecken (gerundet 1e-12): ", Length[uq], " -> ", uq];
Print["groesste = Summe der kleineren? ", Abs[Max[uq] - (Total[Sort[uq]][[1]] + Sort[uq][[2]])] < 10^-12];

(* kleinste Luecke = |q_k c - p_k|, q_k groesster CF-Nenner <= N *)
qk = Max[Select[Denominator /@ conv, # <= N &]];
pk = Numerator[Select[conv, Denominator[#] == qk &][[1]]];
Print["q_k = ", qk, ", |q_k c - p_k| = ", Abs[qk*c - pk], ", kleinste Luecke = ", Min[uq]];

(* Naht-Rueckkehr: eps-Sweep *)
Do[
  ret = Select[Range[0, N], Min[FractionalPart[#*c], 1 - FractionalPart[#*c]] < eps &];
  d = Differences[ret];
  Print["eps = ", eps, ": ", Length[ret], " Rueckkehrten, Abstaende ", Union[d]];
  , {eps, {0.01, 0.001, 0.0001}}];

(* Diskrepanz *)
Do[
  xs = Sort[FractionalPart[Range[0, Nn - 1]*c]];
  D = Max[Table[
    cnt = Count[Select[xs, # >= i/1000 && # < (i + 1)/1000 &], True];
    Abs[cnt/Nn - 1/1000], {i, 0, 999}]];
  Print["N = ", Nn, ": D_N = ", D, ", 20 Log[N]/N = ", 20 Log[Nn]/Nn];
  , {Nn, {1000, 10000}}];

(* Irrationalitaet: CF bricht nicht ab *)
Print["CF bricht nicht ab (20 Glieder, kein Rest 0): ", Length[ContinuedFraction[c, 30]] == 30];


**Umnummerierung (15.12.2026):** ursprünglich als H578/k851 festgeschrieben (Vorab-Commit dac52812, 11.12.2026; PR #948 gemergt). Nach dem Merge war H578/k851 auf main anderweitig belegt (v5-r90, festgeschrieben als H578/k851), daher umnummeriert auf H619/k892 (nächste freie Nummern laut Uebergabe 15.12.2026); Rechnung k578 → k892. Inhalt unverändert.
