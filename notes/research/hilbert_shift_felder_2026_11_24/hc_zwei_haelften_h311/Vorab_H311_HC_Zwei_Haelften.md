# Vorab-Notiz H311 (k535): Warum braucht OP1 u² = 0, und kommt die Zwei in K = 2 daher, dass der HC in zwei gleiche Bereiche teilt?

Stand 30.11.2026, vor der Rechnung. Anlass: Der Autor nimmt den Strang wieder auf („dann suchen wir jetzt erstmal nach dem grund, wieso op1
das so braucht“; „prüfe bitte ob die zwei evtl. daher kommen könnte weil der hc alles in zwei gleiche bereiche aufteilt“). Bezug: OP1; r70,
k395, H247, H276, H277, H280, H284 bis H288, H296. Nummern H311, k535 gegen `main` und offene Zweige geprüft (frei).

## Frage
1. Braucht OP1 die Bedingung u² = 0 überhaupt, und wofür genau?
2. Kandidat des Autors: Die Zwei in K = 2 kommt daher, dass der HC alles in zwei gleiche Bereiche teilt. Trägt das, und ist es mehr als eine
   weitere Umbenennung?
3. Gibt es eine Dynamik im Bestand (nicht nur eine Lesart), die den Null-Fluss erzeugt?

## Vorwissen geprüft
- **Bilanz H284 bis H288 und H296:** u² = 0 hat fünf Namen bekommen (kleinste Verdrehung, gleiche Gewichte, Haftung, Leck, Feld des
  Lichtpunkts). Alle sagen dasselbe: Der Erzeuger der Wand ist nilpotent. Kein Name war ein Grund.
- **H277:** u = A n₊ + B n₋ mit n± = e∓ i e±, u² = −AB; u² = 0 ⇔ kein Rückweg. G2/G3: Frame-Gleichberechtigung (als Seitentausch) und
  Intensitätserhaltung verlangen |A| = |B|. **G5 (i):** (X e₊)² = 0 für X = i, k, „gibt B = 0, aber nur, wenn man die Regel als ψ′ = w X e₊ ψ
  ansetzt“. **G5 (ii):** Dephasierung als Zeno-Grenzfall friert ein, kein linearer Fluss. Nachträglich dort: n₊ = ½(i − k) = i e₊.
- **H280:** gedrehter Spiegel = Verdrehung K/2; u² = 1 − K²/4. **H285:** K = 2 ⇔ beide Routen gleich gewichtet; das gleiche Gewicht blieb gesetzt.
- **H286:** Relaxationsmodell endet bei u² = ν², Rand = Rayleigh-Kriterium; Zähigkeit, Antrieb, Dämpfung nicht im Bestand.
- **H288:** Eingabe ½ = Gewicht des Spin-Lifts; u² = 0 und die Anbindung an M treten nur paarweise auf.
- **r70:** HC als Messung: ρ = ½(1 + b_S σ_z + b_C σ_x), C_HC = ½(1 + σ_x), nicht selektiv b ↦ (b_C, 0). **k395:** Runde = Drehung um α,
  HC nicht selektiv, Austausch mit frischem Band der Stärke x; b′ = (1 − x) cos 2α · b + x. Schleifen L0 (fest), L2 (x = (1 − b)/(1 + b),
  α = π/6), L3 (zusätzlich tan² α = x; Fixpunkt b = ½ mit Steigung 0). r23: reine HC-Iteration nach einem Schritt am Fixpunkt.
- **H247:** Kern läuft mit 3θ/2, Richtungen mit θ/2; Im-Baum bei δ = θ/2 = π/12 heißt Kern bei 45°. **H308:** Zählpostulat gegen ½ ln 3 im
  ganzen Register unentschieden (Δχ² = +0,43).
- Zurückgestellte Ideen I1 bis I7: I7 (Attraktor einer Dynamik) ist verwandt, aber für Ω_M formuliert; kein Auslöser trifft wörtlich.

