# Vorab-Notiz H302 (k519): Hat der Zahlentreffer m_H = √γ_L · m_Z einen Grund, und übersteht er die Schleifen?

Stand 30.11.2026, vor der Rechnung. Anlass: Entscheidung des Autors zur Weggabel aus H301 (30.11.2026, 08:19 UTC): „C dann B“, also zuerst
den Zahlentreffer verfolgen, danach die Hopf-Lücke als Massenterm (H303). Bezug: OP1; H301 (Mechanismus G, Urrelation R1), H82, k303.
Nummern H302 und k519 gegen `main` und alle offenen Zweige geprüft: frei.

**Überwiegend nicht blind.** Der Treffer selbst ist nachträglich (H301). Für Teil B habe ich vor dem Aufschreiben mit gerundeten Zahlen
überschlagen: am Maßstab m_Z etwa 120 GeV, am Maßstab m_t etwa 126 GeV, exakt bei etwa 160 GeV. Die Kriterien sind trotzdem vor der Rechnung
festgelegt; blind ist nur die Zufallskontrolle B3.

## Frage
In H301 gab die Gewichts-Abbildung aus H82 (Kinetik K, Potential P, K/P = 1/γ_L) zusammen mit der gesetzten Urrelation m_H⁰ = m_Z den Wert
m_H = √γ_L · m_Z = 124,52 GeV (gemessen 125,20 ± 0,11). In Kopplungen: λ⁰ = (g⁰² + g′⁰²)/8 im Ruhesystem, also λ = γ_L (g² + g′²)/8 für uns.
1. Gibt es im Bestand eine Struktur, die λ⁰ = (g⁰² + g′⁰²)/8 erzwingt?
2. An welchem Renormierungsmaßstab gilt λ = γ_L (g² + g′²)/8 mit den gemessenen Kopplungen, und welche Polmasse folgt an einem vorab
   festgelegten Maßstab?

## Vorwissen geprüft
- **H301** (`higgs_ablesung_h301/`): Treffer −0,54 %, nicht blind, Zufallsniveau (E1 = 0,18; E2: 83 % der β′ haben einen Treffer im Katalog).
- **H82:** K/P = 1/γ_L aus der zweiten Lesart; λ ∝ P/K², g² ∝ 1/K, v² ∝ K, m_W und m_Z unverändert. Daraus λ/(g² + g′²) = γ_L · λ⁰/(g⁰² + g′⁰²).
- **k295, k297, H129, H132, H133, k303, H135** (`feldgleichung/`): Das eigene Higgs-Bild des Bestands ist skalenfrei. Die HC-Bedingung als
  Potential V = η(B − μ²A)² hat eine flache Richtung; die Masse entsteht erst durch die Schleife (Gildener–Weinberg), und sie hängt an der
  freien Kopplung κ: 16κ² = 8π² m_h²/v² − (3/8)g⁴ − (3/16)(g² + g′²)² + 3y_t⁴. Eine Quartik (g² + g′²)/8 auf Baumniveau kommt dort nicht vor.
- **W2** (r82): μ und λ sind Eingaben.
- `op3_action_balance_search_2026_11_14`: „kein D-Term“ in der Familien-U(3)-Eichung. Sonst keine Fundstelle zu D-Term oder Quartik aus der
  Eichkopplung (Suche in `notes/`, `wiki/`).
- Literatur: λ = (g² + g′²)/8 ist die Quartik aus den D-Termen einer supersymmetrischen Eichtheorie (dort m_h ≤ m_Z auf Baumniveau; aus
  Vorwissen). Kopplungen im MS-bar-Schema bei μ = M_t aus Buttazzo et al., arXiv:1307.3536, Gl. (55), (57) bis (60) (heute nachgeschlagen):
  λ = 0,12604 + 0,00206 (M_h − 125,15) − 0,00004 (M_t − 173,34) ± 0,00030; y_t = 0,93690 + 0,00556 (M_t − 173,34) − 0,00042 (α_s − 0,1184)/0,0007;
  g₂ = 0,64779 + 0,00004 (M_t − 173,34) + 0,00011 (M_W − 80,384)/0,014; g_Y = 0,35830 + 0,00011 (M_t − 173,34) − 0,00020 (M_W − 80,384)/0,014;
  g₃ = 1,1666 + 0,00314 (α_s − 0,1184)/0,0007 − 0,00046 (M_t − 173,34).

## Werkzeugwahl
Python (sympy für die Identitäten, scipy für die Renormierungsgruppe), Gegenprobe Wolfram Language (NDSolve, eigene Umsetzung). Qiskit
nicht eingesetzt (keine Schaltung). Kein RUN_TAPE betroffen.

