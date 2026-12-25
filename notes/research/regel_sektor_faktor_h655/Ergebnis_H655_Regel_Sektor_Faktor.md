---
test: H655
blind: partial
not_blind: [Kriterium a (Satz B und die Bahnen folgen von Hand aus der Wirkung von Σ₅ aus H649, Zahlen vorab angesagt), C1 und C3 (Isomorphismus der Spalte von Hand aus der Verdopplungsformel, Unmöglichkeit der Verdopplung über einer Spalte aus H642), D1 (Tautologie der Tensorform vorab benannt)]
---
# Ergebnis H655 (k930): Keine Regel ordnet die Lepton-Sektoren den Faktoren der Stufe 5 zu, die B4 festlegt

**Stand:** 25.12.2026. Vorab-Notiz `Vorab_H655_Regel_Sektor_Faktor.md` (Commit 319e083, vor jeder Rechnung, unverändert). Rechnung
`k930_regel_sektor_faktor.py` → `k930_out.txt`, `k930_daten.json` (Python, Basisprodukte exakt in ganzen Zahlen, 1,4 s; nutzt k915).
Bestandssuche `k930a_bestandssuche.py` → `k930a_out.txt`. Gegenprobe `k930b_gegenprobe.wl` → `k930b_out.txt` (Wolfram, eigene
Verdopplung, exakt; Teile B, C1–C3, D1, D2). Wahl des Autors vom 25.12.2026 (Karte „OP4: Regel Sektor zu Faktor“). Hypothese,
Kriterien, Rechnung und Urteil: Claude Opus 5.5 (Modellweiche).

## Urteil

**Nur umbenannt nach Wortlaut der Vorab-Regel (a und b erfüllt, c und d nicht erfüllt).** Die Erwartung der Vorab-Notiz traf zu.
Der Raum der Regeln gibt B4 genau wieder (sechs Alternativen je Sektorpaar), keine Regel des Turms oder des Bestands wählt.

- **a erfüllt (nicht blind).** B1: ψ₄, ψ₅ halten alle vier Parallelklassen R, S, D, A fest, ε₄ und ε₅ halten R und S und tauschen
  D mit A; Σ₅ wirkt auf den Klassen als ℤ₂. B2: 72 Lesarten, 12 Bahnen der Länge 6. Für die Sektorpaare (R, S) und (S, R) (Lesart L1
  aus H649) bilden die sechs Alternativen eine Bahn des Stabilisators (Ordnung 36); für die zehn anderen Paare zerfallen sie in zwei
  Bahnen der Länge 3, getrennt nach der Klasse Y der Generationslinie (Stabilisator 18). B3: in allen 12 Paaren geben die sechs
  Alternativen genau die sechs Elemente x ↦ ±x + t. **Satz B:** die Untergruppe der Verschiebungen (Ordnung 18 einschließlich
  ε₄ε₅, klassenfest) wirkt auf den drei Linien jeder Klasse transitiv; **in keiner Lesart legt eine unter Aut(A₅) invariante Regel
  t fest.** ε dagegen ist außerhalb von L1 an die Klasse Y gebunden (z. B. Paar (D, A): Y = R gibt ε = +, Y = S gibt ε = −).
- **b erfüllt.** C1: die Spalte b = 0 erzeugt span{e₀..e₇, e₁₆..e₂₃}, und e_{8+i} ↦ e_{16+i} ist ein Isomorphismus von A₄ auf sie
  (0 von 256 Produkten verletzt); alle drei Spalten und alle drei Zeilen erzeugen 16-dimensionale Algebren, die Spalten 1 und 2
  sind Bilder der Spalte 0 unter Σ₅. C2: Derivationen 14 für Zeile und Spalte (Kontrolle Oktonionen 14). C3: keiner der 32
  Kandidaten ℓ′ = ±e_k macht A₅ zur Verdopplung über der Spalte, jeder verletzt genau 252 der 1024 Basisprodukte; die Kontrolle
  (Zeile a = 0, ℓ = e₁₆) hat 0. **Zeilen und Spalten sind beide Sedenionen, nur die Zeilen sind Verdopplungs-Hälften** (für alle ℓ′
  aus H642, Handbeweis in der Vorab-Notiz).
