# Hints for Tupel.lean (13 statements; pure combinatorics, no ring)

`alle 0 = [null, eins, om, omq]`, `alle (j+1) = (alle j).flatMap (fun a => (alle j).map (fun b => (a, b)))`; same for
`alleNN` with three letters; `anzahlNN (j+1) t = anzahlNN j t.1 + anzahlNN j t.2`; `binom` by Pascal's rule.
`T4` has `DecidableEq`; `CD T4 j` gets it from `decEqCD` (Kopienturm.lean line 114).
- `alle_length`: induction; `List.length_flatMap`/`List.sum_map`... simplest: private lemma
  `(l.flatMap (fun a => l'.map (fun b => (a, b)))).length = l.length * l'.length` by induction on `l`
  (`List.flatMap_cons`, `List.length_append`, `List.length_map`). `4^(2^(j+1)) = 4^(2^j) * 4^(2^j)` (`Nat.pow_succ`,
  `Nat.pow_add`, `Nat.mul_two`).
- `alle_vollstaendig`: induction; `List.mem_flatMap`, `List.mem_map`; for `j+1` destructure `t = (a, b)`.
- `alle_nodup`: private lemma: if `l`, `l'` are `Nodup` then the product list is `Nodup`
  (`List.pairwise_flatMap`, `List.pairwise_map`, or induction with `List.nodup_append`); pairs are injective.
- `mem_alleNN`, `anzahlNN_le`, `anzahlNN_null`, `klassen_existenz`: inductions on j (for `klassen_existenz` split
  `r = r1 + r2` with `r1, r2 ≤ 2^j` via `omega`; for `mem_alleNN` use `anzahlNN_le` on both halves).
- `zaehlung_nach_r` is the hard one. Recommended route (flattening, avoids Vandermonde):
  1. `private def woerter : Nat → List (List T4)` with `woerter 0 = [[]]`,
     `woerter (n+1) = [null, eins, om, omq].flatMap (fun c => (woerter n).map (c :: ·))`, and
     `private def gew (l : List T4) : Nat` = number of non-null letters (e.g. `(l.map gewicht).sum` or a recursion).
  2. `((woerter n).filter (fun l => gew l = r)).length = binom n r * 3 ^ r` by induction on n (for all r), with
     Pascal: the first letter is `null` (1 way, weight r remains) or non-null (3 ways, weight r-1 remains);
     cases r = 0 / r+1. (`List.filter_append`, `List.filter_map`, `List.length_map`; `gew (c :: l) = gewicht c + gew l`.)
  3. `woerter (n + m) = (woerter n).flatMap (fun l => (woerter m).map (l ++ ·))` by induction on n
     (`List.flatMap_assoc`, `List.map_flatMap`, `List.flatMap_map`, `List.map_map`).
  4. With `toList j : CD T4 j → List T4` from Kopienturm.lean (`toList 0 x = [x]`, `toList (n+1) x = toList n x.1 ++
     toList n x.2` - check the definition): `(alle j).map (toList j) = woerter (2^j)` by induction on j using 3
     (`2^(j+1) = 2^j + 2^j`), and `gew (toList j t) = anzahlNN j t`.
  5. Transfer: `((alle j).filter (fun t => anzahlNN j t = r)).length
       = (((alle j).map (toList j)).filter (fun l => gew l = r)).length` (`List.filter_map` + `List.length_map`).
  Alternative route: Vandermonde's identity for `binom` plus a convolution formula for the product list - harder.
  Watch out for casts `2^(j+1)` vs `2^j + 2^j` in dependent positions (rewrite the numeral argument of `woerter`
  with `congrArg`, not the type of `CD`).
- `zahlen`, `zahlen_okt`, `aufteilung_stufe6`: `decide` (or `by decide +kernel`, or `rfl`/`constructor`).
- All lists here are small objects for the kernel only at j ≤ 1; do not `decide` anything about `alle 2` or bigger.
- `alleNN_length`, `alleNN_nodup`: same proofs as for `alle` with three letters
  (`3^(2^(j+1)) = 3^(2^j) * 3^(2^j)`).
