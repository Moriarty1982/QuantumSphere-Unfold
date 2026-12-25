# v5-r172: Gibt es eine Regel, die die Lepton-Sektoren den Faktoren der Stufe 5 zuordnet? (H655)

Runde zu einem Test (H655, k930) vom 25.12.2026, Wahl des Autors. Nur umbenannt nach Wortlaut der Vorab-Regel (a und b erfüllt, c und d nicht). Teilweise blind.

Testordner: [`../regel_sektor_faktor_h655/`](../regel_sektor_faktor_h655/README.md) (Vorab-Notiz Commit 319e083, vor jeder Rechnung). Rundentext: Label `sec:v5-r172-sector-factor-rule`, Teile v5-r172.1 (Raum der Lesarten, Kriterien), v5-r172.2 (Ergebnisse mit Theoremlets v5-r172.1 und v5-r172.2), v5-r172.3 (Kontrollen), v5-r172.4 (was folgt und was nicht), angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r172_round.tex`.

Befund: In jeder der 72 Lesarten der 9 Kopien als affine Ebene AG(2, 3) ist t eine Wahl aus 3 gleichwertigen (keine Aut-invariante Regel legt t fest); ε ist außerhalb von L1 die Wahl der Klasse der Generationslinie. Zeilen und Spalten sind beide Sedenionen, nur Zeilen sind Verdopplungs-Hälften. Liest man die Sektoren als Hälften einer Verdopplung, sehen beide denselben Faktor („ein g“ als Tautologie der Tensorform).

| Kriterium | Inhalt | Ergebnis |
|---|---|---|
| a | Wirkung von Σ₅ auf den Klassen, Bahnen der 72 Lesarten, Bijektion auf die 6 Alternativen | erfüllt (nicht blind) |
| b | Spalten-Algebra ≅ Sedenionen, Derivationen 14, keine Verdopplung über einer Spalte | erfüllt |
| c | eine Regel legt t oder ε ohne gleich große Wahl fest | nicht erfüllt |
| d | Bestandsregel Sektor ↔ Faktor, Klasse oder Hälfte | nicht erfüllt |

Grenzen: nur Stufe 5 und Lesarten dieser Typen; Suche hängt an der Begriffsliste; D2/D3 nur in Python; kein Mensch hat geprüft.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), B4 bleibt gesetzt, Register v5.16.0 unverändert, OP1–OP5 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Opus 5.5 (Cloud-Thread, Modellweiche Algebra/Kombinatorik) für Hypothese, Kriterien, Rechnung und Urteil (`llm/Modell-Einsatz.md`).