## Suchrichtung (rückwärts) und was vorab auf Papier feststeht (nicht blind)
- **Zu Frage 1:** OP1 selbst (Grund für das Zählpostulat) braucht u² = 0 nicht. Nur die Alternativlesart β = ½ ln 3 braucht es, und zwar
  allein dafür, dass ein Verhältnis gleich einer Tiefe ist. Alle bisherigen Namen sind Kennzeichnungen derselben Klasse (nilpotent); innerhalb
  der Wandalgebra kann es keinen Grund geben, weil ihre Automorphismen jede der drei Klassen (Drehung, Schub, Null) in sich überführen. Ein
  Grund muss von außen kommen: eine Randbedingung, eine Messung oder eine nicht umkehrbare Dynamik.
- **Zu Frage 2 (Algebra):** Der HC ist ein Projektor e₊ = c + d·j. Aus e₊² = e₊ folgt c = d = ½: zwei gleiche Bereiche. Dann ist
  i e₊ = ½ i − ½ k, also Verdrehung und Spiegel mit gleichem Gewicht, K = 2. Für einen unscharfen HC E = p e₊ + q e₋ ist (iE)² = −pq.
  Die Zwei folgt also aus „Projektor“, sobald der Erzeuger nur in eine Richtung über den HC führt. Das ist die Algebra von H277 G5 (i);
  offen blieb dort, ob der Bestand die Regel so vorgibt.
- **Zu Frage 3 (Dynamik):** Auf der Zustandsscheibe ist der lineare Teil der Runde aus k395 mit HC-Stärke d (b_S ↦ (1 − d) b_S; d = 1 ist
  der Bestand) M = (1 − x)·diag(1 − d, 1)·Rot(2α). Er hat einen doppelten Eigenwert mit Jordan-Block (aperiodischer Grenzfall, dann wächst das
  Verhältnis der Komponenten linear mit der Zahl der Runden) genau bei sin 2α = d/(2 − d). Für d = 1 heißt das 2α = 90°: Der HC trifft den
  gedrehten Zustand mit Wahrscheinlichkeit ½ : ½. Im stetigen Grenzfall ist die Bedingung κ = 2ω (Dephasierungsrate = 2 × Drehrate), weil die
  Messung nur eine der zwei Komponenten dämpft. Das wäre der Kandidat des Autors als Dynamik. Es ist zugleich der Rand zwischen Schwingen und
  Einfrieren, also der Art nach derselbe Rand wie in H284/H286; neu wäre nur, wenn der Bestand die Lage auf dem Rand selbst festlegt.

## Was zu rechnen ist
- **Teil A (nicht blind, exakt):** die Algebra oben; dazu [j, n±] = ∓2 n±; (L_X C)² = 0 für alle J-ungeraden Einheiten und beide Projektoren
  (C = ½(1 + L(e)) bei Spiegel-e und C = ½(1 + J)) in allen Mustern mit zwei bis vier Wänden; Zerlegung von L_X C in gleiche Anteile.
- **Teil B (Formel nicht blind, Simulation als Kontrolle):** Runde mit Stärke d; Klassifikation nach der Diskriminante; Bedingung
  sin 2α = d/(2 − d); im Grenzfall Verhältnis linear in der Rundenzahl (20 Runden, Rest gegen 1 + nN); stetiger Grenzfall κ = 2ω.
- **Teil C (blind): Wo liegen die Schleifen des Bestands?** L0 (x = ⅓, α = π/6), L2, L3 wie in k395, erweitert nur um d ∈ {1; 0,9; 0,75; 0,5;
  0,25; 0,1}; Rückkopplung über b = b_C. Je Fall: Fixpunkt, 2×2-Jacobi-Matrix, Eigenwerte, Diskriminante, Jordan-Block ja/nein. Frage:
  Liegt eine selbstjustierende Schleife von sich aus (ohne Wahl von d oder α) im aperiodischen Grenzfall, und wandert sie bei d < 1 dorthin?
