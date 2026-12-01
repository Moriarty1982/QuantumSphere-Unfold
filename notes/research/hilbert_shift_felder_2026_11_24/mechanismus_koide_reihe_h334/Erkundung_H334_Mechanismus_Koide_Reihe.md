# Erkundung H334 (k561): Kein Mechanismus für die Reihe K = ⅔, ¾, 8/9 im Bestand; es bleibt eine kompakte Umschreibung, T = 1 − t/5, die unter einfachen Brüchen nicht selten ist

**Datum:** 2026-12-01. **Erkundung, kein Test.** Plan: `Plan_H334_Mechanismus_Koide_Reihe.md` (Commit 84e26a25, vor der Rechnung: Schritte,
Einstufung und Kontrolle fest). **Einstufung nach dem Plan: nichts.** Es gibt genau eine exakte Gerade (T über t), aber 23 % der
Kontrollpaare haben mindestens eine; die Schwelle für „Regel ohne Mechanismus“ war 5 %. Überwiegend nicht blind. OP3 bleibt offen, das
Register und die Festschreibung H333 bleiben unverändert.

## Werkzeuge und Prüfungen
- `k561_erkundung_h334.py` → `k561_out.txt` (Python, exakte Brüche; Sedenionen wie k552). Keine Warnungen.
- `k561c_nachtrag_ladung.py` → `k561c_out.txt` (Nachtrag **nach** der Hauptrechnung: der in Teil B benutzte Ladungsoperator gegen den
  des Bestands).
- `k561b_gegenprobe.wl` → `k561b_out.txt` (Wolfram, exakt, eigene Fassung von Teil A und C). Ein Lauf. Formen, die eine Gerade, 21 von 91
  Kontrollpaaren und die zwei Paare mit „T über t“ stimmen mit Python überein.
- Qiskit und HDL-Vergleich nicht einschlägig.
- **Grenzen:** Gesucht wurde nur nach Geraden über einer Kenngröße, in zehn Formen und fünf Kenngrößen. Ein Mechanismus anderer Art
  (zum Beispiel aus einer Dynamik) ist damit nicht ausgeschlossen, nur nicht gefunden.

## Zwei Berichtigungen vorweg
1. **Die Stelle ist älter, als H333 sagt.** Schon k376 (26.11.2026) vermerkt: „Nachträgliche Zahlenvergleiche (K_d nahe ¾, K_u nahe 8/9 …)
   tragen nicht.“ In H333 hatte ich als Herkunft nur H329 und H332 genannt. Am Status der Vermutung (gesetzt, nachträglich motiviert) ändert
   das nichts; es macht „nachträglich“ nur deutlicher.
2. **Der Ladungsoperator in Teil B ist nicht der des Bestands** (Nachtrag k561c). Q(e₈) = ½ − (i/6)L(e₈) − (i/3)R(e₈) hat dasselbe Spektrum
   wie Q_* aus dem OP3-Modul und vertauscht mit ihm, stimmt aber nur auf dem Kern (1, e₈) mit ihm überein, nicht auf (e₇, e₁₅) und nicht auf
   dem farbigen Block. Die Aussage „Ladung = ½ ± H/3“ gilt für Q(e₈), nicht für Q_*.

## Was gerechnet ist
**Teil A, die Reihe in kompakten Formen (Leptonen, Down, Up; exakt).**

| Form | Werte |
|---|---|
| K | ⅔, ¾, 8/9 |
| 1 − K | ⅓, ¼, 1/9 |
| 1/K − 1 | ½, ⅓, ⅛ |
| K − ⅔ | 0, 1/12, 2/9 |
| T = 1/(3K − 1) | 1, 4/5, 3/5 |
| tan²θ = 3K − 1 (Winkel aus k376) | 1, 5/4, 5/3 |
| cos²θ = 1/(3K) | ½, 4/9, 3/8 |
| cos 2θ | 0, −1/9, −¼ |
| n = K/(1 − K) | 2, 3, 8 |

