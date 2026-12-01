# Ergebnis H277 (k494): Gibt es im Bestand einen Grund für u² = 0 an der Wand zu M?

Stand 29.11.2026. Vorab-Notiz: `Vorab_H277_Grund_fuer_Null_Einheit.md` (Commit 23d4452, vor der Rechnung). Überwiegend **nicht blind**: Der Satz
in Teil A stand vor der Rechnung analytisch fest; offen war nur, was die Kandidaten G1 bis G5 ergeben.

## Urteil
**Widerlegt** (nach der vorab festgelegten Regel: K1 gilt, kein Kandidat erzwingt B = 0, K3 trifft zu).

Gemeint ist damit genau dies: Im Bestand gibt es **keinen Grund** für u² = 0. Zwei angenommene Prinzipien, die Frame-Gleichberechtigung (als
Tausch der beiden Seiten gelesen) und die Erhaltung der Intensität, verlangen an der Wand |A| = |B| und damit gerade die beiden anderen Fälle
(reine Verdrehung oder reiner Spiegel). Die Lesart β_sym = ½ ln 3 braucht eine Wand ohne Rückweg als eigene, symmetriebrechende Annahme. Die
Algebra von H275/H276 bleibt richtig; widerlegt ist die Hoffnung, die Setzung aus dem Bestand zu begründen.

## Was u² = 0 bedeutet (hergeleitet, exakt)
Im Wandprodukt mit einem Spiegel und einer Verdrehung (Muster (+1, −1) aus k452: j² = +1, i² = −1, k = ji, k² = +1) zerlegen die beiden
Projektoren e± = ½(1 ± j) jeden Erzeuger ohne Diagonalanteil in zwei Einbahn-Teile:

u = A n₊ + B n₋,  n₊ = e₋ i e₊ = ½(i − k),  n₋ = e₊ i e₋ = ½(i + k),  u² = −AB.

- n₊ führt von der einen Seite (e₊, Ruheframe R) auf die andere, n₋ zurück. A ist die Amplitude des Hinwegs, B die des Rückwegs.
- Fluss von R aus: Verhältnis β(s) = A tan(√(AB) s)/√(AB), für AB < 0 entsprechend tanh.
- **u² = 0 ⇔ AB = 0 ⇔ kein Rückweg.** Dann ist β(s) = A s exakt; Verhältnis = Tiefe.
- Die drei Lesarten der Tiefe ½ ln 3 aus H276 sind B/A = −1 (½), B/A = 0 (0,549306) und B/A = +1 (0,612151).

Python (Reste ≤ 9·10⁻¹⁶) und Wolfram (exakt, eigene 2×2-Darstellung) stimmen überein.

## Die Kandidaten
| Kandidat | Befund | Erzwingt B = 0? |
|---|---|---|
| G1 Stabilität (Anschluss an k449) | Fluss beschränkt nur für AB > 0, linear bei AB = 0, exponentiell für AB < 0. Stabilität gibt die Ungleichung AB ≥ 0; u² = 0 ist deren Rand. | nein (nur Ungleichung) |
| G2 Frame-Gleichberechtigung | (a) Konjugation mit j: n± → −n±, keine Bedingung. (b) Tausch der Seiten e₊ ↔ e₋ (Konjugation mit k oder i) vertauscht n₊ und n₋; invariant ist nur \|A\| = \|B\|. | nein; **verlangt \|A\| = \|B\|** |
| G3 Intensität erhalten | L_u antisymmetrisch nur für B = A (max\|L + Lᵀ\| = 0 / 1 / 2 für B/A = +1 / 0 / −1). | nein; **verlangt B = A** |
| G4 Selbstdualität | selbstdualer Punkt β = √2 − 1 = 0,41421; weit außerhalb des Korridors. | nein |
| G5 (i) Regel mit Projektor | (X·e₊)² = 0 für X = i, k; X e₊ = ±n₊. Gibt B = 0, aber nur, wenn man die Regel als ψ′ = w X e₊ ψ **ansetzt**. | nur als Annahme |
| G5 (ii) Dephasierung (HC als Messung) | Zeno-Einfrieren (β = 0,224; 0,074; 0,023 bei δ = 0,1; 0,01; 0,001), kein linearer Fluss. | nein |

