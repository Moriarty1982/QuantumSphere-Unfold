# Vorab H448 · Geht das H264-Vorzeichen im Re-Sektor wie in H293 in Lage und σ auf?

Datum 04.12.2026/05.12.2026, vor der Rechnung. Auftrag: Marc, Karte „H264-Vorzeichen gegen H293 (H448)“ nach H447.
Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H448, k678 (gegen `origin/main` und alle Zweige geprüft).

## Vorwissen geprüft
- H447 (`reihenfolge_re_stroeme_h447/`, k677): Klasse j = Zuordnung Kopie ↔ Kante (j = 0 aus H263). Umkehr der Re-Reihenfolge = K ∘ (G → −G) ∘ (j → −j).
  Unter S6, Ebene S, H263, H264 (g-Folge) genau (S, κ = 1, +G, g, j = 0) mit s_b = +1. B2 = H264-Vorzeichen im Re-Sektor (Orientierung relativ zur Ebene).
  Ohne g-Folge exakter Partner (S, 1, +G, g⁻¹, j = 2), kein Z01-Treffer. Umkehr der Reihenfolge im Kommutator = Vorzeichen des Stroms (H437 T4a).
- H446 (`strom_gerade_sa_h446/`, k676): Re-Sektor erfüllt die Prüfgleichung nur an der Stromebene und nur auf einer Fano-Geraden (Lage ℓ = −1);
  K-Relation dort mit q = +1 für +G, q = −1 für −G (Rest ~1e-16); Feldebene nie lösbar (|cos 6δ_ν|). Re auf Gerade bei +π/12: σ = −1.
- H293 (`lage_generationen_h293/`): Für den Im-Sektor σ · sign(δ) · ε · ℓ = +1; die Wahl j_ab ↔ ±[u_a, u_b] (H264-Vorzeichen) ist dort keine freie Wahl,
  sondern wird von der Prüfgleichung mit λ > 0 festgelegt, sobald Lage, sign(δ) und ε feststehen.
- H295 (`lage_vertraeglich_h295/`): unter S8 ε fest, σ = ℓ; K_aK_b = ℓ · exp(6δ · 2G) K_c für die Ströme.
- H269 (`eine_drehung_h269/`): Prüfgleichung als Kriterium; S4 (Lage (N) ⇔ SÂ) beruht auf ihr (H293/H295).
- Seed-Liste: B2, S4, S6, S8, Z5.

## Hypothese
Das H264-Vorzeichen im Re-Sektor ist keine eigene Wahl: Die Prüfgleichung an der Stromebene (dieselbe, auf der S4 beruht) mit λ > 0, zusammen mit
ℓ_Re = −1 (H446), sign(δ_ν) aus S6 (+G) und ε aus S8, legt σ_Re fest. Weil die Umkehr der Reihenfolge das Vorzeichen der Ströme dreht, legt σ_Re die
Reihenfolge fest. Vermutung: Es ergibt sich g (also die H447-Konfiguration mit s_b = +1).

## Tests
- **T1 Vorzeichen-Regel im Re-Sektor.** Für Re-Ströme auf einer Fano-Geraden (alle 7 Geraden, beide Orientierungen, alle Vorzeichenmuster der Richtungen),
  Reihenfolge g/g⁻¹, s_Re = ±1, j = 0, 1, 2, bei δ_ν = π/6 und auf dem x-Raster: λ und σ der Prüfgleichung an der Stromebene (Form wie H293/H295,
  übertragen auf die Stromebene; die Form genau angeben). Gilt eine Regel σ_Re · sign(δ_ν) · ε · ℓ_Re = const? Welche Konstante?
- **T2 Wird die Reihenfolge erzwungen?** Unter S6 (+G), S8 und λ > 0: Welche Reihenfolge bleibt (g, g⁻¹, beide, keine)? Hängt es von der Geraden,
  der Orientierung der Richtungen oder j ab?
- **T3 Gesamtergebnis.** Mit der erzwungenen Reihenfolge (falls eine) und H263 (j = 0): Lage a(φ), da/dx, s_b (exakt und Toleranz 0,01) wie k677.
- **T4 Konsistenz mit dem Im-Sektor.** Gleiche Regel (Konstante) in beiden Sektoren? Ist ε in beiden Sektoren dasselbe (S8), oder braucht der Re-Sektor
  eine gemischte Paarung im Sinn von H295 Befund 1?
- **T5 Fallen.** (a) Normierung: λ > 0 gegen |λ| (bei λ = 0 keine Aussage, H446 T1). (b) Feldebene statt Stromebene (Erwartung: nicht lösbar, nicht blind).
  (c) ℓ_Re = +1 als Kontrolle (Re auf Richtungen ohne Gerade). (d) Robustheit über die 1344 (N)-Fälle des Im-Sektors.
- Wolfram-Gegenprobe von T1 (λ, σ symbolisch in δ) und T3 (Lage).

## Kriterium
- **trägt:** T1 Regel mit fester Konstante, T2 genau eine Reihenfolge, und zwar unabhängig von Gerade, Orientierung und j; T3 gibt Z01 mit genau einem s_b;
  T4 dieselbe Regel und dasselbe ε wie im Im-Sektor. Dann folgt B2 aus S6, S8, H263 und der Prüfgleichung, auf der S4 schon beruht (keine neue Setzung):
  **Bits 2 → 1**. s_b rückwärts aus den Winkeln bestimmt; das Vorzeichen von δ_CP ist Folgerung, nicht blind gegenüber den Daten. Ob die Prüfgleichung
  im Re-Sektor als vorhandene Setzung zählt, wird in der Ergebnis-Notiz offen ausgewiesen.
- **trägt teilweise:** T2 erzwingt eine Reihenfolge, aber nur mit einer zusätzlichen Wahl (Gerade, Orientierung, ε im Re-Sektor oder andere Konstante als im
  Im-Sektor), oder die erzwungene Reihenfolge gibt in T3 nur mit weiterer Wahl Z01.
- **widerlegt:** λ > 0 lässt beide Reihenfolgen zu (σ_Re frei) oder keine, oder die erzwungene Reihenfolge gibt s_b = −1 bzw. keinen Z01-Treffer.

## Welcher Eintrag könnte sinken
B2 (Bits 2 → 1), nur beim Urteil „trägt“.

## Was nicht blind ist
T5(b). Dass Gerade und g-Folge in H446 T5(a) σ = −1 bei +π/12 gaben, ist bekannt; ob λ > 0 an der Stromebene bei δ_ν die Reihenfolge wählt, ist blind.

## Werkzeuge
Python `k678_h264_vorzeichen_re_h448.py` → `k678_out.txt` (baut auf k677/k676/k512/k510 auf); Wolfram `k678b_gegenprobe.wl` → `k678b_out.txt`.
Qiskit und HDL-Vergleich nicht einschlägig.
