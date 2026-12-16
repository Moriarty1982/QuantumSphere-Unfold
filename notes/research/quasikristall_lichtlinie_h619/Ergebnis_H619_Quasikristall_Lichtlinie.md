# Ergebnis H619 (k892): Quasikristall aus Zeit und Licht – die Naht-Kreuzungen der Lichtlinie tragen eine quasiperiodische Ordnung

**11.12.2026. Vorab-Notiz `Vorab_H619_Quasikristall_Lichtlinie.md` (Commit dac52812, vor der Rechnung, unverändert). Hauptrechnung `k892_test_h578.py`, Ausgabe `k892_out.txt` (10 PASS, 0 FAIL). Lokale Gegenprobe `k892c_gegenprobe.py` (Decimal-Arithmetik, Ausgabe `k892c_out.txt`): alle Werte identisch (3 Lücken 9269/686/45, größte = Summe der kleineren, Rückkehr-Abstände [25, 114] bzw. [731], D_N = 0,001). Wolfram-Gegenprobe `k892b_gegenprobe.wl` liegt bereit, lokal kein Wolfram installiert (im Cloud-Container nachzurechnen).**

**Urteil: trägt** (nach der Vorab-Regel: a und b erfüllt, c(i) und c(ii) erfüllt; c(iii) ist Bezug, nicht neu gerechnet).

## Befunde

- **H619a erfüllt (nicht blind, exakt):** c = arccos(−7/11)/2π ≈ 0,3597811009962283 ist irrational (Niven: cos(2πr) rational nur für cos ∈ {0, ±1/2, ±1}; −7/11 nicht darin). Die Rotation R(x) = {x + c} ist nie periodisch (keine exakte Rückkehr bis N = 10 000; CF bricht auf 30 Stellen nicht ab: CF(c) = [0; 2, 1, 3, 1, 1, 6, 1, 2, 1, 89, …]). Die Lichtlinie schließt sich nie (bestätigt H555b).
- **H619b erfüllt (nicht blind, Dreier-Satz + numerisch):** Die N = 10 000 Punkte {z·c} erzeugen genau **3 verschiedene Lücken**: 1,517175714·10⁻⁵ (×9269), 1,174678870·10⁻³ (×686), 1,189850627·10⁻³ (×45); Summe = 1. Naht-Rückkehr (ε-Sweep 10⁻²…10⁻⁴): Abstände nehmen ≤ 2 Werte an, [25, 114] bei ε = 10⁻² und [731] bei ε ≤ 10⁻³ — die CF-Nenner der besten Näherungen.
- **H619c(i) erfüllt (blind):** Selbstähnlichkeit exakt: größte Lücke = Summe der beiden kleineren (1,189850627·10⁻³ = 1,517175714·10⁻⁵ + 1,174678870·10⁻³ auf 10⁻²⁰), und die kleinste Lücke = |q_k·c − p_k| mit q_k = 731, dem größten CF-Nenner ≤ N. Fibonacci-artige Skalierung der Lücken über die CF.
- **H619c(ii) erfüllt (blind):** Diskrepanz D_N = 0,001 für N = 10³ und 10⁴, weit unter 20·log N/N (0,138 bzw. 0,0184) — niedrige Diskrepanz, typisch für Quasikristalle.
- **H619c(iii) Bezug:** Lichtlinie = Niveaulinie von θ auf der Schlauchfläche a = 0, dort lichtartig (H555a); Windung = Zeitschritt (H573a). Damit ist die Kreuzungsfolge eine **quasiperiodische Ordnung in der Zeit (Windung), getragen vom Licht (Lichtlinie)** — ein Quasikristall aus Zeit und Licht im kinematischen Sinn.

## Lesart: hergeleitet, gesetzt, nicht berührt

- **Hergeleitet (exakt/numerisch, zwei Arithmetiken):** Irrationalität von c, Dreier-Satz (3 Lücken und ihre Häufigkeiten), Selbstähnlichkeit (größte = Summe, kleinste = |q_k c − p_k|), niedrige Diskrepanz, Rückkehr-Abstände als CF-Nenner.
- **Gesetzt (bleibt gesetzt):** cos τ₀ = −7/11 (Nahtwinkel der Wandkette), Windung = Zeitschritt (H573), Lichtlinie = Niveaulinie θ (H555), Naht-Dicke ε = 10⁻⁶ (Sweep als Kontrolle). Der Quasikristall ist **kinematisch** vom irrationalen Nahtwinkel getragen — keine Dynamik nötig, aber auch keine erzwungen (W1–W8 bleiben die offene Frage).
- **Nicht berührt:** H576 (42 Klammerungen Grad 6) und die Gazeau-Klammerregeln (arXiv:2610.26975, Vorwissen PR #947) sind eigene Folgetests (ggf. H579). OP5-Kristallverbund bleibt effektives Modell.
- **Rückwärts bestimmt:** nichts.

## Bilanz

- **Seed-Liste gleich** (6 Zahlen, 1 Bit, 8 Setzungen): kein Eintrag fällt (die Quasiperiodizität folgt aus dem bereits gesetzten Nahtwinkel; Umbenennen/neue Lesart zählt nicht). Register v5.13.0 unverändert, Restannahmen der Wandkette unverändert (Drehsinn H540, k = 4 Fenster bleiben), OP1–OP5 offen. Kein OP geschlossen.
- **Was es für OP1/OP5 heißt:** die Wand/Spirale trägt von sich aus eine diskrete quasiperiodische Zeitstruktur des Lichts — aber ohne Periodizität (kein Kristall im engen Sinn) und ohne Dynamik (keine Erzwingung). Ein „Kristall aus Zeit und Licht“ im engen Sinn bleibt widerlegt (H555: keine geschlossene Lichtlinie); der Quasikristall ist die nächstbeste Struktur und ist hier nachgewiesen.
- Nächste freie Nummern voraussichtlich H579, k852 (H619/k892 vergeben durch diesen Test; vor Vergabe gegen main und offene Zweige prüfen). Noch in keiner Runde (eine spätere Runde wäre v5-r89).
- **Rollen:** Vorab, Skript und Notizen lokal (Vibe Code, mistral-large-4-0); Wolfram-Gegenprobe im Cloud-Container nachzurechnen.


**Umnummerierung (15.12.2026):** ursprünglich als H578/k851 festgeschrieben (Vorab-Commit dac52812, 11.12.2026; PR #948 gemergt). Nach dem Merge war H578/k851 auf main anderweitig belegt (v5-r90, festgeschrieben als H578/k851), daher umnummeriert auf H619/k892 (nächste freie Nummern laut Uebergabe 15.12.2026); Rechnung k578 → k892. Inhalt unverändert.
