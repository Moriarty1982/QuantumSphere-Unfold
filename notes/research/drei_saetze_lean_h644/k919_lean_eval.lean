import QSFormal.Turmsaetze.Erfuellbar

/-! k919 (Test H644): Stichproben mit `#eval` zu den Definitionen des Blocks S.
`sortenZahl j` zählt die Bahnen auf Stufe n = j + 4, `alleSig k` listet die Elemente von Σ_{k+3}.
Aufruf im Ordner formal/: `lake env lean ../notes/research/drei_saetze_lean_h644/k919_lean_eval.lean` -/

open QSFormal.Kopienturm

#eval IO.println s!"sorten_n4 = {sortenZahl 0}"
#eval IO.println s!"sorten_n5 = {sortenZahl 1}"
#eval IO.println s!"sorten_n6 = {sortenZahl 2}"
#eval IO.println s!"gruppenordnung_n4 = {(alleSig 1).length}"
#eval IO.println s!"gruppenordnung_n5 = {(alleSig 2).length}"
#eval IO.println s!"gruppenordnung_n6 = {(alleSig 3).length}"