## Aufbau
Eingaben: γ_L aus der Zählgleichung; M_Z = 91,1880, M_W = 80,3692, M_h = 125,20 ± 0,11, M_t = 172,57 ± 0,29, α_s(M_Z) = 0,1180, v = 246,2196.

### Teil A: Grund für die Urrelation (nicht blind in der Erwartung)
- **A1 (exakt):** Die Quartik aus dem Quadrat der Eichladungen, V = ½ Σ_a (g Φ†T^aΦ)² + ½ (g′ Y Φ†Φ)² mit Y = ½, ist genau (g² + g′²)/8 · |Φ|⁴.
  Die Urrelation heißt also: Das Potential im Ruhesystem ist das Quadrat der Ladungsdichten, sonst nichts.
- **A2 (Kandidaten des Bestands, je eine Rechnung):** (a) skalenfreies HC-Potential V = η(B − μ²A)²: Quartik längs der flachen Richtung;
  (b) Modell K aus H301 mit geeichter Phase: A₀ ausintegrieren, mit und ohne neutralisierende Ladung n₀; (c) Gewichts-Abbildung selbst:
  erzeugt sie aus λ⁰ = 0 eine Quartik? (d) W2: freie Eingabe (keine Rechnung).
- **A3:** Welches λ⁰/(g⁰² + g′⁰²) verlangen die Messwerte an den Maßstäben der Liste unten (statt ⅛ = 0,125)?

### Teil B: Schleifen
Ein-Schleifen-Renormierungsgruppe für (g_Y, g₂, g₃, y_t, λ) ab μ = M_t mit den NNLO-Startwerten oben; als Fehlermaß derselbe Lauf mit den
führenden Zwei-Schleifen-Termen in β_λ (30y_t⁶ − 32g₃²y_t⁴ − 3λy_t⁴ − 144λ²y_t² − 312λ³ + 80λg₃²y_t²).
- **B1:** Maßstab μ₀, an dem λ(μ₀) = γ_L (g₂² + g_Y²)(μ₀)/8 mit dem gemessenen M_h gilt.
- **B2:** Vorhergesagte Polmasse M_h, wenn die Relation am Maßstab μ* gilt, für μ* ∈ {M_Z, M_W, M_h, M_t, v}.
  **Vorab festgelegter Hauptmaßstab: μ* = M_Z** (die Masse, die in der Urrelation steht). M_t ist der Maßstab der Startwerte und wird als
  zweiter berichtet.
- **B3 (blind):** Für 20 000 Werte β′ gleichverteilt in [0,30; 0,80] (Startwert 302): Anteil, für den μ₀ in [M_W; v] liegt, also irgendein
  Maßstab der elektroschwachen Skala passt.

## Hypothesen und Kriterien
- **H302a (Grund):** erfüllt, wenn eine Struktur des Bestands (A2 a bis d) den Wert λ⁰/(g⁰² + g′⁰²) = ⅛ exakt und ohne Wahl liefert.
  Erwartung vorab: nicht erfüllt.
- **H302b (Schleifen):** erfüllt, wenn die Vorhersage am Hauptmaßstab M_Z innerhalb ±0,6 GeV von 125,20 GeV liegt (Messfehler 0,11, Theorie
  0,3 aus dem Startwert von λ, Rest für den Ein-Schleifen-Lauf und M_t). Erwartung vorab (Überschlag): nicht erfüllt.
- **Kontrollen:** A1 symbolischer Rest 0; Lauf vorwärts und zurück reproduziert die Startwerte auf 10⁻⁹; Python und Wolfram stimmen in μ₀ auf
  0,1 GeV und in den Polmassen auf 0,02 GeV überein.

## Folge, vorab festgelegt
- Beide erfüllt: **trägt**; dann wäre R1 mit G ein Kandidat für eine Registerzeile in einer späteren Version (Entscheidung des Autors).
- Genau eines: **trägt teilweise**.
- Keines: **widerlegt**; der Treffer bleibt ein Zahlentreffer auf Zufallsniveau und wird nicht weiter geführt. Passt die Relation nur an
  einem nachträglich gefundenen Maßstab, zählt das nicht.
- Register unverändert, OP1 bis OP5 offen, kein Guard berührt.

## Bilanz der Setzungen vor der Rechnung
| Größe | Status |
|---|---|
| K/P = 1/γ_L | hergeleitet in H82 unter der zweiten Lesart |
| Urrelation λ⁰ = (g⁰² + g′⁰²)/8 | gesetzt (H301), hier auf einen Grund geprüft |
| Maßstab, an dem die Relation gilt | neu und nötig: Die Gewichts-Abbildung ist klassisch und nennt keinen Maßstab. Hauptmaßstab M_Z gesetzt vor der Rechnung |
| β_sym | Zählpostulat |
