# H399 · Gibt es im Bestand eine Operation auf den 9 HS(5)-Kopien, die die Kopienpaare über Kreuz mischt (D4 → S₄)? Ergebnis

03.12.2026. Die Vorab-Notiz `Vorab_H399.md` (a545edf) wurde vor der Rechnung committet.

Rechnungen:
- Python: `k627_test_h399.py` → `k627_out.txt`. Die Tabelle D steht am Ende.
- Wolfram exakt: `k627b_gegenprobe.wl` → `k627b_out.txt`. Sie umfasst die 9 × 9-Gram, die Gruppe, die Bahnen, den Stabilisator von (0, 1, 5, 8) und die Muster der 126 Auswahlen.
  - Rückgabewert Null.
  - Einzige Warnung: `Symbol::undefined2`.
- Python und Wolfram stimmen in allen verglichenen Zahlen überein. Kein Qiskit.

## Urteil: widerlegt

Der Bestand hat keine Operation, die die Kopienpaare einer Lepton-Auswahl über Kreuz mischt:
- **Gruppe:** Die Gram-Gruppe der 9 Kopien ist S₃ ≀ ℤ₂, Ordnung 72 (mit Vorzeichen 144). Sie enthält S₄ nicht, es gibt kein Erzeugerpaar vom Typ (2, 3, 4).
- **Stabilisator:** Auf jeder der 9 Lepton-Auswahlen induziert der Stabilisator genau die D4 der Gram (Ordnung 8).
- **Turmoperatoren:** Von 27647 Turmoperatoren permutiert keiner die Kopienräume anders als die Identität.
- **Gleiche Kopplung:** Keine der 126 Viererauswahlen ist gleich gekoppelt, auch nicht nach Vorzeichenwechseln.
- **Mittelung:** Die Mittelung über die Bahn gibt die D4-Gram unverändert zurück.

Damit bleibt **D4 → S₄ eine Setzung**. Teile A und B waren nach der Vorab-Analyse nicht blind; das Urteil hängt an C, und C ist ebenfalls negativ.

## A · Gruppe der 9 Kopien
- **Gram-Gruppe:** 72 Permutationen der Struktur S₃ ≀ ℤ₂. Der Tausch a ↔ b gehört dazu. Elementordnungen 1:1, 2:21, 3:8, 4:18, 6:24.
- **S₄:** nicht enthalten (Python und Wolfram).
- **Realisierung durch den Turm:**
  - Unter den 27647 Bibliotheksoperatoren (Vektoren E_i und emb(e_i, v_k), Produkte wie in k626) permutiert nur die Identität die Kopienräume. Das trifft 230 Operatoren, darunter C₃₂ und L(E₀).
  - Die vorzeichenbehafteten Block-Permutationen der vier Cayley-Dickson-Blöcke geben 8 Gruppenelemente. Davon sind 4 Algebra-Automorphismen von HS(5). Der Tausch a ↔ b ist als Matrix vorhanden, aber kein Automorphismus.
  - Zu jedem der 72 Elemente gibt es einen orthogonalen Lift. Er ist aus der Gram konstruiert, nicht aus dem Turm.
- **Bahnen:** Die 9 Lepton-Auswahlen bilden eine einzige Bahn (Größe 9). Alle 126 Auswahlen zerfallen in Bahnen der Größen 9, 9, 36, 36, 36. Damit ist die offene Frage aus H142 beantwortet: eine Bahn, nicht drei.
- **Stabilisator:** Ordnung 8, induziert auf den vier Kopien die D4 der Gram. Ein Kreuztausch kommt nicht vor.

## B · Kopplungsmuster der 126 Viererauswahlen
| Muster der 6 Nebendiagonalen (v-Gram) | Anzahl |
|---|---|
| −½ ×4, ¼ ×2 | 45 |
| −½ ×3, ¼ ×3 | 36 |
| −½ ×2, ¼ ×4 (darunter die 9 Lepton-Auswahlen) | 45 |

Gleiche Nebendiagonalen gibt es in 0 von 126 Auswahlen, weder mit Vorzeichen noch im Betrag noch nach Vorzeichenwechseln. Für die Lepton-Gram (Einträge ¼ und ⅝) gilt dasselbe.