**Teil B, Bezug zum Bestand.** Für Q(e₈) gilt exakt Q − ½ = (i/3)·G. Auf dem Kern sind die Ladungen 0 und 1 (Gewicht H = 3/2), auf den
Richtungen ⅓ und ⅔ (H = ½); im Anteil mit positiver Frequenz (I = +i) ist Q = ½ + H/3, also 1 und ⅔, im anderen ½ − H/3, also 0 und ⅓.
Das ist eine saubere Identität für Q(e₈), aber siehe Berichtigung 2. Von den zehn Kenngrößen der Sektoren trennen nur fünf alle drei
Sektoren (|Q|, Q², 1/|Q|, t = 3·(|Q| mod 1), t²); H, das Vorzeichen s, N_c, N_c·|Q| und der Drehsinn w der Familie haben für zwei Sektoren
denselben Wert. **Im Bestand unterscheidet Up und Down nur die Ladung.**

**Teil C, Suche mit Kontrolle.** Von 50 Prüfungen (zehn Formen × fünf Kenngrößen) gibt genau eine eine exakte Gerade:

> **T = 1 − t/5** mit t = 0, 1, 2 für geladene Leptonen, Down, Up.

Kontrolle: Unter allen 91 Paaren (K_Down, K_Up) aus Brüchen mit Nenner ≤ 12 zwischen ⅔ und 1 haben **21 (23 %) mindestens eine** solche
Gerade, viele davon mehrere (bis zu sechs). Genau die Form „T über t“ haben zwei Paare: (¾, 8/9) und (5/7, 7/9).

**Teil D, die Regel gegen den Bestand.** Die Regel enthält die Zahl 5. Sie kommt im Bestand vor als Zahl der hermiteschen 3×3-Formen mit
Dreiersymmetrie über ℍ (1 + 4; über ℝ, ℂ, ℍ, 𝕆: 2, 3, 5, 9). Die gleichwertige Form cos²θ = (5 − t)/(10 − t) enthält 5 und 10; 10 ist die
Spur von H auf 𝕊 (3 + 7) und die Zahl der Formen über ℍ, die die Dreiersymmetrie brechen. **Eine Rechnung im Bestand, die t Einheiten aus
diesen 5 herausnimmt, gibt es nicht.** Das sind Zählungen, in denen dieselbe Zahl vorkommt, keine Herleitung. Für die Neutrinos (t = 0) gäbe
die Regel K = ⅔, wie im Bestand gesetzt; das prüft nichts, weil K der Neutrinos nicht gemessen ist.

**Teil E, Frame-Sprache.** In der Sprache von k376 sitzen die Leptonen am J-festen Punkt (θ = 45°, Lichtpunkt), Down bei θ = 48,190° und Up
bei 52,239° (tan²θ = 5/4, 5/3). Unter dem Frame-Tausch J gehen diese Lagen in tan² = 4/5 und 3/5 über, das ist T. Die Vermutung sagt also:
Die Quarks liegen um t Fünftel neben dem Lichtpunkt. Warum Fünftel, sagt der Bestand nicht.

## Einstufung nach dem Plan
- **Mechanismus gefunden:** nein. Keine Regel folgt aus Operatoren und Zahlen des Bestands ohne neue Zahl.
- **Regel ohne Mechanismus:** nach der festen Schwelle ebenfalls nein. Es gibt die Gerade T = 1 − t/5, aber jedes vierte Paar einfacher
  Brüche hat eine Gerade dieser Art. Die Regel ist eine kompakte Umschreibung der zwei gesetzten Zahlen, kein Hinweis.
- **Also: nichts.**

