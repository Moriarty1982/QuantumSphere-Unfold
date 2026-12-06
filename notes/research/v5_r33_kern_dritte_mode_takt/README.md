# v5-r33: Kern-Sonde als dritte OP5-Mode, Takt des Flusses und die Zeit-Einheit e₈ (Punkte 39–45, H512–H514)

Runde ohne eigene Rechnung. Festgehalten werden die Punkte 39 bis 45 der Erkundung „Frames im flachen Vier-Sektoren-Bild“ (06.12.2026; Ordner `notes/research/erkundung_flache_frames_sonden_2026_12_06/`, Punkte 39–41 #815 283c60b, Punkt 45 #819 296416a) und drei Tests mit Vorab-Notiz vor der Rechnung (H512 9f8d5e4, #816 474055a; H513 96d6527, #817 9294722; H514 a6bb783, #818 f774c1c). Register v5.9.0, v5.10.0 und v5.11.0 (v5-r28) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich). Rundentext: `rounds/v5_r33_round.tex` (Label `sec:v5-r33-core-third-mode-clock`, Teile v5-r33.1 bis v5-r33.7).

Ordner der Tests: Unterordner der Erkundung `kern_dritte_mode_h512/`, `kern_anteil_sonde_h513/`, `kern_e8_h514/` (je Vorab-, Ergebnis-Notiz, Skript mit Ausgabe, Wolfram-Gegenprobe mit Ausgabe). Maßgeblich ist je Ergebnis-Notiz die Tabelle „Ergebnis“ und die „Lesart“.

| Teil | Punkt / Test (Skript) | Inhalt | Urteil |
|---|---|---|---|
| r33.1 | Punkt 39 (`k_kern_verteilung.py`) | Anregung auf der Kern-Sonde e₀: unter G bleibt alles im Kern-Paar; volle Zeitmatrix T verteilt 47 % gleichmäßig auf alle 14 Sonden; kein eigenes Austauschteilchen nötig (Lesart); Klarstellung zu Punkt 22 (Nullmoden = Kern von L(z)) | Erkundung |
| r33.2 | Punkt 40 (`k_chronotron.py`) | „Chronotron“: exp(πG) = L(e₈) exakt (kleinster Schritt, bei dem der Fluss eine Vierteldrehung ist); 2 Takte −1, 4 Takte +1; keine Skala, kein Zwang zu diskreter Zeit | Erkundung (exakt) |
| r33.3 | Punkt 41 (`k_op5_kern_takt.py`) | J_i = τ_i f(t) ⇒ Zwei-Sonden-Start J ≡ 0 auch mit T (Berichtigung der Lesart aus 39); Kern übernimmt Anteil der τ = −1-Sonde ⇒ mit T J > 0 bis t = 60, aber H < 0 am Start; Takt kehrt J um, nur Doppeltakt passt | Erkundung, nicht blind |
| r33.4 | H512 (k743) | T/√15 (Quadrat −1) ersetzt σ_y, Kern-Sonde = dritte Mode: 1,14 % Treffer, Median t₀ 2,51 (Original 1,95); Kern-Kopplung verlängert nicht (entkoppelt 2,90) | trägt teilweise |
| r33.5 | H513 (k744) | Kern übernimmt Anteil einer Sonde: Kopplung nötig (70 gegen 0), aber 0,36 % und t₀ 1,92 < 1,947; nachträglich e₈ 2,41 | widerlegt |
| r33.6 | H514 (k745) | e₈ als übernehmende Kern-Sonde stabil: 0,62 %, Median t₀ 2,40 (e₀ 1,91), Kopplung nötig; Erklärung über τ-Muster der e₈-Zeile trägt nicht (getauscht 3,81); L₈ T L₈⁻¹ ≠ ±T | trägt teilweise |
| r33.7 | Punkt 45 (`k_e8_zerlegung.py`) | ohne Kopplung e₀–e₈ beide fast gleich (2,08/2,12); gleichförmig koppelnde Kern-Sonde bremst, τ-Muster verlängert; Kopplung an untere Hälfte nötig; Varianten keine Vierteldrehung | Erkundung, nicht blind |

Kern:
- Die Zeitmatrix aus linken Kanten hat die Form der gesetzten OP5-Kopplung σ_y und kann sie ersetzen; die Kern-Sonde spielt die dritte Mode (H512). Gesetzt bleiben Skala von T gegen C, Anfangsdaten, Zuordnung.
- Der Zwei-Sonden-Ausschluss bleibt: eine Verteilung vom Kern hebt ihn nicht auf (Punkt 41). Übernimmt der Kern einen Anteil, ist seine Kopplung nötig (H513); mit der Zeit-Einheit e₈ läuft J länger als im Original (H514), der Grund liegt vor allem in der Kopplung e₀–e₈ und den Mustern der Kern-Zeilen (Punkt 45, Lesart).
- Der Takt des Flusses ist exakt die Multiplikation mit e₈; mit OP5 nur als Doppeltakt verträglich, ohne Skala.
- Offen vermerkt: Wolfram-Ausgaben von Hand übertragen (Warnung Symbol::undefined2 harmlos); Anteile und Mediane aus Zufallsziehungen; Punkte 39–41 und 45 ohne Vorab-Notiz.

Guards unverändert; OP1–OP5, C5, C6/T2 offen (OP5 nicht geschlossen, Expansion bis t → ∞ ausgeschlossen, kein Wert für Λ). Register v5.11.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt. Nächste Runde: v5-r34.