## C · Nicht isometrische Operatoren und abgeleitete Räume
- **(i)** Auf jeder Lepton-Auswahl ist nur die Identitätspermutation durch Bibliotheksoperatoren realisiert: 230 Operatoren, bei (1, 2, 3, 6) 237, alle orthogonal. Die Gram danach ist unverändert: Spektrum {5/2, ¾, ¾, 0}, a = ½, b = ½, ‖Rest‖ = √(3/8). Nicht normtreue Turmoperatoren erzeugen keinen Kreuztausch.
- **(ii)** Die 9 × 9-Gram hat Rang 4 und das Spektrum 9/4 (vierfach) und 0 (fünffach). Der Bildraum ℝ⁴ = ℝ² ⊗ ℝ² ist unter der Gruppe irreduzibel, schon unter S₃ × S₃. Keine geprüfte Untergruppe hat eine Bahn mit höchstens vier Vektoren. Die Zeilen- und Spaltensummen der 3 × 3-Anordnung sind null. Vier natürliche, gleich gekoppelte Moden gibt es dort nicht.
- **(iii)** Das Mittel der Lepton-Grams über die Bahn ist in jeder gruppentreuen Indizierung gleich der Referenz-Gram: a = ½, b = ½, ‖Rest‖ = 0,612. Die Gram hängt nur von der v-Gram ab, und diese ist gruppeninvariant. Erst ein S₄-Mittel gibt Rest 0, und das ist die Setzung selbst.

## D · Tabelle
| Kandidat | im Bestand? | Kreuztausch? | S₄-gleich? | W-Form? |
|---|---|---|---|---|
| Gram-Gruppe S₃ ≀ ℤ₂ | ja | nein (D4) | nein | nein |
| Turmoperatoren (27647) | ja | nein (nur Identität) | nein | nein |
| Block-Permutationen, Tausch a ↔ b | als Matrix; 4 von 8 Automorphismen | nein | nein | nein |
| orthogonale Lifts | nein (aus der Gram) | nein | nein | nein |
| 126 Viererauswahlen | ja | – | nein (0/126) | nein |
| Bildraum ℝ⁴ | abgeleitet | – | nein (irreduzibel) | nein |
| Mittel über die Bahn | ja | – | nein (= Referenz) | nein |

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - Die Symmetrie der 9 Kopien ist S₃ ≀ ℤ₂ und enthält S₄ nicht. Das gilt allein schon für die Gram, unabhängig von der Realisierung.
  - Kein Turmoperator der Bibliothek permutiert Kopienräume.
  - Keine vier Kopien sind gleich gekoppelt. Grund: Es gibt nur drei Werte für a und drei für b.
  - Die 9 Lepton-Auswahlen bilden eine Bahn.
- **Gesetzt (unverändert):** D4 → S₄, Abzug des Eigenanteils, Z2, Ψ_⊥ = Kern.
- **Nachträglich:**
  - Die Lepton-Gram zerfällt exakt in G = ½ J₄ + ½ V. Dabei ist V die v-Gram der vier Kopien.
  - Der Gleichvektor und damit die W-Gewichte ¼, ¼, ½ (H397) kommen aus dem gemeinsamen Realteil. Die D4-Brechung kommt allein aus den Kopienrichtungen V.
  - Auch eine S₄-gleiche V, also V = 1 (orthogonale Kopien), gäbe G = ½ J₄ + ½ · 1. Das hat die Diagonale +½ und nicht den W-Wert b = −a.
  - Die Lücken D4 → S₄ und „Eigenanteil“ sitzen also an verschiedenen Stellen von G. Selbst eine gelöste S₄-Frage ließe die Diagonale offen.

## Seed-Liste
Die Zahl bleibt gleich (7 Zahlen, 2 Bits, 11 Setzungen). Kein Eintrag fällt weg. Die W-Setzungen stehen außerhalb der Zählung.

## Bilanz (Strang W, H393–H399)
Sechs Rechnungen in Folge ohne „trägt“:
- H393 widerlegt.
- H394 bis H397 tragen teilweise.
- H398 und H399 sind widerlegt.

Die offene Wahl ist gewandert:

ε → χ/g → v → C ↔ S → dim Ψ_⊥ = 2 → (Ψ_⊥ = Kern, J_B, Beträge) → (N = 4, Eigenanteil) → D4 → S₄

Dabei wurde sie nicht kleiner. Der Endstand aus H396/H397 bleibt:

W ist der Austauschteil des Summenfelds von vier gleich gekoppelten Moden. Gesetzt sind
- D4 → S₄ (jetzt nachweislich ohne Bestandsoperation),
- der Abzug des Eigenanteils,
- Z2,
- Ψ_⊥ = Kern.

Das Ziel (3g, −g) ist weiterhin aus H379/H380 übernommen.

## Grenzen
- Die Operatorbibliothek ist auf Produkte zweiter Ordnung begrenzt.
- Der Bahntest in C(ii) nutzt Untergruppen mit zwei Erzeugern.
- Andere Kopienmengen außerhalb der 9 aus k321 sind nicht im Bestand und wurden nicht geprüft.

## Weggabel (für den Autor)
(a) **Strang W anhalten** und H393–H399 mit Bilanz und Endstand als Runde v5-r11 einbauen (Empfehlung; seit H393 kein „trägt“, zwei Widerlegungen in Folge).
(b) Den Abzug des Eigenanteils im Bestand suchen. Das ist nach dem Nachtrag eine von D4 → S₄ getrennte Lücke in der Diagonale von G.