## Was davon bleibt
- **Eine genauere Fassung dessen, was fehlt.** Ein Mechanismus müsste vier Dinge leisten: (1) erklären, warum die Abweichung vom Lichtpunkt
  in T linear in der Ladung modulo 1 ist; (2) die Zahl 5 liefern; (3) sagen, warum das bei M_Z gilt und bei keiner anderen Skala (H333);
  (4) mit den Daten verträglich sein, die heute 2,4 und 1,5 Standardabweichungen daneben liegen (H333).
- **Ein Strukturpunkt aus dem Bestand, unabhängig von der Vermutung:** Up und Down unterscheiden sich in allen geprüften Kenngrößen nur
  durch die Ladung. Jede Erklärung für K_Up ≠ K_Down muss also über die Ladung laufen. Das passt zu k376 („Kandidat Farbe“ erklärt nur,
  warum Quarks anders sind als Leptonen, nicht den Unterschied zwischen Up und Down).
- **Nicht weiterverfolgt (so im Plan):** die Nähe der Rapiditäten artanh √T zu 5/3 und 7/3 in Einheiten von artanh β_sym.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Kompakte Formen der Reihe; T = 1 − t/5 | **Umformung** der gesetzten Zahlen (exakt) |
| Q(e₈) − ½ = (i/3)·G; Ladungen 0, 1 auf dem Kern, ⅓, ⅔ auf den Richtungen | **hergeleitet** für Q(e₈); gilt nicht für Q_* des Bestands |
| 21 von 91 Kontrollpaaren haben eine Gerade | Zählung nach festem Plan |
| Die 5 als Zahl der Formen mit Dreiersymmetrie über ℍ; die 10 als Spur von H | **Zählung**, keine Herleitung |
| K_Down = ¾, K_Up = 8/9 bei M_Z | **gesetzt** (H333), nachträglich motiviert (seit k376 gesehen) |
| Mechanismus | **keiner gefunden** |

## Festschreibung (unverändert)
Die Vermutung aus H333 steht, wie sie ist (Spannung; neue Entscheidung bei halbiertem Fehler, spätestens 31.12.2030). Sie kommt nicht ins
Register. Keine Companion-Runde aus dieser Erkundung.

## Bilanz H332 bis H334
- **H332** (Erkundung): nichts hebt sich vom Zufall ab; auffällig nur K ≈ ¾, 8/9.
- **H333** (Festschreibung und Prüfung): Spannung, p = 0,017; keine Skala außer M_Z.
- **H334** (Erkundung): kein Mechanismus; die Umschreibung T = 1 − t/5 ist unter einfachen Brüchen nicht selten.
- **Wohin die offene Wahl gewandert ist:** von „zwei Zahlen je Quarksektor“ zu „zwei gesetzte Brüche“ zu „eine Gerade mit der Zahl 5“.
  Das ist jedes Mal dieselbe Information in kürzerer Schreibweise, nicht weniger Annahme.
- **Stillschweigende Weggabel, hier offen vorgelegt:** Seit H329 arbeite ich an Zahlen, die an Daten abgelesen sind. Solange kein Stück der
  Feldgleichung die Quarks von den Leptonen unterscheidet, kann jede weitere Rechnung nur umschreiben.

## Weggabel für den Autor
1. **Quark-Strang ruhen lassen (Empfehlung).** Die Vermutung ist festgeschrieben und entscheidet sich an m_u/m_d. Für einen Mechanismus
   fehlt ein Baustein im Bestand, den Umformen nicht liefert.
2. **Den fehlenden Baustein suchen:** die offene Frage aus k376, warum der Frame-Tausch J nur bei Quarks gebrochen ist (Kandidat Farbe), als
   eigene Herleitung an der Feldgleichung angehen. Das wäre ein größeres Vorhaben mit offenem Ausgang und der richtige Ort für einen
   Mechanismus, falls es einen gibt.
3. Offen bleiben die **Farben-Frage aus H328** und die **Weggabel aus H327**.

## Nummern
H334, k561, k561b, k561c. Nächste freie Nummern: H335, k562 (vor Vergabe gegen `main` und offene Zweige prüfen).
