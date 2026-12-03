# H403 · Reicht W als Spektrum von G ohne Sonden (Lesart II) für alles, wofür der Bestand W braucht? Ergebnis

03.12.2026. Vorab-Notiz `Vorab_H403.md` (cf7ad28), vor der Rechnung committet.

Dateien:
- Katalog: `k631_katalog.md` (26 Zeilen K1–K26 in der Kette, 17 Wiedergabe-Dateien und OP5-Stellen außerhalb).
- Rechnung: `k631_test_h403.py` → `k631_out.txt`, Tabelle D am Ende.
- Wolfram-Gegenprobe: `k631b_gegenprobe.wl` → `k631b_out.txt`. Rückgabewert Null, Warnungen nur `Symbol::undefined2` und `General::messages`.

Python und Wolfram stimmen in allen Zahlen aus Teil C überein. Kein Qiskit.

## Urteil: trägt teilweise

Der Befund hat zwei Seiten, die sich nicht in eine Richtung auflösen.

- **Außerhalb der W-Kette braucht nichts die Sondengrößen.** Auch W selbst wird außerhalb der Kette nirgends gebraucht.
  - 17 Dateien geben die Kette nur wieder (Wiki, Paper, Seed-Liste, Übergabe, AGENTS.md). `Pruefbare-Vorhersagen.md:22` sagt ausdrücklich, dass W nicht im Register steht.
  - Die OP5-Stellen vor W führen χ nur als Symbol ohne Wert. `OP5_QAM_Residual_Lift.tex:6836–6852` hat die Frequenz √2 g mit dem Spektrum (±√2 g, 0). Das ist weder (3g, −g) noch W.
  - Die übrigen 3:1 des Bestands sind das 3:1 von G (H267, H275, H278, H288, H325, H341, H363, H375, H376). Sie berühren W nur über H400.
- **Innerhalb der Kette liefert (II) nur den Quotienten.** Das Ziel der Kette, der Arbeitspunkt (3g, −g) bei z = 3g im Sondenblock, lässt sich in (II) nicht ausdrücken.
  - (II) liefert:
    - das Spektrum (3, −1, −1, −1)g und die Spurfreiheit, beide nur mit L;
    - den Quotienten −3, signiert nur mit L, mit R ist er +3;
    - den Betrag 3, mit L und mit R.
  - (II) liefert nicht:
    - die Kopplung zwischen Kern und Richtungen: Der Mischblock ist für L8, R8, G, C, J_B, M_L und M_R null.
    - die Schur-Bedingung v²/(z − ε) = 2g: Der Schur-Term ist bei jedem z null, und ein ε gibt es nicht.
    - χ = √2 g.
    - die Gewichte ¼, ¼, ½: Natürlich sind ¼ × 4 (Dimension), (½, ⅙, ⅙, ⅙) (|λ|) und (¾, 1/12 × 3) (λ²). Das Tripel entsteht nur, wenn man ein Paar zusammenlegt, und das ist eine Wahl unter sechs.
    - die 45°-Richtung: Der ganze Kern ist Eigenraum.
  - **z = 3g in (II):** Es bleibt nur der Eigenwert 3g bei freier Skala g, also ein Verhältnis 3. Ein Arbeitspunkt relativ zu einer zweiten Größe ist es nicht.

**Einordnung nach dem Vorab-Kriterium:**
- **Nicht „trägt“:** Die Kette verlangt Größen, die (II) nicht liefert.
- **Nicht „widerlegt“:**
  - Der Zweikanalquotient selbst, signiert −3 mit L bzw. unsigniert 3, ist in (II) ausdrückbar.
  - Nicht ausdrückbar ist nur seine Lage als Arbeitspunkt im Sondenblock. Diese Lage braucht außerhalb der Kette niemand.
- **Die Oder-Klausel aus „trägt teilweise“ greift nicht:** Der Quotient wird in der Kette auch signiert verlangt, als (3g, −g) in der Erkundung W-Vermittler, H381–H383 und H400–H402. Die L/R-Spannung zu S7 aus H401 bleibt also.

## A · Katalog (Kern)
- **Was W ist:** W ist der Viertelphasen-Operator W = P₊ − iP₋ = diag(1, −i) (v5-r09). Die Größen (3g, −g), z = 3g, v, χ = √2 g und „Kanalstärken 3:1“ sind Anforderungen an einen Vermittler, der W liefern soll. Ein Ergebnis, das W benutzt, sind sie nicht.
- **Gewichte und Arbeitspunkt:** Arbeitspunkt und Gewichte ¼, ¼, ½ stehen nur in der Kette. Im Companion ist der Arbeitspunkt „gesetzt, aus H379/H380 übernommen“ (`v5-research-layers.tex` Z. 3064).
- **Unsignierter Quotient:** Unsigniert verlangt wird nur der Prüfvorschlag „Kanalstärken gegen 3:1 prüfen“ (Erkundung Z. 62). Eine Messreihe dazu nennt die Erkundung nicht.

