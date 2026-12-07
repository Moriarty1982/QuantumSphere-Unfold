# v5-r36: Kopplungsfenster der Kern-Sonde und Nullteiler-Kreise (Punkte 49–53, H517)

Runde ohne eigene Rechnung. Festgehalten werden vier Erkundungen der Erkundung „Frames im flachen Vier-Sektoren-Bild“ (Punkt 49 #826 04f033a, Punkt 50 #827 9432656, Punkt 52 #829 b33ab5b, Punkt 53 #830 e1565d7) und ein Test mit Vorab-Notiz vor der Rechnung (H517 6464edb, #828 0dccf86; Punkt 51 ist sein Eintrag in `Aufbau_Erkundung.md`). Register v5.9.0, v5.10.0 und v5.11.0 (v5-r28) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich). Rundentext: `rounds/v5_r36_round.tex` (Label `sec:v5-r36-lambda-window-zero-divisor-cycles`, Teile v5-r36.1 bis v5-r36.5).

Ordner: `notes/research/erkundung_flache_frames_sonden_2026_12_06/` (Skripte `k_lambda`, `k_schwebung`, `k_schwebung_c`, `k_gemischt`, `k_zweiindex` mit Wolfram-Gegenproben und Ausgaben); H517 im Unterordner `nullteiler_drehung_h517/` (Vorab-, Ergebnis-Notiz, k748 mit Ausgabe, Wolfram-Gegenprobe k748b, Nachtrag k748c).

| Teil | Punkt / Test | Inhalt | Urteil |
|---|---|---|---|
| r36.1 | Punkt 49 (`k_lambda`) | Spektrum von S(λ)/√15 exakt: ω±² = (29+λ²±√((λ−1)²(λ²+2λ+57)))/30, nur λ = 1 Vierteldrehung; λ = 3/2 unterer Rand eines Fensters 1,5–1,7 (Median t₀ ≈ 10), kein Lauf bis t = 20 positiv | Erkundung, nicht blind |
| r36.2 | Punkt 50 (`k_schwebung`) | ω₊ − ω₋ = \|λ−1\|/√15 exakt; Nullstellen von J auf Minima der schnellen Schwingung (≈ π), langsame Schwebung nicht Ursache; Verhältnis schnelle Amplitude/Mittel 1,87 (λ = 1) gegen 0,97 (λ = 1,5) | Erkundung |
| r36.3 | H517 / Punkt 51 (k748) | Assessor-Graph bipartit, keine Dreier-Umläufe; 210 Vierer-Kreise, 84 bringen die Startsonde zurück, keiner die ganze Bahn (Muster +,−,+,− auf 168; −1 überall auf 42) | widerlegt (K1 allein) |
| r36.4 | Punkt 52 (`k_gemischt`) | gemischte Kanten: eine Kante anders ⇒ alle 42 Zwei-Index-Kreise ganze Bahn (basisunabhängig); die 18 LRLR-Kreise aus H517 hängen an Basis-Vorzeichen (18–26); H517 gilt in jeder Konvention | Erkundung |
| r36.5 | Punkt 53 (`k_zweiindex`) | 42 Zwei-Index-Kreise = Nebenklassen p ⊕ V, 21 Untergruppen V ↔ 21 Box-Kite-Paare; ein Seitenwechsel ⇒ −1 genau auf {x, x⊕k} ⊆ V, +1 auf 14; basisunabhängig | Erkundung (exakt) |

Kern:
- Die Kopplungsstärke λ = 3/2 ist kein Sonderwert; das Fenster 1,5–1,7 kommt von der schnellen Schwingung von J, nicht von der langsamen Schwebung; ein λ dort wäre angepasst und kostet die Vierteldrehung (Punkte 49, 50).
- Nullteiler tragen Drehungen mit Austritt = Eintritt nur als Vierer-Umläufe zwischen unterer und oberer Hälfte, mit linken Kanten nie die ganze Bahn (H517).
- Mit einem einzelnen Seitenwechsel kehrt auf den 42 Zwei-Index-Kreisen alles zurück außer genau einem Richtungspaar aus der Untergruppe des Kreises; liegt der Wechsel am Start, ist eines davon die Zeit e₀ (Punkte 52, 53; Lesart nicht geprüft).
- Offen vermerkt: Anteile und Mediane aus Zufallsziehungen (Saat 514, 52); Punkte 49, 50, 52, 53 ohne Vorab-Notiz; Skript-Urteil von H517 („teilweise“) nach Wortlaut berichtigt (leere Menge bei Länge 3).

Guards unverändert; OP1–OP5, C5, C6/T2 offen (OP5 nicht geschlossen, Expansion bis t → ∞ ausgeschlossen, kein Wert für Λ). Register v5.11.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt. Nächste Runde: v5-r37.
