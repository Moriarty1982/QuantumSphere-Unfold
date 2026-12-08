# Punkt 93 (Erkundung, ohne Vorab-Notiz): λ aus dem Lauf bestimmen

Marc, Karte „λ aus dem Lauf bestimmen“ (08.12.2026) nach H538 (Punkt 90). Erkundung, kein Test (keine Vorab-Notiz, kein Urteil).
Werkzeuge: Wolfram (exakter Teil, `k_lambda_exakt.wl` → `k_lambda_exakt_out.txt`), Python BDF (numerisch, `k_lambda_schwelle.py` → `k_lambda_schwelle_out.txt`, Daten `k_lambda_schwelle_daten.json`; `k_lambda_oben.py` → `k_lambda_oben_out.txt`; `k_lambda_anschluss.py` → `k_lambda_anschluss_out.txt`). Qiskit nicht nötig (keine Schaltung).
Vorwissen: Punkt 84 (Rückwirkung a³ = λJ/t, L1 λ = t₀⁴/J(t₀); L2 λ = 1 zu steif), H538 (trägt; Nebenbefund gemeinsames λ nur 81 %), H516 (a³ = J/t als Ablesung, exakter de-Sitter-Augenblick des Originals bei t = ½).

## Frage
Lauf: i u′ = [i S/√15 + C t/(λ J)] u, λ = c · t₀⁴/J(t₀), t₀ = ½, Klasse B, e₈, Saat 538 (148 Treffer). Legt der Lauf selbst λ (also c) fest, und wie empfindlich ist der Pfeil gegen c?

## Frame und Versatz
Gerechnet wird wie in Punkt 84 und H538 im Sonden-Raum des OP5-Vergleichslaufs (Frame des Laufs, Konvention F nicht berührt). Invariant: J = Tr u†Cu, Norm, die Ablesungen H und w. Übersetzt wird nichts; λ ist eine Einheit für a, keine Größe eines anderen Frames.

## Exakt (Wolfram)
- Aus a³ = λJ/t folgt H = ȧ/a = (J′/J − 1/t)/3. **H und w_eff hängen nicht von λ ab.** λ geht nur in die Kopplung C/a³ = C t/(λJ) ein, und dort nur als Maßstab von C (λ → sλ ist dasselbe wie C → C/s).
- Kopplung bei t₀ gleich dem Original C/t₀³ ⇔ λ = t₀⁴/J(t₀) (genau L1, c = 1). Mit allgemeinem c ist die Kopplung am Start 1/(c t₀³). **c misst also nur, wie stark die Kopplung am Start gegenüber dem Original ist.**
- Anschluss von H an das Original (a = t, H = 1/t) bei t₀ ⇔ J′(t₀) = 4 J(t₀)/t₀. Das ist eine Bedingung an die Daten, nicht an λ: J′ hängt nicht von λ ab (C ist diagonal und vertauscht mit der Kopplung; numerisch geprüft, Differenz 0). Auf Saat 538 liegt J′/J bei t₀ zwischen 2 und 9,0 (Median 2,48); nur 2 % liegen nahe 8.

**Folgerung (exakt):** Der Lauf legt λ nicht fest. Er bietet nur die Anschlusswahl „Kopplung stetig bei t₀“, und die ist L1. Die stärkere Wahl „H stetig“ geht nicht über λ.

## Numerisch
- **c-Leiter (17 Läufe, über c_eff verteilt, bis t = 16, Grenze 150 s je Lauf):** Bei c = ¼, 1 und 8 halten alle 17. Bei c = 64 halten 16, bei c = 512 fallen alle 17 (J = 0 im Median bei t = 2,33, wie ohne Rückwirkung). Bei c = 1/32 und 1/256 wird der Lauf so steif, dass 10 bzw. 16 Läufe nicht fertig werden (offen). Der eine „Fall“ dort ist Lauf 5: er startet mit J(½) = 1,41·10⁻⁶, also schon an der Ereignisschwelle 10⁻⁶ (Artefakt).
- **Obere Schwelle c\* (Bisektion zwischen 64 und 512, 16 Läufe, bis 16):** Median 129, Bereich 99–196. Die Schwelle hängt kaum vom Startwert ab: Korrelation von log c\* mit log J(½) 0,13 bei J(½) über zwei Zehnerpotenzen. Annahme der Bisektion (unter c\* hält, darüber fällt) nicht eigens geprüft.
- **Gemeinsames λ aus H538 neu gelesen:** Ein gemeinsames λ = 17 gibt jedem Lauf c_eff = J(½)/Median J(½); das reicht von 0,0004 bis 3,9 und liegt damit nie über der oberen Schwelle. Die 45 Läufe mit c_eff < ½ bis 32: 16 halten, 2 „fallen“, 27 offen (Rechenzeit). Die beiden „Fälle“ sind die zwei Läufe, die mit J(½) ≈ 1,4·10⁻⁶ an der Ereignisschwelle starten (fallen bei t = 0,50). Die 27 offenen kamen bis t = 0,5 … 29 ohne J = 0 und brachen nur an der Rechenzeit ab. **Die 81 % aus H538 sind also kein Versagen der Rückwirkung, sondern Steifheit und zwei Starts an der Schwelle.**
- Die wörtliche Ablesung L2 (λ = 1) entspricht c = J(½)/t₀⁴ = 16 J(½), auf Saat 538 im Median 0,06: das ist der steife Bereich unter ¼ (deshalb war L2 in Punkt 84 nicht rechenbar).

## Einordnung
- Gehalten wird in einem breiten Fenster: c von ¼ (darunter nur zu steif zum Rechnen, kein beobachtetes Fallen) bis c\* ≈ 100–200. L1 (c = 1) liegt rund zwei Zehnerpotenzen unter der oberen Schwelle. **L1 ist durch das Fenster nicht ausgezeichnet**; ausgezeichnet ist es nur als stetiger Anschluss der Kopplung bei t₀.
- Die obere Schwelle hängt an c, nicht an λ: weil c* fast nicht von J(½) abhängt, muss λ mit 1/J(t₀) skalieren, damit derselbe Lauf hält. Das erklärt, warum ein gemeinsames λ nicht dieselbe Rolle spielt (bei Saat 538 fällt trotzdem kein Lauf, weil alle c_eff unter c* liegen).
- Ab c ≈ 130 ist die Kopplung am Start 8/c ≈ 0,06 und damit zu schwach: der Lauf fällt wie ohne Rückwirkung, bevor die Sperre wirkt. Eine Herleitung dieser Schwelle fehlt (numerisch).
- Gesetzt bleiben die Rückwirkung selbst und die Wahl von c (L1 = Anschluss). Kein Wert für Λ, J beschränkt. Register v5.12.0 unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP5 offen.