## C · Zahlen in Lesart (II)
| Größe | L (M_L = L8·G) | R (M_R = R8·G) |
|---|---|---|
| Spektrum (reell) | 3/2 ×2, −½ ×6 | 3/2 ×2, +½ ×6 |
| Spur (Kern / Richtungen / gesamt) | 3 / −3 / 0 | 3 / 3 / 6 |
| Quotient Kern : Richtung | −3 | +3 |
| Betrag, Singulärwerte | 3 | 3 |
| Mischblock Kern ↔ Richtungen | 0 | 0 |

- **Gleichvektor:** Für (u + g₁ + g₂ + g₃)/2 sind alle Gewichte ¼, und ⟨M⟩ = 0.
- **Zweikanal „Kern gegen Summe der Richtungen“:**
  - Dimensionen ¼ : ¾.
  - |λ|-Gewichte ½ : ½, mit den Blockspuren 3 : −3.
  - λ²-Gewichte ¾ : ¼.
  - Keine dieser Ablesungen gibt ¼, ¼, ½ oder z = 3g ohne neue Wahl.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - Außerhalb der W-Kette verwendet der Bestand weder W noch eine Sondengröße noch den Arbeitspunkt als Eingabe.
  - In (II) gibt es keinen Arbeitspunkt, kein χ, keine dreistelligen Gewichte und keine ausgezeichnete Kernrichtung.
  - Der Quotient Kern : Richtungen ist in (II) mit L −3 und mit R +3; nur der Betrag 3 ist frei von L/R.
- **Gesetzt (wenn man W in Lesart II behält):**
  - Lesart A aus H267, also die Hand L statt der Uhr R.
  - Die Skala g ist frei.
  - Der Arbeitspunkt z = 3g fällt dann als Begriff weg, nicht als Setzung.
- **Nachträglich:**
  - W ist im Bestand ein in sich geschlossener Strang. Sein Ziel (3g, −g) ist selbst gesetzt (H379/H380), und kein Ergebnis außerhalb hängt an ihm.
  - Die Frage „braucht der Bestand die Sondenkopplung?“ hat deshalb die Antwort „nein, aber auch W nicht“.

## Seed-Liste
Die Zahl bleibt gleich (7 Zahlen, 2 Bits, 11 Setzungen), und kein Eintrag fällt weg. Die W-Setzungen stehen außerhalb der Zählung. Die L/R-Spannung zu S7 bleibt, weil die Kette den Quotienten signiert verlangt.

## Bilanz (Strang W, H393–H403)
| Urteil | Tests |
|---|---|
| widerlegt | H393, H398, H399, H402 |
| trägt teilweise | H394–H397, H400, H401, H403 |
| trägt | keiner |

- **Ist das Ziel selbst gesetzt?** Ja. (3g, −g) ist aus H379/H380 übernommen, und H403 zeigt, dass außerhalb der Kette nichts dieses Ziel braucht.
- **Wohin ist die Wahl gewandert?** Mit Lesart (II) fällt der Arbeitspunkt weg. Übrig bleibt „Hand statt Uhr“ (Lesart A, H267), und das ist eine bestehende offene Wahl, keine neue.
- **Was bleibt in Lesart (I)?** Dort bleiben D4 → S₄, Ψ_⊥ = Kern und J_B.

## Grenzen
- **Katalog:** Er ist ein git-grep-Lauf mit Einzelsichtung, kein Vollständigkeitsbeweis. Dateien mit vielen Treffern zählen als je eine Datei.
- **Zeilen in der Kette:** Einzeln auf Inhalt gelesen sind nur die Zeilen der Erkundung W-Vermittler. Die übrigen Zeilenangaben sind Trefferlisten.
- **Rechnung:** Gerechnet ist nur Lage N und das feste Modell S = Kern ⊕ drei Ebenen.

## Weggabel (für den Autor)
(a) **Strang W anhalten** und H393–H403 mit Bilanz als Runde v5-r11 einbauen. Das ist die Empfehlung: elf Tests, kein „trägt“, und W hängt an keinem Ergebnis außerhalb der Kette.
(b) W in Lesart (II) als Konvention festhalten: W = Spektrum von L(e₈)·G, Skala frei, Lesart A. Das ginge mit einem kleinen Nachtrag in derselben Runde. Es löst aber die Spannung zur Uhr von G nicht.
