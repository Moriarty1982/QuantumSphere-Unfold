# Ergebnis H530: Der Weg zu e₈ wird als Takt erst gewählt, wenn die besseren gewöhnlichen Wege gesperrt sind; ein WKB-Gesetz zeigt sich nicht

**07.12.2026. Vorab-Notiz `Vorab_H530.md` (Commit d4cd17e). Skript `k762_tunnel_e8_h530.py` → `k762_out.txt`; Gegenprobe Wolfram `k762b_gegenprobe.wl` →
`k762b_out.txt`; Nachträge `k762c_nachtrag.py` → `k762c_out.txt` und `k762d_regel_min.py` → `k762d_out.txt`. Status: K1, K2, K3 erfüllt ⇒ trägt (nach Vorab-Regel,
mit den Einschränkungen unten).**

## Kontrollen
- Ohne Takt 122 Treffer, Median t₀ 2,404 (H514). Fester Takt W₉: Median 4,149 (H529: 4,15). W_k orthogonal, W_k e₀ = e_k für k = 1–15.
- Propagator auf dem Gitter (Schritt 0,002) gegen direkte Integration: t₀ bis 8,4·10⁻⁷.
- Wolfram (NDSolve, 30 Stellen), Treffer 0, alle gewöhnlichen Wege gesperrt: J ändert sich am Takt W₈ nicht (0,00444836 vor und nach), ohne Takt t₀ = 2,3785, mit W₈
  t₀ = 3,33591 (Python 3,33598; Abstand 7·10⁻⁵, weil Python den Takt auf den nächsten Gitterpunkt legt). Wahl gleich.
- **Fehler im Hauptskript, berichtigt:** Die Zeile „M, Regel min“ in `k762_out.txt` hat die Regel nicht übergeben und ist die Hauptregel noch einmal. Die Nebenregel
  steht richtig in `k762d_out.txt`.

## Ergebnis (M-Lesart, Δ = π/2, Wahlregel „J am nächsten Takt“)
| gesperrte gewöhnliche Wege n | 0 | 7 | 11 | 13 | 14 |
|---|---|---|---|---|---|
| h₈ (Läufe, die W₈ wählen) | 0,000 | 0,115 | 0,341 | 0,719 | 1,000 |
| Median Gewinn in W₈-Läufen | – | 0,23 | 0,11 | 0,94 | 0,98 |
| Median t₀ mit / ohne W₈ (k762c) | 8,00 / 8,00 | 8,00 / 8,00 | 8,00 / 7,62 | 3,43 / 3,29 | 3,39 / 2,40 |

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K1 | h₈(14) = 1,00, Median Gewinn 0,98 | ≥ 0,25 und ≥ 0,5 | erfüllt |
| K2 | h₈(0) = 0,000 | ≤ 0,05 | erfüllt |
| K3 | 0 → 0,12 → 0,34 → 0,72 → 1,00 | nicht fallend, +0,20 | erfüllt |

**Urteil: trägt.** Sind alle 14 gewöhnlichen Wege offen, wählt die Regel W₈ in keinem Lauf. Je mehr gesperrt sind, desto öfter kommt W₈ an die Reihe; sind alle zu,
wählt jeder Lauf W₈, und J bleibt im Median um 0,98 länger positiv (2,40 → 3,39).

Robust (nicht im Urteil): Schwelle 0,5·cosh η = 0,598 und 0,5·γ_L = 0,932: Urteil gleich. Nebenregel „größtes Minimum“ (k762d): h₈ 0 / 0,11 / 0,45 / 0,73 / 1,00,
Urteil gleich. Δ = π/4: h₈ 0 / 0,40 / 0,78 / 0,99 / 1,00, Gewinn bei n = 14 5,6 (J bis 8), Urteil gleich.

## Einschränkungen (wichtig für die Lesart)
- **W₈ ist nicht der letzte Ausweg, sondern ein mittlerer.** Am ersten Takt liegt W₈ unter den 16 Optionen auf Rang 5 bis 11 (Median 8), nie unter den besten vier,
  aber immer vor „kein Takt“ (k762c, Punkt 3). Er wird also gewählt, sobald seine besseren Konkurrenten gesperrt sind, nicht erst wenn alle zu sind (n = 7: 11 %).
- **Die Wortlänge spielt in der Wahl keine Rolle.** Die Regel kennt keine Kosten; der Rang von W₈ kommt aus dem Lauf (W₈ ändert J am Takt nicht, weil e₀ und e₈ beide τ = 0
  haben, und wirkt nur über die verschiedenen Kopplungsmuster von e₀ und e₈). Dass W₈ das längste Wort ist (16 gegen 6), erklärt hier nichts.
