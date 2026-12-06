# v5-r34: Richtung der Kern-Kern-Kopplung, Idee I3 im OP5-Lauf und der de-Sitter-Augenblick (H515, H516, Punkte 46–48)

Runde ohne eigene Rechnung. Festgehalten werden zwei Tests mit Vorab-Notiz vor der Rechnung (H515 e92094a, #822 00b0825; H516 6dc5ea3, #823 bc203a1) und Punkt 48 der Erkundung „Frames im flachen Vier-Sektoren-Bild“ (#824 8622520; Punkte 46 und 47 sind die Einträge zu H515 und H516 in `Aufbau_Erkundung.md`). Register v5.9.0, v5.10.0 und v5.11.0 (v5-r28) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich). Rundentext: `rounds/v5_r34_round.tex` (Label `sec:v5-r34-core-coupling-i3-desitter`, Teile v5-r34.1 bis v5-r34.3).

Ordner der Tests: Unterordner der Erkundung `notes/research/erkundung_flache_frames_sonden_2026_12_06/kern_kopplung_h515/` und `i3_staub_spannung_h516/` (je Vorab-, Ergebnis-Notiz, Skript mit Ausgabe, Wolfram-Gegenprobe mit Ausgabe); Punkt 48: `k_desitter.py`, `k_desitter_b.wl` mit Ausgaben im Ordner der Erkundung.

| Teil | Punkt / Test (Skript) | Inhalt | Urteil |
|---|---|---|---|
| r34.1 | H515 / Punkt 46 (k746) | Richtung von T[e₀,e₈] umgedreht (λ = −1) ⇒ Rollen getauscht (e₀ 3,81, e₈ 2,01) = T_S aus H514, exakt P S(−1) P = T_S; gleiche Muster der Kern-Zeilen ⇒ Richtung allein trennt kaum (D −0,10/−0,15); λ = 3/2 hält e₈ meist bis t = 8 positiv | widerlegt (1 von 3 Kriterien) |
| r34.2 | H516 / Punkt 47 (k747) | Idee I3 (Staub → Spannung) im OP5-Lauf: w_eff aus a³ = J/t startet als Spannung (93,7 % der Treffer w < −1, Median −27), läuft zu steif; nie Staub → Spannung (K1 2/411, K2 0/411); Original hat bei t = ½ exakt w = −1 (H = 2/3, Ḣ = 0) | widerlegt |
| r34.3 | Punkt 48 (`k_desitter.py`) | de-Sitter-Augenblick: Rand w = −1 ist bei t₀ = ½ die Kurve tan 2χ = 2 sin φ / cos² φ; Original liegt darauf durch die Wahl der Notiz; bei anderem t₀ mit denselben Spalten 3Ḣ = −(2t₀−1)(10t₀²+5t₀+2)/t₀³; in der Familie 92,5 % der beschleunigten Daten Phantom | Erkundung, nicht blind |

Kern:
- Die Richtung der Kern-Kern-Kopplung allein vertauscht nur die Rollen von e₀ und e₈ (Spiegelung P); sie erklärt den längeren Lauf von e₈ nicht (H515).
- Idee I3 scheitert im OP5-Lauf zum dritten Mal: der Lauf beginnt als Spannung und wird steifer, nie Staub → Spannung (H516); Eintrag in `Zurueckgestellte_Ideen.md` ergänzt.
- Der exakte de-Sitter-Augenblick des Originals ist kein Zwang: er liegt auf einer Kurve vom Maß null, auf die die Anfangsdaten der Notiz zufällig fallen (Punkt 48).
- Offen vermerkt: Anteile und Mediane aus Zufallsziehungen (Saat 512/514); Fensterrand t = 8 in H515; Punkt 48 ohne Vorab-Notiz.

Guards unverändert; OP1–OP5, C5, C6/T2 offen (OP5 nicht geschlossen, Expansion bis t → ∞ ausgeschlossen, kein Wert für Λ). Register v5.11.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt. Nächste Runde: v5-r35.
