---
test: H627
blind: partial
not_blind: [Teil a ganz (Identitäten q₁(γ_L) = β² und q₁(e^(2η)) = q₂(e^η) = β; Register-Austausch 1/γ_L; Z_X(1) = 1 aus H626), in b1 die drei vorab markierten Identitäten, vorab im Kopf überschlagen: q₂(γ_L) ≈ 0,553; Carnot 1 − 1/γ_L ≈ 0,464; 1 − 1/√γ_L ≈ 0,268; q₁(e^η) = tanh(η/2) ≈ 0,2993; q₁(3) = ½; q₁(√3) ≈ 0,268; Carnot(3) = ⅔, Kriterium c war nach der Vorwissen-Prüfung absehbar (r10.2 gleiche Temperatur; keine hergeleitete Stromrichtung)]
---

# Ergebnis H627 (k902): Gibt ein Wärmestrom über die Wand u² = 0 (zwei Temperaturen) β² oder β?

**Stand:** 22.12.2026. Vorab-Notiz `Vorab_H627_Wand_Waermestrom.md` (Commit f30b165, vor der Rechnung). Rechnung
`k902_test_h627.py` → `k902_out.txt` (Python: mpmath 30 Stellen, sympy für die exakten Teile; 32 PASS, 1 FAIL, der FAIL ist das
Kriterium b). Gegenprobe `k902b_gegenprobe.wl` → `k902b_out.txt` (Wolfram über MCP; a1 und a2 exakt mit Nullrest, 69 Vergleiche in
`vergleich.json` ohne Abweichung bei relativ 10⁻¹¹; die Ausgabe ist aus der Werkzeug-Antwort übertragen, nicht maschinell umgeleitet;
`NSum` meldete `Infinity::indet`, die betroffene M-Summe ist dort gegen die direkte Summe und `WynnEpsilon` auf etwa 39 Stellen
geprüft). Wahl des Autors vom 22.12.2026 (Karte „Wand mit Wärmestrom“). Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese,
Kriterien und Urteil; Bestandssuche, Rechnung und Gegenprobe Subagenten (Sonnet).

## Urteil

**Nur umbenannt (nach Wortlaut der Vorab-Regel).** a erfüllt, b nicht erfüllt, c nicht erfüllt.

- Mit zwei Temperaturen an der Wand geben β² und β nur die drei vorab markierten Identitäten: der lineare Strom durch die Summe bei
  Temperaturverhältnis γ_L ist β² (das ist die Zählform r67 mit Temperaturen statt Entropien), und bei den Verhältnissen e^(2η) bzw.
  e^η ist er tanh η = β.
- Keine andere Größe des Stroms trifft: kein Wirkungsgrad, keine Entropieproduktion, keine Wandtemperatur, keine Zählung bei fremder
  Temperatur (0 von 74, 0 von 66, 0 von 75 je Ziel). Der eine gemischte Treffer (b4) steht in einer Familie mit 58 % Zufallsanteil.
- Der Bestand trägt weder zwei Temperaturen (r10.2: dieselbe KMS-Temperatur für M und T; die ältere Aussage in v470 ist
  heruntergestuft) noch eine Stromrichtung. Die zwei gesetzten Lesarten L1 und L2 geben für (M, T) sogar entgegengesetzte Richtungen.

## Teil a: Aufbau (erfüllt, nicht blind)

- a1: q₁(γ_L) = β², q₁(e^(2η)) = q₂(e^η) = β exakt (sympy und Wolfram, Rest 0).
- a2: zwei Register mit umgekehrter Besetzung (L4) tauschen netto mit p₊² − p₋² = 1/γ_L = 0,536279361953738;
  Rückweg/Hinweg = β⁴ = 0,0911113447784630 (exakt).
- a3: Z_X(1) = 1 für T, M, P, W; −d ln Z/d(1/θ) bei θ = 1 gleich s_X; s_T = ln 2, s_M = 1,96385499609293, s_P = 2,51459390180837,
  s_W = (3/2) ln 3 = 1,64791843300216 (wie H626).
- a4: T_M/T_T ist nach L1 γ_L = 1,8647 und nach L2 1/γ_L = 0,5363, also entgegengesetzte Stromrichtung.

## Teil b: Ziele β² und β (nicht erfüllt)

Toleranz 5·10⁻⁴. Zufallsanteil: Python (20 000 Ziele, Saat 627) / Wolfram (exaktes Intervallmaß).

