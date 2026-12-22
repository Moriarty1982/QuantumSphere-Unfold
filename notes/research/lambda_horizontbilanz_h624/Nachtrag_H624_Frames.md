---
test: H624 (Nachtrag k899c)
blind: partial
not_blind:
  - "N-a (gemeinsamer Faktor fällt heraus) steht analytisch fest"
  - "Verhältnisse bei x = β² standen schon in k899_out.txt (Teil d); Überschlag des Koordinators kannte B3 → 1,0390 und B9 → 1,1863 gegen cosh η = 1,1968"
---

# Nachtrag zu H624 (k899c): Können die Werte aus einem anderen Frame kommen?

**Stand:** 22.12.2026. Anlass: Frage des Autors vom 22.12.2026. Vorab-Notiz `Vorab_H624_Nachtrag_Frames.md` (Commit 4e36c15, vor der
Rechnung). Rechnung `k899c_frames.py` → `k899c_out.txt` (Python, mpmath, 25 Stellen), Gegenprobe `k899d_gegenprobe.wl` →
`k899d_out.txt` (Wolfram, NIntegrate/FindRoot, 30 Stellen; alle verglichenen Werte gleich auf 12 Stellen). Modell: Claude Fable 5.2.

**Urteil des Nachtrags (nach Wortlaut der Vorab-Regel): Die Übertragung ändert das Urteil von H624 nicht.** N-a erfüllt, N-b nicht
erfüllt (0 Treffer in 72 Vergleichen), N-c nicht erfüllt. H624 bleibt „widerlegt nach Wortlaut“. Der Satz der Ergebnis-Notiz „Eine
Übertragung nach M … kann das Urteil nicht ändern“ war ohne Rechnung hingeschrieben; so pauschal stimmte er nicht (siehe F1 und F2:
Zielwert und gemischte Bedingungen verschieben sich sehr wohl), er ist hiermit durch die Rechnung ersetzt.

## Was übertragen wurde

Übersetzungsgrößen aus der Frame-Werkzeug-Matrix: η = artanh β_sym = 0,617530, cosh η = 1,196808 (Zeit, Länge, Rate zwischen R und M),
γ_L = cosh 2η = 1,864700 (Feldenergiedichte u_M/u_R; als Zeitfaktor nur unter der Lesart Z1), e^η = 1,854341 (Doppler längs).

- **N-a, gemeinsamer Faktor.** Bekommen alle Zeiten und Längen denselben Faktor, bleibt jedes Verhältnis der zehn Bedingungen exakt
  gleich; kein x* ändert sich (Zahlenprobe 10⁻²⁶). Das ist der Fall „alles liegt im selben anderen Frame“.
- **F1, das Ziel ist eine Ablesung in M, die Bilanz gilt im anderen Frame.** Λ ist invariant, die Materie-Energiedichte bekommt den
  Faktor f; aus β² wird im Rechen-Frame z(f) = β²/(β² + f(1 − β²)):

  | f | Ziel z | nächster Katalogwert | Abstand |
  |---|---|---|---|
  | cosh² η = 1,43235 | 0,231860 | B3 (H·t = 1) 0,262875 | 0,0310 |
  | 1/cosh² η | 0,382440 | B2 0,5 | 0,118 |
  | γ_L | 0,188220 | B9 (t = R_E) 0,194635 | 0,0064 |
  | 1/γ_L | 0,446352 | B2 0,5 | 0,054 |

  0 Treffer von 36 (Toleranz 5·10⁻⁴). Der nächste Fall liegt das 13-Fache der Toleranz daneben.