- **Die Wahlregel und Δ sind gesetzt.**
- **Stetige Sperrung zeigt das Gegenteil** (Nebenbefund, Wortlaut des Koordinators): Mit allen Kanten offen braucht der Lauf die Kanten von e₈ (t₀ 2,40 gegen 1,19 ohne).
  Sperrt man die Kanten oben–unten, wird e₈ zum Abfluss: mit e₈ offen fällt J bei 7,14, mit e₈ zu bleibt J bis 8 positiv (Gewinn −0,86; mit auch e₀ gesperrt −4,07).
  Der Durchsatz über e₈ bleibt in allen Stufen gleich (Φ₈ ≈ 0,65). Als stetige Kopplung läuft der e₈-Weg also immer mit; das Tunnelbild trägt nur in der Takt-Form.

## WKB-Teil (Nebentest W)
Bei allen gewöhnlichen Wegen gesperrt wählt jeder Lauf die Teildrehung R₈(α) = exp(α X₈) für jedes α = jπ/16 (h = 1). **Kein exponentielles Gesetz** (WKB-Form nach
Vorab nicht vorhanden): Die Regel nimmt jede Drehung, die besser ist als nichts, eine Häufigkeit, die mit S_E fällt, entsteht nicht. Zur Wortlänge: W₈ (16) wird bei
offenen Wegen nie gewählt, die W_k (6) zusammen immer; ein Gesetz lässt sich aus zwei Längen nicht prüfen. Coleman-Bounce (Λ) nicht gerechnet.

## Frame und Versatz
- Rechen-Frame M; alle Messgrößen sind Anteile oder Zeitdifferenzen im selben Lauf (keine Übersetzung nötig). Mit cosh η und mit γ_L skalierte Schwelle: Urteil gleich.
- **T-Lesart (Besetzungsumkehr, Weg über J_B):** 71 Treffer, Median t₀ 1,91, größtes t₀ 2,03. Bei Δ = π/2 kommt der erste Takt (2,07) nach jeder Nullstelle: keine Wahl,
  die Messgrößen sind leer (nicht „nie gewählt“). Nachträglich mit Δ = π/4 (erster Takt 1,29): h₈ 0,014 / 0,18 / 0,59 / 0,69 / 1,00, Gewinn bei n = 14 6,1. Dasselbe Muster
  wie in M; die Kriterien wären erfüllt. Der Unterschied M/T liegt im Zeitpunkt (in T ist der Lauf kürzer), nicht im Muster.
- Weg über D_MT und der Weg aus R: im Sonden-Lauf nicht definiert, offen, nicht gerechnet.
- Kein Datenvergleich (OP5 ohne Messzahl).

## Nachträglich (nicht Teil des Urteils)
- **Die Wahlregel hält den Zeitpfeil.** Mit allen Wegen offen bleibt J bei Δ = π/2 in 59 % der Treffer bis t = 8 positiv (Median t₀ 8,0; der feste Takt W_k in H529:
  0 %). Das beantwortet die offene Frage aus H529 („Takt nach einer Regel“) teilweise, mit gesetzter Regel. Eigener Test nötig.
- **Teildrehung um 45°.** Allein (alle gewöhnlichen gesperrt) hält R₈(α) J bei α = 5π/32 … 9π/32 in 61–71 % bis 8 (Median t₀ 8), bei α = π/2 (W₈) in 0 %,
  bei α ≤ 3π/32 in 0 % (k762c, Punkt 5). Das Fenster liegt um α = π/4, also bei der halben Drehung e₀ → e₈ (Kern bei 45°, H290/H380). Nur Beobachtung.

## Lesart
Marcs Vermutung trägt in der Takt-Form: Die Drehung e₀ → e₈ wird nie gewählt, solange die gewöhnlichen Drehungen offen sind, und wird mit jedem gesperrten Weg
häufiger. Sie ist aber kein „teurer, seltener“ Weg im Sinn von WKB, sondern ein mittelguter, den vier bis zehn gewöhnliche Wege immer schlagen. Als stetige Kopplung
läuft e₈ immer mit. Instanton-Sprache ist damit Lesart, kein Befund.

## Seed-Liste
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Wahlregel und Δ sind gesetzt und nicht in die Liste aufgenommen. Register v5.12.0 unverändert, OP5 offen
(J beschränkt, Λ Eingabe).
