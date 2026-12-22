---
test: H629
blind: partial
not_blind: ["Teil a ganz (Leiter beta_k und beta < 1 aus H548/H549)", "Kern von Teil b (d(2 pi k) gibt hoechstens die Paritaet, H551 fand fuer Spin 1/2 keine k-Abhaengigkeit)", "Erwartung widerlegt oder nur umbenannt stand in der Vorab-Notiz"]
---

# Ergebnis H629 (k904): Eine globale Bedingung auf dem geschlossenen Ring wählt k = 4 nicht

**Stand:** 22.12.2026. Vorab-Notiz: `Vorab_H629_Globale_Zaehlung_k4.md` (Commit 13709c3, vor der Rechnung, unverändert). Rechnung
`k904_test_h629.py` (Ausgabe `k904_out.txt`, 16 PASS, 1 FAIL), Bestandssuche `k904_bestand.txt`, Gegenprobe `k904b_gegenprobe.wl`
(Ausgabe `k904b_out.txt`), Commit 6359660.
Modell: Hypothese, Kriterien und Urteil Claude Fable 5.2 (Cloud-Thread); Bestandssuche, Rechnung und Gegenprobe Subagenten
(Claude Sonnet 5.6) und Wolfram (MCP).

**Urteil: nur umbenannt nach Wortlaut der Vorab-Regel** (a erfüllt, b nur bedingt erfüllt, c nicht erfüllt, d und e nicht erfüllt). In
der Sache ist der Befund negativ: die einzige Auswahl mit kleinstem Element 4 gilt nur ohne Monodromie, und H551 hat die Monodromie als
d(±π) festgelegt. Die Zählgleichung auf dem Ring trifft keine ganze Zahl. Seed-Liste: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Was gerechnet wurde

Kette: K·L = 2πk + s·τ₀, cos τ₀ = −7/11, c = τ₀/2π = −0,3597811009962282589, β_k,s = 2/(k + s·c).

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| β, s = +1 | 3,124 | 1,219 | 0,7575 | 0,5494175 | 0,4310 | 0,3546 | 0,3012 | 0,2618 |
| β, s = −1 | 1,471 | 0,8475 | 0,5953 | 0,4587 | … | | | |

Holonomie eines Umlaufs H = M·N·d(2πk + s·τ₀) in Spin 2j = 1…4, mit N ∈ {1, d(−s·τ₀)} und M ∈ {1, d(+π), d(−π)}, in fünf Fassungen
(V1 ein Umlauf, V2 geschlossener Lift auf S³ mit zwei Umläufen, V3 Blatt-Zeile n = 2k, V4 Winkel verdoppelt, V5 Winkel halbiert), je
mit den Bedingungen „H = 1“, „H = Phase · 1“, „H in der von d(π) erzeugten Gruppe“ und den entsprechenden auf dem Paarraum: 960
Bedingungen, k = 1…8, beide Drehsinne.

Zählgleichung auf dem Ring Σ_n g·exp(−2πγ·a_n) = 1 mit ν_n = |n + s·c|/(k + s·c), Flächen A1 bis A3, g ∈ {1, 2}, n ∈ ℤ oder ℕ₀,
Ziel γ_T, γ_M, γ_P: 36 Gleichungen je Drehsinn, Unbekannte k reell in (0,5; 12].

## Kriterien

- **a erfüllt (nicht blind).** β < 1 lässt für s = +1 genau k ≥ 3 zu, für s = −1 genau k ≥ 2 (exakt, c ∈ (−½, −¼), τ₀/π irrational
  nach Niven).
- **b nur bedingt erfüllt.** 68 der 960 Bedingungen hängen von k ab, 56 davon nur über die Parität, 12 über k mod 4 (alle Mengen haben
  in k die Periode 4). Der geschlossene Lift auf S³ (V2) hängt nie von k ab, „H in der von d(π) erzeugten Gruppe“ ebenfalls nie.
  Eine Teilmenge der k ≥ 3 mit kleinstem Element 4 wählen 14 Fälle (12 ohne die Dublette V3 = V1), **alle** nur bei M = 1 und
  N = d(−s·τ₀):
  - ein Umlauf, H = 1, Spin ½ oder 3/2: k gerade;
  - Winkel halbiert (V5), H = 1, Spin ½ oder 3/2: k ≡ 0 mod 4, also {4, 8}.
  Mit M = d(+π) wird aus {4, 8} die Menge {3, 7}, mit M = d(−π) die Menge {1, 5}; bei N = 1 ist jede Menge leer (τ₀ bleibt stehen).
  Keine Auswahl bleibt unter allen sechs M- und N-Wahlen bestehen (Prüfzeile b.3 FAIL nach Wortlaut „erfüllt“, b.4 PASS „bedingt“).
  Zusatz: das Bild auf dem Paarraum in der Gruppe ⟨σ_x, σ_z⟩ bis auf Phase (Exponent 2) hängt nicht von k ab.
- **c nicht erfüllt (blind).** s = +1: 36 Wurzeln in 36 Gleichungen (Summe monoton in k, höchstens eine Wurzel); s = −1: 20 Wurzeln.
  Kein Treffer bei 4. Am nächsten liegen A3, g = 1, ℕ₀, γ_P mit k* = 3,3077 (s = +1) und 3,4984 (s = −1). Kontrolle 1: keine Wurzel
  liegt innerhalb 10⁻³ einer ganzen Zahl 1…11 (nächste: A2, g = 1, ℤ, γ_P mit 1,99384). Kontrolle 2: von 2000 zufälligen c hat kein
  Satz einen Treffer bei 4, 96 Sätze (4,8 %) einen bei 1 oder 2.
