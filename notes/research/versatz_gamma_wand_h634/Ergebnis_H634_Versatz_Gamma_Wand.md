---
test: H634
blind: partial
not_blind: [Teil a (z aus k908 bekannt), Teil b (E4 aus H492/H494), Erwartung zu Teil c (π/12 − 2/9 liegt näher), Teil e (H632 d)]
---
# Ergebnis H634 (k909): Ist der Versatz des Im-Sektors gleich γ(½ ln 3)/6?

**Stand:** 22.12.2026. Vorab-Notiz `Vorab_H634_Versatz_Gamma_Wand.md` (Commit 7262b88, vor der Rechnung). Rechnung und
Gegenprobe Commit 3c01eb2. Wahl des Autors vom 22.12.2026.

## Urteil

**Widerlegt nach Wortlaut der Vorab-Regel** (a, c, d und e nicht erfüllt). Die in H633 nachträglich gesehene Nähe
Z3 ≈ γ_W/6 ist bei ernst genommener Genauigkeit keine: mit K = ⅔ liegt sie 5065σ neben Z3, und ein näherer Kandidat
desselben Katalogs (π/12 − 2/9) steht dazwischen. Mit freiem r² ist die Gleichung nur H102 mit ½ ln 3 (E4), also bekannt.

## Zahlen

**a (nicht erfüllt, nicht blind).** x_W = 0,0395793046, Z3 = 0,0395773407 ± 3,9·10⁻¹⁰, z₁ = −5064,7. Massenverhältnisse aus x
mit K = ⅔ (Zug; relative Abweichung):

| x | m_μ/m_e | m_τ/m_e | m_τ/m_μ |
|---|---|---|---|
| x_W = γ_W/6 | −5064σ (−1,1·10⁻⁴) | −1,55σ | +0,62σ |
| x_Z = γ_Z/6 | −29607σ (−6,4·10⁻⁴) | −11,2σ | +1,55σ |
| x_9 = π/12 − 2/9 | +452σ (+9,8·10⁻⁶) | +0,61σ | +0,42σ |

**b (kein Kriterium, nicht blind).** Freies r²: G2 = 0,0395746259 ± 6,3·10⁻⁶, z₂ = −0,75; m_τ = 1776,997 MeV (+0,75σ). Die
H102-Lösung mit γ_W verlangt K − ⅔ = +1,6·10⁻⁶, der freie Fit an die drei Massen gibt −2,2·10⁻⁶.

**c (nicht erfüllt).** Katalog: 267 Versuche, 221 verschiedene Werte, 13 im Intervall [0,035; 0,045]. Im Fenster
w = 1,96·10⁻⁶ um Z3 liegen N = 2 Kandidaten; der nächste ist π/12 − 2/9 (−1,75·10⁻⁷), nicht x_W. Nullmodell p = 0,0044 (exakte
Fensterabdeckung in Wolfram 0,0047), mit Bonferroni über alle 221 Werte 0,087. Die Bedingung „x_W ist der nächste Kandidat“
ist nicht erfüllt. Für G2 (Fenster 4,7·10⁻⁶): N = 2, p = 0,0106.

**d (nicht erfüllt, mit Mangel).** Das volle Modell mit einer Zahl x und ohne Anpassung von ρ und δ trifft die
Massenverhältnisse für kein x der Liste: m_μ/m_e liegt um +9,8 % (Variante V_M, K = ⅔ auf M) bzw. +13,6 % (V_C, ρ = 1)
daneben, m_τ/m_μ um −0,8 % bzw. −0,6 %. Die vier x unterscheiden sich darin kaum. Das volle Modell trifft m_μ/m_e bei
x_M = 0,0413878 (V_M, dort m_τ/m_μ +0,43σ) bzw. 0,0420996 (V_C, dort +104σ); beide liegen weit von x_W (+1,8·10⁻³ und mehr).