- **c nicht erfüllt.** Keine Lesart und keine Bestandsregel legt t oder ε fest, ohne eine Wahl derselben Größe hineinzustecken:
  - Abstrakt gelesen („drei Generationen in einer Sedenionen-Algebra“, H237/H138) lässt die Regel Zeilen und Spalten zu und wählt
    ε nicht (C1, C2). ε = + in L2 braucht „in einer Verdopplungs-Hälfte“, also die Einbettung, die H649 schon als Tautologie benannt hat.
  - Hälften-Lesarten L3 (Bit 16) und L3′ (Bit 8): D1 bestätigt, beide Hälften einer Kopie f_a ⊗ f_b sehen denselben Faktor (f_b bzw.
    f_a). Jedes der 8 zulässigen Tripel hat das relative Element (0, 1, 2), also t = 0, ε = +. Das ist die vorab benannte Tautologie
    der Tensorform: „ein g“ wird zu „beide Sektoren lesen denselben Faktor“. Die Menge der zulässigen Tripel ist nicht Σ₅-invariant
    (L3 hängt an der Wahl von A₄, L3′ an der Wahl der Grund-Kopie).
  - D2: R(e₈)² = −1 auf A₅ (Nullrest). e₈ hat bis aufs Vorzeichen 3 Bilder unter Σ₅, der Stabilisator von ±R(e₈) hat Ordnung 12 und ist
    der Stabilisator von A₄ (a ↦ ±a, b beliebig). Die Einheit I = sign(c)·R(e₈) aus H404 wählt also auf Stufe 5 eine Zeile, genau die
    Wahl der Hälfte aus H649 (eine aus 3). H404 spricht nur auf Stufe 4 und sagt nicht, welches der drei konjugierten e₈ gemeint ist.
- **d nicht erfüllt.** 8166 Dateien, 667 Trefferzeilen, davon 626 außerhalb von H649/H655; die 107 Zeilen mit turm-spezifischen
  Partnern (Stufe 5, HS(5), e₁₆, Verdopplung, Hälfte) einzeln gesichtet (58 verschiedene Stellen). Keine Fundstelle der Klasse (i).
  Klasse (ii), Lesart oder verwandtes Bild ohne Regel:
  - H345/v5-r03: der zweite Feldanteil Π des HC liegt „ganz in der Hälfte 𝕆e₈ (ungerade unter C)“, **je Sektor**; das ist ein Re/Im
    nach Hälften innerhalb jedes Sektors, nicht zwischen den Sektoren.
  - H170 + H404: Re/Im-Sektor als Real- und Imaginärteil bezüglich des äußeren i, und i = sign(c)·R(e₈) auf dem Ein-Teilchen-Raum;
    zusammen nahe an L3′, aber die Teile sind Teile der Form G_i, keine Projektionen der Kopien; die Verbindung steht nirgends.
  - H637 (untere Hälfte ≙ E, obere ≙ B), H281 E1/E2 und H546 (Wandalgebra), H649 L1/L2: Setzungen.
  - Klasse (iii): v4.7-Atlas (`sources/research/parts/v470/32_atlas_and_op_promotion.tex`, Z. 2515 ff.) nennt die zwei HS(4)-Hälften
    von HS(5) „front/back sectors“ einer Auslese-Grammatik, keine Lepton-Sektoren; „HS(5)-Partnersektor“ in
    `notes/research/v4_10_0_r69/llm/Integration_OP5_Serie.md` ist nur ein Stichwort zu einem Commit vom 26.10. (a97e32d) ohne Inhalt
    im Repo, nicht nachprüfbar.
  - Die 519 übrigen Zeilen (Faktor, Zeile, row, Komponente meist im Sinn von Zahlenfaktor oder Tabellenzeile) sind gefiltert, nicht
    einzeln gelesen (Grenze).

## Zahlen

