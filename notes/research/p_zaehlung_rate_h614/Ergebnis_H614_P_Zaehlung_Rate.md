# Ergebnis H614 (k887): Gibt die Zählung am Lichtpunkt (γ_P) eine Rate der Strafe?

Datum 15.12.2026. Vorab-Notiz `Vorab_H614_P_Zaehlung_Rate.md` (Commit 8ba6bad7, vor der Rechnung). OP1.
Rechnung `k887_test_h614.py` → `k887_out.txt` (mpmath dps 30, Summe bis j = 1999,5); Gegenprobe `k887b_gegenprobe.wl` → `k887b_out.txt` (Wolfram, 12 Stellen gleich).

## Urteil: widerlegt (nach Wortlaut der Vorab-Regel; b, b2 und c nicht erfüllt; Erwartung der Handrechnung bestätigt, nicht blind)

| Lesart | Ergebnis |
|---|---|
| Zählwerte | γ_T = 0,127384023140948, γ_M = 0,237532957965921, γ_P = 0,274066858232830 |
| P1 Kontrolle M/T | r = 1,86469976461, ε = 0,617529584913, t = 0,549405640975 = β_sym (Bestand reproduziert) |
| P1 P/T | r = 2,15150103973, t = 0,604468174270, λ = 0,302234; Abstand zu t = 1: 0,396, zu ¼: 0,052, zu ½: 0,198 |
| P1 P/M | r = 1,15380560483, t = 0,267228534233, λ = 0,133614; kein Ziel |
| P3 direkt | γ_P (Abstand 0,024 zu ¼), γ_T/γ_P = 0,4648 (0,035 zu ½), übrige weiter; kein Treffer innerhalb 10⁻³ |
| P2 HC als Strafe | P-HC nimmt je Spin alle 2j + 1 Zustände an (1 − a_P = 0), Projektor = Eins, Strafe λ‖(1 − P_P)F‖² ≡ 0 für jedes λ; kein Paarteil, kein Jordan-Block |
| c | keine Bestandsstelle verbindet die P-Zählung mit λ, \|k\|, Strafe oder Kompensator-Gewicht |

## Was daraus folgt
- Der Lichtpunkt liegt in der Strafe bei t = 1 (H607), in der Rapidität bei ε → ∞ (op1_hc_blur, Nachtrag). Die P-Zählung gibt ein endliches
  Verhältnis (cosh 2ε = 2,1515 gegen T), also nie t = 1. Die Zählart „P zählt alles“ und die Lage von P als Grenzpunkt passen in diesem
  Wörterbuch nicht zusammen; das ist die schon bekannte Restspannung (HC von P ist kein Grenzwert), nun auch für die Strafe.
- Der HC von P wählt nichts aus; als Strafe gelesen verschwindet er. Die Rate λ = ½ am Lichtpunkt (H607) hat in der P-Zählung keinen Träger.

## Hergeleitet, gesetzt, nachträglich
- Hergeleitet (numerisch, zwei Werkzeuge): die drei γ, die Verhältnisse, t und λ der Lesarten; P2 exakt (Eins).
- Gesetzt: Zuordnung „P zählt alles“, Wörterbuch cosh 2ε = Verhältnis (wie für γ_L), t = |B|/|E| = 2λ (H296/H607).
- Nachträglich, kein Befund, nicht geprüft: γ_P = 0,274067 liegt 6,4·10⁻⁴ (relativ 0,23 %) neben λ_M = β_sym/2 = 0,274703,
  und γ_M/γ_P = 0,866697 liegt 6,7·10⁻⁴ neben √3/2 = 0,866025. Beide Nähen waren keine vorab festgelegten Ziele; bei vielen möglichen
  Kombinationen ist Zufall naheliegend (vgl. H613: Abstand 3,6·10⁻⁴ war Zufall).

## Seed-Liste
Gleich (6 Zahlen, 1 Bit, 8 Setzungen). „Kompensator als Strafe auf das Feld“ (H600), die Rate der Strafe in Einheiten von |k|,
„P zählt alles“ und u² = 0 bleiben gesetzt, β_sym bleibt Zählpostulat, ½ ln 3 Alternativlesart, Register v5.14.0 unverändert, OP1–OP5 offen.

Modell: Opus 5.5 (Claude Code, Cloud), Denktiefe nicht dokumentiert.