| Familie | Ziel | Treffer | nächster Wert, der keine Identität ist | Abstand | Zufallsanteil |
|---|---|---|---|---|---|
| b1 Strom, Wirkungsgrad | β² | nur q₁(γ_L) (Identität) | q₁(e^η) = tanh(η/2) = 0,299313 | 2,5·10⁻³ | 9,1 % |
| b1 | β | nur q₂(e^η), q₁(e^(2η)) (Identitäten) | q₂(γ_L) = 0,553283 | 3,9·10⁻³ | 6,0 % |
| b2 Wandtemperatur | β² | keiner | 1 − T_c/T_w (n = 2, r = √3) = 0,292893 | 9,0·10⁻³ | 3,7 % |
| b2 | β | keiner | w₂(γ_W/γ_M) = 0,547324 | 2,1·10⁻³ | 9,1 % / 8,8 % |
| b3 Zählung bei fremder Temperatur | β² | keiner | M: 1 − ⟨a⟩(1)/⟨a⟩(e^η) = 0,304167 | 2,3·10⁻³ | 12,4 % / 12,8 % |
| b3 | β | keiner | W: 1 − 1/Z(e^η) = 0,595789 | 4,6·10⁻² | 1,6 % / 1,5 % |
| b4 gemischt (1290 Werte) | β² | keiner | w₂(√3)/γ_L = 0,303441 | 1,6·10⁻³ | 78 % |
| b4 | β | M: (1 − 1/Z(γ_L))/cosh η = 0,548955 | derselbe | 4,5·10⁻⁴ | 58 % |

Der b4-Treffer zählt nach der Vorab-Regel nicht (Zufallsanteil weit über 1 %; bei 1290 Werten trifft fast jedes Ziel). Weitere exakte
Identitäten hat die Rechnung nicht gefunden. Keine Familie erfüllt b.

Zur Einordnung der Identitäten: q₁(r) = (r − 1)/(r + 1) mit r = γ_L ist dieselbe Funktion wie c7 aus H625 und die Zählform aus r67,
nur mit Temperaturen statt Entropien je Fläche. Unter L2 (T_X ∝ 1/γ_X) ist das wörtlich dieselbe Zahl. „Wärmestrom“ ist hier ein
neuer Name für „Differenz durch Summe“.

## Teil c: Bestand (nicht erfüllt)

- c1 (zwei Temperaturen): r10.2 gibt M und T dieselbe KMS-Temperatur; H520 gibt für statische Beobachter das Verhältnis 1. Die einzige
  Stelle mit zwei Temperaturen (`thm:hawking-triolic`, v470/10: T_H^(tachyon) = T_H^(matter)/γ_L) ist durch r01, P6 und r64/r65
  heruntergestuft. H522 (Θ_T = −Θ_M) ist eine Umbenennung von k182 mit gesetztem Register.
- c2 (Richtung): keine hergeleitete Einbahn (H488/H489 gesetzt, H312 widerlegt, H482 beide Orientierungen), kein Reservoir mit Quelle
  (r28.2(c): Reservoir angenommen).

## Zusatz d (nicht im Urteil)

Warme Seite: L1 P > M > T; L2 T > M > P > W; L4 netto von T nach M; L3 legt keine Seite fest. Bei r = 1 (L0, Bestand) sind alle
Strom- und Wirkungsgrad-Formen null, T_w/T_h = 1 und w_n hat den Grenzwert ½. **Berichtigung zur Vorab-Notiz:** dort stand für L0
„null bzw. ½“; T_w/T_h = 1 fehlte.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (exakt):** die Identitäten in a1, der Register-Austausch 1/γ_L und β⁴ in a2, der Widerspruch der Richtungen von L1
  und L2.
- **Gesetzt:** die Wand als Träger der Punktierungen (wie H626), alle Lesarten für das Temperaturverhältnis (L1–L4), die Formen des
  Stroms (Exponenten n, Wirkungsgrade), die Lage der Wand in der Mitte, die Zählung W.
- **Nur umbenannt:** Ω_M = β² als „linearer Wärmestrom durch die Summe bei Temperaturverhältnis γ_L“.
- **Rückwärts bestimmt:** nichts.
- **Nachträglich, kein Befund:** q₂(γ_L) = 0,5533 liegt 0,7 % neben β; tanh(η/2) liegt 0,8 % neben β² (schon in H626 gesehen).
  Beides außerhalb der Toleranz und bei Zufallsanteilen von 6 bis 9 % ohne Gewicht.

## Mängel und Grenzen

- Die Vorwissen-Prüfung von H626 hatte `thm:hawking-triolic` nicht genannt; hier nachgetragen, das Urteil von H626 hängt nicht daran.
- Für L3 ist nicht festgelegt, welche Seite warm ist; die Formen hängen nur von r ab.
- Die Wolfram-Ausgabe ist von Hand aus der Werkzeug-Antwort übertragen. Die Zufallsanteile sind in beiden Werkzeugen mit
  verschiedenen Verfahren gerechnet und stehen nicht im Wertevergleich.
- Kein dynamisches Modell des Stroms (Leitwert, Kopplung der Seiten); geprüft sind nur dimensionslose Formen.

## Seed-Liste

Unverändert: 6 Zahlen, 1 Bit, 8 Setzungen. P6 und Z1 bleiben gesetzt. Register v5.16.0 unverändert, OP1–OP5 offen.

## Mögliche Folgetests (nicht begonnen)

- Gleiches relatives Defizit bei δ_e und δ_ν (T-c der Liste vom 21.12.2026).
- Globale Zählung wählt k = 4 und den Drehsinn (T-a).
- Das offene System aus r28.2(c) mit der Wand als Quelle des Reservoirs (berührt c2: hätte das Reservoir eine Quelle im Modell,
  gäbe es eine Richtung).
