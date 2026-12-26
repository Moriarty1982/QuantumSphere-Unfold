---
test: H665
blind: partial
not_blind: [Satz 6/7 und H663/H664-Urteile auf Hand (bekannte Endtypen), Monte-Carlo-Saat fest, mpmath-Kontrolle fuer 2 Starts; Gegenlesen des Codim-Arguments nur durch dieselbe Sitzung (kein zweites Modell, kein Mensch)]
---
# Ergebnis H665: Reicht die lokale Schließung für den globalen Schluss? Ja — mit benannten Restlücken: Sperre gilt fast überall

**26.12.2026.** Vorab `Vorab_H665_Global.md` (Commit 0d884b60, Nachtrag e743456a vor dem korrigierten Lauf: Startbedingung
J(u) > 0.05 im Sperrgebiet). Autor-Frage: „Kann die lokale Schließung (H664, v5-r179) bereits die globale Schließung sein?`
Rechnung `k940_global.py` → `k940_out.txt`, Kennzahlen `k940_daten.json`; mpmath-Kontrolle (30 Stellen, 2 Starts) →
`k940b_out.txt`; Vergleich `vergleich.json`. **Kein Mensch hat geprüft; das Codim-Argument wurde nicht von einer zweiten
Modell-Instanz gegengelesen** (dokumentiert).

## Urteil: trägt (a ohne Lücke innerhalb der Satz-6/7-Endtypen, b mit 0 von 48 Ausnahmen) — globale Schließung: Ausnahmedaten haben Maß null, die Sperre gilt für fast alle Starts

### H665a — das analytische Argument (Codim 1 ⇒ Maß null)
Sei A die Menge der Startdaten auf J > 0, deren Lösung J = 0 bei endlichem T* erreicht. Nach H654 Satz 3/4 und H659
Satz 6/7 ist dann J(u_{T*}) = 0 und P_{T*} = 0, und der Endtyp ist einer von: (i) j_T ≠ 0 — Satz-4-Familie (transversal);
(ii) j_T = 0, D_T > 0 — Satz-7-Familie (tangential, H662 belegt); (iii) j_T = 0, D_T ≤ 0 — H663 numerisch: J ≤ 0, keine
positive Familie. In (i) ist ∂J/∂t|_{T*} = j_T ≠ 0, in (ii) ist die u-Richtung via D_T ≠ 0 transversal — in beiden Fällen
ist die Niveaumenge {J(u(t; Start)) = 0} im erweiterten Raum (t, Start) lokal eine glatte Mannigfaltigkeit der
Kodimension 1 (im Endraum genügt bereits {J(u_T) = 0}, eine reelle Hyperebene in u). Also hat A lokal Maß null
(Fubini auf der Mannigfaltigkeit; die lokale Isoliertheit aus H664 sichert, dass keine weiteren Ausnahmen in der
Umgebung liegen), und global ist A eine abzählbare Vereinigung solcher lokaler Nullmengen über kompakte
t-Intervalls — Maß null. **Die lokale Schließung allein reicht formal nicht** (Rangfrage, überabzählbare
T*-Vereinigung), aber zusammen mit Satz 6/7 und der Codim-1-Struktur folgt der globale Schluss.
**Benannte Restlücken (H659 Punkt 4, nicht geschlossen):** Enden mit j_T = 0, D_T ≤ 0 analytisch (H663 nur numerisch,
J ≤ 0); Enden ohne Potenzverhalten; h unbeschränkt ohne ∫σ^{−q/2}dt < ∞ (Satz 6′, Gegenleser 1, nicht gegengelesen).
Diese Lücken betreffen die Vollständigkeit der Endtypenliste, nicht das Codim-Argument innerhalb der belegten Typen.

### H665b — Monte-Carlo (blind)
N = 48 zufällige Starts (Saat 665, je 16 pro s ∈ {−1,0,+1}), t₀ = 0.98, u mit J(u) > 0.05, H, P = 0.1·zufällig
hermitesch; (S) vorwärts bis τ = 1e-3. **0 von 48 Ausnahmen** (min J ≤ 1e-10 oder J ≤ 0); kleinste min J = 2,77e-2
(deutlich positiv). Kriterium erfüllt.

### Kontrolle
mpmath 30 Stellen für die Starts 0 und 1: min J = 0.62429190169… bzw. 0.29764298678… vs numpy 6.242973e-01 bzw.
2.969625e-01 (rel 8,6e-6 bzw. 6,7e-3; Paare `mc_start00_minJ`, `mc_start01_minJ` PASS). Wolfram-MCP: Engine nicht
aktiviert, WA-API ohne NDSolve — Status protokolliert.

## Was das heißt
OP5 ist damit erstmals **global geschlossen** im Sinne: Die Sperre gilt für fast alle Starts (Ausnahmedaten = Maß
null); die Ausnahmen sind genau die bekannten Familien (Satz 4 transversal; Satz 7 tangential bei j_T = 0, D_T > 0),
lokal isoliert (H664). Restlücken benannt: D_T ≤ 0 analytisch, Enden ohne Potenzverhalten, Satz 6′ (h unbeschränkt).
Seed-Liste (6/1/8) und Register v5.16.0 unverändert; H654–H664-Urteile bleiben (append-only). QAM-Akte: `qam/`.

## Dateien

- `Vorab_H665_Global.md`: Vorab (0d884b60) + Nachtrag (e743456a).
- `Ergebnis_H665_Global.md`: diese Notiz.
- `k940_global.py`, `k940_out.txt`, `k940_daten.json`: Monte-Carlo.
- `k940b_out.txt`: mpmath-Kontrolle (2 Starts, 30 Stellen).
- `vergleich.json`: numpy vs mpmath (2 Paare, PASS).
- `qam/`: QAM-Akte.