- **Teil D (Vorhersage auf Papier, volle Struktur blind): der Kopienwechsel als Drehung der Runde.** In 𝕊 mit S(θ) = exp(θG) und dem
  HC als nicht selektiver Messung zu vorab festen Projektoren (P_𝕆: erste Hälfte der Verdopplung, 8 : 8; P_C: Kern, 2 : 14; P_1: reelle Achse im
  Kern) die Runde ρ ↦ HC(S ρ Sᵀ) auf symmetrischen Matrizen: Bei welchen θ (Raster π/24) hat sie nicht triviale Jordan-Blöcke? Vorhersage:
  im Kern bei θ = π/6 + nπ/3 (Kernwinkel 45°, Im-Baum), in den Richtungsebenen bei θ = π/2 + nπ.
- **Teil E (Zahlen, blind):** Welche Unschärfe q/p des HC entspräche dem Fenster von m_W und dem Zählpostulat (Umrechnung aus H277), und
  welche Abweichung vom Grenzfall (in 2α bzw. d) ist das?
- **Teil F (Zuordnung):** Legt der Bestand fest, dass die Wand zu M diese Runde im Grenzfall ist (welches Dublett, welcher Winkel, welche
  Stärke), und gibt das ohne neue Zuordnung eine Zahl im Fenster?

## Kriterien (fest)
- **K1 (die Zwei):** Aus „HC ist Projektor“ folgt in allen geprüften Mustern das gleiche Gewicht von Verdrehung und Spiegel im einseitigen
  Anteil. Erfüllt bei Rest 0 ohne Ausnahme.
- **K2 (Dynamik, blind in Teil C):** Die Runde des Bestands hat den aperiodischen Grenzfall genau dort, wo der HC ½ : ½ teilt (Teil B),
  **und** mindestens eine Schleife des Bestands liegt von sich aus in diesem Grenzfall (Teil C: Jordan-Block am Fixpunkt für d = 1 und
  Diskriminante 0 auch für d < 1, oder Wandern dorthin).
- **K3 (Anbindung):** Der Bestand legt ohne neue Zuordnung fest, dass die Wand zu M diese Runde ist, und die Ablesung liegt im Fenster.
- **Urteil:** trägt = K1, K2, K3. Trägt teilweise = K1 und der erste Teil von K2. Widerlegt = K1 nicht erfüllt oder kein Grenzfall bei
  gleicher Teilung.

## Abgrenzung (damit es keine sechste Umbenennung wird)
„Aperiodischer Grenzfall“ ist für sich nur ein weiterer Name für nilpotent und wird im Ergebnis so geführt. Als Fortschritt zählt allein:
(a) dass die Zwei aus der Projektor-Eigenschaft folgt statt gesetzt zu sein (gegen H285: dort war das gleiche Gewicht Eingabe, hier Folge),
(b) falls Teil C zeigt, dass eine Schleife des Bestands den Grenzfall selbst einstellt. Trifft (b) nicht zu, ist die Setzung nur verschoben
(auf „der Erzeuger führt nur in eine Richtung über den HC“ bzw. „die Runde steht im Grenzfall“), und das wird so gesagt.

## Erwartung
K1 erfüllt. Teil B wie auf Papier. Teil C offen: Für d = 1 ist die Zeile von b_S null, L3 hat Steigung 0, also erwarte ich dort einen
nilpotenten Jacobi-Block; ob das für d < 1 bleibt, weiß ich nicht. K3 erwarte ich nicht erfüllt. Erwartetes Urteil: trägt teilweise.
Nichts wird an die Messung angepasst; Register bleibt beim Zählpostulat, OP1 offen.

## Werkzeuge
Python (numpy, scipy) als Hauptrechnung `k535_test_h311.py`; Wolfram Language exakt als Gegenprobe `k535b_gegenprobe.wl` (Algebra,
Diskriminante, Jacobi-Matrizen symbolisch). Qiskit für die Runde als Schaltung mit Messung (Kontrolle der Formel in Teil B, wie k395), falls
installierbar; sonst Dichtematrix in numpy mit Vermerk. HDL-Vergleich nicht einschlägig.