Kontrollen:
- Sedenion-Nullteiler u = e₁ + e₁₀ (Teil C): L_u antisymmetrisch, Rang 12, Kern 4, Rang(L²) = 12, also keine Jordan-Kette und kein linearer
  Fluss. Nullteiler des Divisionsturms liefern den Einbahn-Fall nicht.
- Drei Wände mit äußerem Spiegel (Teil D, alle vier Muster): Für alle sechs J-ungeraden Einheiten gilt (L_X L_e₊)² = 0. Der Einbahn-Erzeuger
  existiert also in jedem Turm mit äußerem Spiegel; das ist Existenz, kein Grund.

## Zahlen (Teil E)
- Die Daten (m_W, 2σ) lassen für den Rückweg nur B/A ∈ [−0,0042; +0,0086].
- Das Zählpostulat entspricht B/A = +0,0018 (kleiner Rückweg auf der beschränkten Seite). Das ist eine Umrechnung, keine Herleitung.
- Unter G2 (b) oder G3 wäre die Tiefe ½ ln 3 als 0,5 oder 0,612151 zu lesen; beide liegen weit außerhalb des Korridors [0,549074; 0,549784].
  Das trifft nur die Lesart ½ ln 3, nicht das Zählpostulat.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** Zerlegung u = A n₊ + B n₋ mit u² = −AB; u² = 0 ⇔ kein Rückweg; Flussformel; Befunde G1 bis G5; Kontrollen C und D.
- **Gesetzt:** Muster (+1, −1) für die Wand zu M (aus k452 übernommen); Anwendung der Frame-Gleichberechtigung und der Intensitätserhaltung auf
  den Erzeuger an der Wand (im Bestand sind beide für Zustände formuliert; diese Übertragung ist eine Lesart und im Kriterium K3 so benannt);
  Tiefe ½ ln 3.
- **Nachträglich (nicht Teil des Urteils):** n₊ ist die Mischung aus Verdrehung und Schub zu gleichen Teilen, n₊ = ½(i − k) = i e₊. Die Zählung
  des Bestands unterscheidet diese beiden Routen nicht (r70.2). Ob daraus ein Grund wird, ist nicht geprüft; es wäre eine neue Frage mit eigener
  Vorab-Notiz.

## Folge (wie vorab festgelegt)
- Das Register bleibt beim Zählpostulat (β_sym = 0,5494056, m_W = 80,3615 GeV). Die Lesart ½ ln 3 (m_W = 80,3572 GeV) bleibt als benannte
  Alternative mit der Setzung „Wand ohne Rückweg“ stehen.
- OP1 bleibt offen. Keine Companion-Runde aus diesem Thread; Vorlage für r81 ist `../null_fluss_h276/Kurzfassung_fuer_Artikel.md` (um H277 ergänzt).
- Offene Frage, falls der Strang wieder aufgenommen wird: Was bricht an der Wand zu M die Gleichberechtigung der beiden Seiten? Kandidat aus dem
  Bestand wäre nur die Links-Asymmetrie von G (H267, −3 : 1); ungeprüft.

## Werkzeuge und Grenzen
Python (numpy, scipy, mpmath) für die Hauptrechnung, Wolfram Language für die exakte Gegenprobe in unabhängiger Darstellung. Qiskit erwogen für
G5 (ii), nicht nötig (geschlossene Form). Grenzen: Zwei-Seiten-Modell der Wand; G1 prüft Beschränktheit des Flusses, nicht eine Energie; G5 (ii)
ist ein einfaches Dephasierungsmodell.