- **d nicht erfüllt (blind).** Die Mengen aus b sind für beide Drehsinne gleich; c hat keine ganzzahligen Treffer. Zusatzlesart
  (nicht Teil des Kriteriums): eine Gleichung hat nur für s = −1 eine reelle Wurzel mit β < 1 (A2, g = 1, ℕ₀, γ_M: k* = 1,932; für
  s = +1 k* = 2,011 mit β > 1), keine ganze Zahl.
- **e nicht erfüllt (Stichwortsuche).** e1: keine Stelle verlangt die Eindeutigkeit eines Zustands nach einem Umlauf als Bedingung der
  Kette; H549 hat die Fassung ohne Monodromie geprüft und verworfen, H545 verlangt Eindeutigkeit nur für die Koeffizienten des
  Operators. e2: keine Zählgleichung über Ringmoden im Bestand. e3: „kleinstes k“ steht nur gesetzt oder nachträglich (H354, k793,
  k795, H559).

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (exakt, zwei Werkzeuge):** Holonomie-Bedingungen sehen k höchstens mod 4, und nur dort, wo ein halber Umlauf gezählt
  wird; über den geschlossenen Lift auf S³ sehen sie k gar nicht. Der Grund: d(2πk) = (±1)^k und d(πk) durchläuft die vier Elemente
  1, d(π), −1, d(−π). „k ≡ 0 mod 4“ heißt also „der halbe Umlauf der Kräuselung ist ohne Monodromie die Einheit“.
- **Nur umbenannt:** Die Auswahl {4, 8} ist die Wahl M = 1 (keine Monodromie) zusammen mit „halber Umlauf zählt“ unter anderem Namen.
  Im Bestand wirkt die Monodromie als d(±π) (H551); mit ihr gibt dieselbe Bedingung k = 3 oder k = 1, 5. Die Ordnung 4 kommt aus
  d(π) auf dem Strang (d(π)² = −1), nicht aus der Klein-Gruppe, die Exponent 2 hat.
- **Gesetzt:** die Ring-Zählgleichung als Familie (Flächen, Gewichte, Bereich), die Lesarten von L(2,1) (V3 bis V5; die Vorab-Notiz
  hatte sie nicht eindeutig festgelegt), der Ersatz ⟨σ_x, σ_z⟩ für die Klein-Gruppe auf dem Paarraum.
- **Nachträglich, kein Befund:** {4, 8} lässt mit β < 1 auch k = 8 zu (β = 0,2618); „genau k = 4“ bräuchte weiter „kleinstes k“.
- **Rückwärts bestimmt bleibt:** k = 4 und s = +1 (m_W-Fenster bzw. gesetzte Minimalität, H540).

## Mängel der Vorab-Notiz

- d(θ) = exp(θ·i/2) geschrieben, k820 rechnet mit exp(−θ·i/2); gerechnet wurde mit k820, die Bedingungen ändern sich dadurch nicht.
- L(2,1) war nicht eindeutig festgelegt („halbe Faser bzw. Blatt-Zeile“); der Subagent hat drei Fassungen gerechnet und benannt.
- Die Klein-Gruppe ist auf dem Paarraum im Bestand nicht definiert; der Ersatz ist offen vermerkt.
- „Bedingt erfüllt“ ließ offen, ob eine leere Menge bei der anderen Wahl als „Gegenteil“ zählt; gelesen als „gilt nur bei bestimmter
  Wahl“.
- Die Ring-Zählgleichung ist eine endliche, von mir gewählte Familie; „keine Zählung trifft“ gilt nur für sie.

## Werkzeuge und Prüfungen

Python (sympy exakt, mpmath dps 30, numpy Saat 629), Wolfram über MCP (a und b exakt, 56 Wurzeln mit FindRoot). 84 gemeinsame Werte
ohne Abweichung in den ausgegebenen Stellen; `vergleich.json` mit 52 Einträgen. Die Wolfram-Ausgabe ist aus dem Werkzeug von Hand
übertragen. Warnungen: `Symbol::undefined2`, `General::munfl` (Unterlauf winziger Summenterme), `General::messages`. Nicht geprüft:
Zufallskontrolle in Wolfram und für s = −1, Wurzeln außerhalb (0,5; 12], Paarraum für Spin über ½; die Bestandsstellen sind per
Stichwort gefunden. Frame und Versatz: rahmenfreie Algebra, das m_W-Fenster ging in kein Kriterium ein; die drei Zählungen (M, T, P)
standen als Ziele in der Familie, keine trifft.

## Folgen

- Restannahmen der Wandkette unverändert: Auswahl k = 4 (Fenster), Drehsinn H540 (Fenster). Register v5.16.0 unverändert, OP1–OP5
  offen. Seed-Liste: Zahl gleich.
- T-a der Bestandsaufnahme vom 21.12.2026 ist damit in der Form „Eindeutigkeit von Zuständen“ und „Zählgleichung über Ringmoden“
  geprüft. Nicht geprüft ist eine Zählung über die sechs (1,1)-Kopien oder über die Fläche der Wand.

## Folgetests (Vorschläge, nichts vergeben)

- Gibt es im Bestand einen Grund, dass der **halbe** Umlauf (Blattwechsel) ohne Monodromie schließen muss? (Das wäre e1 für V5.)
- Welches Defizit gilt im Re-Sektor (aus H628).
- Wand als Quelle des Reservoirs (r28.2(c)).
