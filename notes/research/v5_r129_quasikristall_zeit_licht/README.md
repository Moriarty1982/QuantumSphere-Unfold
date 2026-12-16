# v5-r129: Quasikristall aus Zeit und Licht – die Naht-Kreuzungen der Lichtlinie (H619)

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 11.12.2026 (Strang Z2 / Wandkette): H619 (k892, Vorab-Notiz Commit dac52812 vor der Rechnung; ursprünglich als H578/k851 festgeschrieben und nach dem Merge auf H619/k892 umnummeriert, weil H578/k851 auf main anderweitig belegt waren – v5-r90). Register v5.9.0 bis v5.14.0 (v5-r113) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen; `Seed_Liste.md` von dieser Runde nicht geändert). Rundentext: Label `sec:v5-r129-quasikristall-light-time`, Teil v5-r129.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r128. Der Rundentext wurde nicht mit LaTeX gebaut; geprüft wurden Klammer- und Umgebungs-Balance, Label-Eindeutigkeit, Existenz der referenzierten Labels.

Ordner (unter `notes/research/`): `quasikristall_lichtlinie_h619/` (H619, k892, k892b, k892c).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r129.1 | H619 (k892, Strang Z2, OP1 offen) | Trägt die Folge der Naht-Kreuzungen der Lichtlinie auf der Spirale der Kette (Windung = Zeitschritt H573, Lichtlinie lichtartig H555a) eine quasiperiodische Ordnung? (a) c = arccos(−7/11)/2π irrational (Niven), Rotation nie periodisch; (b) Dreier-Satz: N = 10 000 Punkte {z·c} mit genau 3 Lücken (1,517·10⁻⁵ ×9269, 1,175·10⁻³ ×686, 1,190·10⁻³ ×45), Naht-Rückkehr-Abstände = CF-Nenner {25, 114} bzw. {731}; (c) Selbstähnlichkeit (größte = Summe der kleineren, kleinste = |731c − 263|), niedrige Diskrepanz D_N = 0,001 | **trägt** (a, b nicht blind; c blind) |

Kern:
- **Hergeleitet (exakt/numerisch, zwei Arithmetiken):** Irrationalität von c, die drei Lücken und Häufigkeiten, Selbstähnlichkeit, niedrige Diskrepanz, Rückkehr-Abstände als CF-Nenner. Hauptrechnung 10 PASS, 0 FAIL; Decimal-Gegenprobe identisch; Wolfram-Skript (k892b_gegenprobe.wl) für den Cloud-Container, lokal nicht gelaufen.
- **Gesetzt (bleibt gesetzt):** cos τ₀ = −7/11 (Nahtwinkel), Windung = Zeitschritt (H573), Lichtlinie = Niveaulinie von θ (H555), Naht-Dicke ε = 10⁻⁶ (Sweep als Kontrolle). Restannahmen der Wandkette unverändert, nicht berührt.
- **Lesart:** Quasikristall aus Zeit (Windung) und Licht (Lichtlinie) ist kinematisch vom irrationalen Nahtwinkel getragen – diskrete quasiperiodische Ordnung ohne Periodizität. Kein Kristall im engen Sinn (keine geschlossene Lichtlinie, H555), keine Dynamik erzwungen (W1–W8 offen).
- **Rückwärts bestimmt:** nichts. **Nachträglich:** Umnummerierung H578/k851 → H619/k892 (Kollision auf main).
- **Mögliche Folgetests (Entscheidung des Autors):** H576 (42 Klammerungen Grad 6) und die Klammerregeln von Gazeau–Sliżewska (arXiv:2610.26975, Vorwissen PR #947) als eigener Test.
- **Benannte Grenzen:** nur 1-dim. Rotation (Kreis), N = 10 000, ε = 10⁻⁶; volle Lichtlinie auf dem Schlauch nicht abgetastet.
- Frame: frame-unabhängige Rotation auf dem Kreis; kein Vergleich von Größen verschiedener Frames.

Werkzeuge: Python/mpmath Hauptrechnung, Python/decimal unabhängige Gegenprobe, Wolfram vorbereitet; Qiskit nicht einschlägig, kein HDL/MMA-Vergleich. Modell: Vorab, Skripte, Notizen lokal Vibe Code (mistral-large-4-0); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.14.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel nicht nachgezogen. Nächste Runde: v5-r130; nächste freie Nummern voraussichtlich H620, k893 (vor Vergabe gegen main und offene Zweige prüfen).
