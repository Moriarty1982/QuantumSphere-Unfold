# Vorab H472 · Zwei Gewichte: liest M mit w = 0 und der Kern mit w = 1, und ordnet ein Tausch w ↦ 2 − w das?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k702 (Python/sympy, numpy), Gegenprobe k702b (Wolfram). Ordner
`zwei_gewichte_h472/`. Modell: Opus. Auftrag des Autors: Karte nach H471, 15:43 MEZ „Zwei Gewichte prüfen (H472)“.

## Ausgangslage (H471)
Fläche² = (j+½)² − ((1−w)/2)² mit Gewicht w der Kern-Moden (Exponentenpaar k + w, −(k+2−w)). Casimir ⇔ w ∈ {0, 2}, glatt ⇔ w = 1.
m_W verlangt in M w ∈ {0, 2}. Koide (Zuordnung aus H471 C: Nenner = Spin-½-Anteil p, Zähler = Ganzes) gibt ⅔ nur mit p = ½, also w = 1.
Frage: Sind das zwei Gewichte zweier Frames, die eine Bestandsoperation w ↦ 2 − w ordnet?

## Vorwissen geprüft
H471 (`ko_kontra_versatz_h471/`), H371 (Tiefen-sl(2): D = j/2 Spiegel, P + K = −i Verdrehung, P Null), H380 (`kern_hc_halb_h380/`: K = ⅔ ⇔
Kern fair unter der Zeitumkehr C; erzwingen kann das nur eine zweite Zeitumkehr 45° gegen C, X_T bzw. (T1) aus H322), H385/H386/H389 (J_B auf dem
Kern = i·z̄, Fixstrahl 45°), H317 (t = it, Tausch Drehung ↔ Schub), r70 (Höhenlinie: M bei β_sym, T bei 1/β_sym, P bei 1).

## Teile
- **A (exakt):** Die Tiefen-Spiegelung D ↦ −D bildet das Paar vom Gewicht w auf das Paar vom Gewicht 2 − w ab; Fläche hängt nur von |1 − w| ab;
  einziger Fixpunkt w = 1. Folge für S1: M und T lesen bei jedem w dieselbe Fläche.
- **B (Bestand):** Welche Operation realisiert D ↦ −D? (B1) Der Frame-Tausch J_B (S1) und jede lineare Abbildung auf 𝕊: erhält den Euler-Grad,
  also w (Erwartung: kann w nicht tauschen; Probe an w₀^k und J_B·w₀^k). (B2) Weyl-Element der Tiefen-sl(2) aus H371: Konjugation mit der
  Verdrehungseinheit i (2×2-Darstellung) gibt D ↦ −D, P ↔ −K (Rest 0). (B3) Ist die Konjugation mit i auf dem Kern die Zeitumkehr C aus H380 oder eine
  andere Involution? (Abgleich an den 2×2-Matrizen und der Kern-Spiegelung diag(1, −1)).
- **C (Zuordnung):** p(w) = Anteil des Spin-½-Terms der Zählung mit Gewicht w (Zählregel gelöst je w). K(w_N, w_D) = (1 + (1 − p(w_N))/p(w_D))/3.
  (C1) Scan w ∈ [−1, 3]: Wertebereich von p; Lösungen von K(w_N, w_D) = ⅔. (C2) gibt es eine Lösung mit w_N ∈ {0, 2} (M mit Casimir im Zähler)?
  (C3) Kontrolle K(1, 1) = ⅔, K(0, 0) = 0,6070 (H471).
- **D (Spin 0):** Das Spin-0-Element der Familie g₀ = (1−w)/2 + ½J ist genau für w = 0 der Kernprojektor C = (1+J)/2 (idempotent, lichtartig), für
  w = 2 das Negative des Gegenprojektors, für w = 1 nicht idempotent. Prüfen (exakt) und einordnen: „Casimir ⇔ der Spin-0-Anteil ist der
  Kernprojektor“ (Fläche 0, kein Durchstoßpunkt) — Herleitung oder Umbenennung?

## Kriterien
- K1 (A) exakt.
- K2: Eine Bestandsoperation realisiert w ↦ 2 − w (B2) und ist eine Symmetrie, unter der der Kern fest sein muss, ohne Z2 vorauszusetzen.
- K3: Es gibt (w_N, w_D) mit w_N ∈ {0, 2} und K = ⅔ (Schranke 10⁻⁶) — „zwei Frames in einem Bruch“ mit Casimir im Zähler.
- K4: Das Gewicht von M (w = 0) folgt aus einer Bestandsaussage (z. B. Spin-0-Anteil = Kernprojektor C aus H288) ohne neue Lesart.
## Urteilsregel
- trägt: K1–K4 ⇒ C2 (in S2) und Z2 hängen an einem Eintrag; Vorschlag an den Autor, einen davon zu streichen.
- trägt teilweise: K1 und B2 erfüllt, aber K2 nur mit Z2 (Kern fest ⇔ 45°) oder K4 nur als Lesart; die Zuordnung „M w = 0, Kern w = 1“ ist dann
  verträglich, aber nicht hergeleitet.
- widerlegt: K3 verletzt und keine Bestandsoperation realisiert w ↦ 2 − w; oder die beiden Gewichte widersprechen sich in einem Objekt.
Erwartung (offen gesagt): B1 nein (linear), B2 ja (Standard), K3 nein (p ≥ ½ für |1−w| ≤ 1 vermutet), K2 nur mit Z2. Nicht blind sind A, B1, B2.
Seed-Einträge: S2 (C2), Z2. Zahl sinkt nur bei „trägt“.