**e (nicht erfüllt).** Keine Bestandsstelle liest den Versatz an der Wandtiefe (`k909_bestand.txt`; H281/H282 verbinden φ und
β anders: „φ senkt β in jeder zulässigen Auslese“). Mustergestützte Suche, nicht alle Treffer gelesen.

## Was das heißt

- Die Nähe aus H633 entstand durch einen zu großen Fehler (σ_φ = 1,6·10⁻⁶ gehört nicht zu Z3). **Berichtigung zu H633:** der
  Zug der Lesart L2 ist mit dem richtigen Fehler −29620 (Zählwert) und −5065 (½ ln 3), nicht −7,18 und −1,23. Das Urteil von
  H633 („nur umbenannt“) bleibt, der Satz „mit ½ ln 3 liegen L1, L2 und L4 innerhalb“ gilt nur für L1 und L4.
- Wer x = γ/6 will, muss K = ⅔ aufgeben (freies r²). Dann ist es H102, und der Unterschied zwischen Zähl- und Wandwert liegt
  allein im m_τ-Zug (+2,27σ gegen +0,75σ), wie in H494 und H632.
- Jede Gleichung für den Versatz bei K = ⅔ muss auf 4·10⁻¹⁰ stimmen. Kein Kandidat des Katalogs tut das; der beste
  (π/12 − 2/9) liegt 452σ daneben.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet:** nichts Neues; die Zahlen sind Auswertungen.
- **Gesetzt:** Katalog (aus H494), Fenster, Nullmodell, die zwei Varianten des vollen Modells in d.
- **Nachträglich, kein Befund:** x_M der Variante V_M (0,0413878) liegt 3,0·10⁻⁶ neben dem Fixpunkt x_S = 0,0413848 aus
  H496/H631; nicht geprüft, bei einer Variante von zwei.

## Mängel der Vorab-Notiz

- Teil d war unterbestimmt: „Bau wie k525/k906“ legt ρ und δ nicht fest (dort an die Massen angepasst). Ohne Anpassung liegt
  das Modell um Prozente daneben, mit δ aus der H496-Kubik fällt P heraus und d wird zu a. Teil d trennt also nichts.
- In c stand π/12 − 2/9 im Katalog und war als näher bekannt; „nächster Kandidat“ war für Z3 nicht erreichbar.
- „Nötiges K − ⅔“ hatte zwei Lesarten (beide berichtet).
- Lehre: den Fehler einer Größe an ihrer Definition ablesen, bevor eine Nähe als Kandidat auf eine Karte kommt.

## Prüfungen und Grenzen

Python `k909_test_h634.py` (`k909_out.txt`): a FAIL, c FAIL, d FAIL. `tools/krypto/krypto_scan.py chance` für die
Bonferroni-Zahl (anderes Nullmodell: alle 221 Werte im Zielbereich). Wolfram-Gegenprobe (`k909b_out.txt`): a, b, Katalog, N, d
und x_M unabhängig; im ersten Lauf war x_M fehlerhaft und wurde in einem zweiten Lauf neu gerechnet, die korrigierte Datei
lief nicht noch einmal als Ganzes. 52 Werte in `vergleich.json`, größte relative Abweichung 1,4·10⁻¹⁰. Nicht in Wolfram: die
Zufallsziehung (dort exakte Abdeckung), die Kubik-Kontrolle, Teil e. Messwerte wie in k525/k527, nicht neu am Original geprüft.

## Seed-Liste

Zahl gleich: 6 Zahlen, 1 Bit, 8 Setzungen. Z3 bleibt Messzahl. Register v5.16.0 unverändert, OP1–OP5 offen. Der Strang φ ruht
weiter.

## Mögliche Folgetests

- Wirkt γ_M als Drehwinkel im Im-Sektor (das fehlende Stück d3 aus H633)?
- JUNO-Vorhersage für R vorab festschreiben (H630/H631).
- Wand als Quelle des Reservoirs (r28.2(c)).