| Teil | Größe | Python | Wolfram |
|---|---|---|---|
| Kontrolle | Ordnung Σ₅ | 36 | 36 |
| B | Lesarten / Bahnen | 72 / 12 × 6 | 72 / 12 × 6 |
| B | Stabilisator (R,S), (S,R) / übrige | 36 / 18 | 36 / 18 |
| B | Bahnen der 6 Alternativen (R,S) / übrige | 6 / 3 + 3 | 6 / 3 + 3 |
| C1 | Verletzungen Isomorphismus A₄ → Spalte 0 | 0 | 0 |
| C2 | Der Zeile / Spalte / 𝕆 | 14 / 14 / 14 | 14 / 14 / 14 |
| C3 | Kandidaten ohne Verletzung / Verletzungen je Kandidat | 0 / 252 | 0 / 252 |
| C3 | Kontrolle Zeile, ℓ = e₁₆ | 0 | 0 |
| D1 | beide Hälften gleicher Faktor (L3, L3′) | ja, ja | ja, ja |
| D2 | ‖R(e₈)² + 1‖ | 0 | 0 |
| D2 | Bilder von ±e₈ / Stabilisator | 3 / 12 | nur Python |
| D3 | zulässige Tripel L3 / L3′, relatives Element | 8 / 8, Eins | nur Python |

40 Wertepaare in `vergleich.json`, alle gleich.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (zwei Werkzeuge):** Satz B für alle 72 Lesarten; die Bindung von ε an die Klasse Y außerhalb von L1; Spalten sind
  Sedenionen, aber keine Verdopplungs-Hälften; beide Hälften einer Kopie sehen denselben Faktor.
- **Gesetzt:** „Kopie = O_v“ (H138), jede Lesart (Sektorpaar, Klasse der Generationslinie), die Hälften-Lesarten.
- **Nur umbenannt:** B4 als „Wahl einer Linie in einer Klasse“ (t aus 3, immer gleichwertig) und, außerhalb von L1, ε als „Wahl der
  Klasse Y“; „ein g“ als „beide Sektoren lesen denselben Faktor“ (L3, L3′).
- **Nachträglich (kein Kriterium):** Der Stabilisator von ±R(e₈) ist der von A₄ (D2). Jeder C3-Kandidat verletzt dieselbe Zahl 252.

## Kontrollen

- Gitter und Σ₅ wie k924 (Ordnung 36, getrennte Wirkung, Erzeuger-Wirkung gleich). Basisprodukte in Wolfram unabhängig aus der
  Verdopplung erzeugt, 32 × 32 einzeln geprüft.
- Der erste Python-Lauf brach im Code ab (Schlüssel −0,0 gegen 0,0 beim Abschluss der Gruppe), der zweite lief durch; ausgewertet ist
  der zweite. Der erste Wolfram-Lauf hatte in D1 einen falschen Select-Aufruf; D1 einzeln neu gelaufen, vermerkt in `k930b_out.txt`.
- Frame: reine Algebra, kein Werkzeug der Frame-Werkzeug-Matrix, die Übersetzung ändert das Urteil nicht. Kein Krypto-Check (keine Folge).

## Grenzen

- Nur Stufe 5 und nur Lesarten vom Typ „Klasse der affinen Ebene“ bzw. „Hälfte einer Verdopplung“. Eine Regel, die nicht
  Aut(A₅)-invariant ist und ihre Zusatzstruktur aus einer anderen Quelle als dem Turm bezieht, ist nicht ausgeschlossen.
- Die Bestandssuche hängt an der Begriffsliste; 519 generische Zeilen nicht einzeln gelesen. Der Inhalt des Commits a97e32d liegt nicht im Repo.
- C3 für allgemeine ℓ′ ruht auf H642 (selbst bewiesen, Lean in H644, kein Mensch hat geprüft). D2, D3 nur in Python.

## Seed-Liste

**Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).** B4 bleibt gesetzt. Vermerk-Vorschlag bei B4: „H655: In jeder Lesart der 9 Kopien auf
Stufe 5 als affine Ebene (Sektoren = zwei Parallelklassen, Generationen = Linie einer dritten) ist t eine Wahl aus 3 gleichwertigen
(Satz B); ε ist außerhalb von L1 die Wahl der Klasse. Zeilen und Spalten sind beide Sedenionen, nur Zeilen sind Verdopplungs-Hälften.
Keine Bestandsstelle gibt eine Regel Sektor ↔ Faktor.“ Register v5.16.0 unverändert, OP1 bis OP5 offen.