- **F2, gemischter Vergleich.** Die zwei Seiten einer Bedingung stammen aus verschiedenen Frames, aus „q = 1“ wird „q = c“ mit
  c ∈ {cosh η, γ_L, e^η} und den Kehrwerten, für B3, B4, B7, B8, B9, B10 (36 Vergleiche, 32 Lösungen, 4 ohne Lösung). 0 Treffer.
  Nächster Fall: **B9 mit 1/cosh η** (Alter gegen Ereignishorizont, eine Seite um cosh η gedehnt): x* = 0,307958 gegen β² = 0,301847,
  Abstand 0,0061 (das 12-Fache der Toleranz; als β gelesen 0,5549, weit außerhalb des m_W-Fensters 0,54907–0,54978). Rückwärts gelesen
  bräuchte B9 den Faktor 0,842949, 1/cosh η = 0,835556 liegt 0,88 % daneben; das war vor der Rechnung bekannt. Alle anderen nötigen
  Faktoren liegen 2,4 % (B8 gegen e^η) bis 35 % neben einem zulässigen.

  | Bedingung | q bei x = β² (nötiger Faktor) | nächster zulässiger Faktor | relativ |
  |---|---|---|---|
  | B3 H·t | 0,962446 | 1/cosh η | −13 % |
  | B4 R_P/R_E | 2,887514 | γ_L | −35 % |
  | B7 √x·H·R_E | 0,627290 | e^−η | −14 % |
  | B8 √x·H·R_P | 1,811309 | e^η | +2,4 % |
  | B9 t/R_E | 0,842949 | 1/cosh η | −0,88 % |
  | B10 √2·R_E | 1,349167 | cosh η | −11 % |

- **Zufallskontrollen.** Ein zufälliges Ziel in [0,2; 0,4] trifft einen der 32 verschobenen Werte in 2,0 % der Züge; vier zufällige
  Faktoren f treffen den Katalog in 5,0 % der Sätze. Ein einzelner Treffer wäre also schwach gewesen; es gibt keinen.
- **Zur Kenntnis (nicht im Kriterium, nachträglich):** F1 und F2 zugleich, 128 Kombinationen, 0 Treffer, kleinster Abstand 0,0038.

## N-c: Begründet der Bestand einen gemischten Vergleich?

Nein. Die Frame-Werkzeug-Matrix (2.4) führt die Zuordnung „mitbewegtes System der Kosmologie ↔ R oder M“ als offen; die
OP5-Anleitung ebenso. v4.9.0-r83.4 nennt das mitbewegte System nur als Kandidaten für den vom Kondensat ausgewählten Frame
(Erkundung). Keine Stelle sagt, welche Größe einer Horizontbilanz in welchem Frame abgelesen wird. Zu T gibt es auf der Höhenlinie
keinen kinematischen Faktor (nur J_B oder Dualitätsdrehung), P ist singulär.

**Bleibt Ω_M beim Framewechsel gleich?** In der Standardkosmologie ja: ρ ist die Dichte im Ruhesystem der Flüssigkeit (ein Skalar),
Ω_M ein Verhältnis solcher Skalare. Liest man dagegen Energiedichten als T⁰⁰ eines bewegten Beobachters, wächst Staub mit cosh² η und
Λ bleibt gleich, Ω_M ändert sich dann (F1). Welche Lesart das Register meint, legt der Bestand nicht fest; P6 setzt Ω_M = β² als Zahl.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet:** N-a (exakt); die 32 verschobenen Lösungen und vier Zielwerte (numerisch, zwei Werkzeuge).
- **Gesetzt:** die Liste der zulässigen Faktoren (aus der Matrix übernommen), die zwei Arten F1 und F2, die Toleranz.
- **Nachträglich:** z(cosh² η) = β²/(1 + β²) = 0,231860 ist die kleinere Population aus H582 (0,7681 : 0,2319), eine Identität der
  Übersetzungsgrößen, kein Befund. Die Kombinationen F1 × F2.
- **Rückwärts bestimmt:** die Tabelle der nötigen Faktoren; keiner ist eine Bestandsgröße.

## Grenzen

Nur feste Faktoren aus Schub R ↔ M (cosh η, e^η) und Z1-Lesart (γ_L); keine Übertragung über J_B oder Dualitätsdrehung (dort ist die
Darstellung von Zeit und Feldenergie in der Matrix offen), keine epochenabhängigen Faktoren. Gemischte Vergleiche nur für je zwei
Seiten einer Bedingung, nicht für drei verschieden zugeordnete Größen in B7/B8. Die nahe Stelle B9 mit 1/cosh η ist kein Treffer;
ein eigener Test dazu bräuchte zuerst einen Bestandsgrund, warum das Alter in M und der Ereignishorizont in R abgelesen würde.

## Seed-Liste

Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); P6 bleibt gesetzt.
