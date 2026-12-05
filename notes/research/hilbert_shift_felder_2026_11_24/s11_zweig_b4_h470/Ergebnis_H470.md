# Ergebnis H470 · Ist die Zweig-Rolle von S11 (σ_Re = σ_Im) dieselbe Wahl wie die relative Orientierung in B4?

Datum 05.12.2026. Vorab: `Vorab_H470.md` (Commit 9dd437b4, vor der Rechnung, unverändert; Kriterien und Urteilsregel nicht geändert). Rechnung `k700_s11_b4_h470.py` → `k700_out.txt` (Python, 29 s; importiert per exec ohne deren Ausgaben k691, darüber k690, k689, k664 usw.; die Prüfgleichung von H378 ist aus `k606_zweig_lage.wl` (`sl`) nach Python übertragen und gegen die Zahlen aus `k606_out.txt` kontrolliert, Abweichung ≤ 3·10⁻¹¹). Gegenprobe `k700b_gegenprobe.wl` → `k700b_out.txt` (Wolfram, exakt, 9 Aufrufe je < 60 s, Definitionen = k606 ohne `N`).

**Bezeichnung (wichtig).** *σ_X* (H378, Vorab) ist das Vorzeichen des Wörterbuchs in der Prüfgleichung [Y,Y] = σλ(2G)Y, σ_X := sign(σλ) mit σλ aus k606 `sl`; in H460/H461 heißt dieselbe Größe σ_P. *ε_X* (H461) ist der Drehsinn der Phasen an den Richtungen des Tripels (in k691 dort „σ_Re = ε_R, σ_Im = ε_I“ genannt, hier zur Unterscheidung ε_X). σ_rel = ε_R·ε_I. Felder: u(2π(ε m + j)/3 − s·δ, n_m); ε = −1 und j laufen zusammen alle 6 Bijektionen der Kopien (H378 D), s ist das Zeitvorzeichen (S6: s = +1).

## Urteil

**widerlegt** (Vorab-Notiz vor der Rechnung; teilweise nicht blind). Der Urteilsvorschlag wird übernommen. K1 erfüllt in der Form „Unabhängigkeit“: In allen 100 800 Zeilen gilt σ_X = ℓ·s·sign(sin 6δ_X) (Python 8·10⁻¹⁵, Wolfram symbolisch exakt); der Drehsinn ε_X und die Klasse j gehen nicht ein. K2 verletzt: σ_Re·σ_Im = σ_rel gilt in genau 50 % der 161 280 Paarzeilen; das Produkt hängt nur an s_R·s_I·sign(sin 6δ_Re)·sign(sin 6δ_Im), also am Re-Zweig π/6 ∓ φ, nicht an σ_rel. K3 verletzt: Unter B4 (Z01, ein g, j = 0), S6 und S8 sind beide Re-Zweige mit σ_rel = +1 verträglich; π/6 − φ folgt nur aus σ_Re = σ_Im selbst (Zweig-Rolle von S11) oder aus den Daten. K4: reelle Form unter B4 nicht erzwungen (H414 bestätigt; neu nur: Z01 hat bei den Datenwerten keine antilineare Selbstsymmetrie A∘K, 0 von 1344).
Befund: Die „gleiche Orientierung beider Sektoren“ aus H378 (Vorzeichen des Wörterbuchs in der Prüfgleichung, σ_X) und die relative Orientierung aus H461 (Drehsinn ε_X) sind verschiedene Größen; die Hypothese setzte sie wegen gleicher Bezeichnung σ gleich (Namenskonflikt, im Ergebnis ε_X für den Drehsinn). S11 behält beide Rollen; B4 enthält die Zweig-Rolle nicht.
Hergeleitet: σ_X = ℓ·s·sign(sin 6δ_X), Unabhängigkeit von ε_X und j. Gesetzt: S11 (beide Rollen), B4. Nachträglich: Zusatzlesart „Sektor als Ganzes konjugiert“ (s_X = ε_X) gibt die Gleichheit nur am Zweig π/6 − φ (zirkulär); Zuordnung D₃-ε ↔ s in H413 nur gelesen.
Seed-Liste **gleich** (6 Zahlen, 1 Bit, 8 Setzungen).

## Urteilsvorschlag (Regel der Vorab-Notiz): widerlegt
K2 ist verletzt: σ_Re·σ_Im und σ_rel sind verschiedene Größen. Auch K3 ist nicht erfüllt. S11 bleibt mit beiden Rollen. Das Urteil legt der Autor fest (ich lege keines fest).

- **K1 (Beziehung σ_X ↔ ε_X exakt je Sektor): formal erfüllt, aber der Inhalt der Beziehung ist die Unabhängigkeit.** In allen Zeilen gilt exakt σλ = 2·ℓ·sin(6 s δ) und Rest² = cos²6δ (ℓ = +1 Lage N, −1 Lage G), also σ_X = ℓ · s · sign(sin 6δ_X), **ohne ε_X und ohne j**. Python: 100 800 Zeilen (1344 N + 336 G Tripel × 5 δ-Werte × ε = ±1 × j = 0,1,2 × s = ±1), max. Abweichung 8·10⁻¹⁵. Wolfram exakt: symbolisch in δ für 4 Konfigurationen × alle 12 Zeilen (ε, j, s) Abweichung 0; bei δ = π/12 für alle 1344 N und alle 336 G Konfigurationen, ε = ±1, Abweichung 0.
- **K2 (σ_Re = σ_Im ⇔ σ_rel = +1 in allen Zeilen, ohne Zusatzlesart): verletzt.** Gleiches Tripel in beiden Sektoren, 161 280 Paarzeilen: σ_Re·σ_Im = σ_rel in genau 50,00 % (80 640). Beide Werte von σ_rel treten bei jedem Wert von σ_Re·σ_Im und in jeder Lage und an beiden Re-Zweigen gleich oft auf (Tabellen B2/B3). Wolfram exakt: das Produkt der σλ ist 4·cos6x·sin6x (Zweig π/6 − x) bzw. −4·cos6x·sin6x (Zweig π/6 + x) für alle vier (ε_R, ε_I), also unabhängig von σ_rel.
- **K3 (Zweig π/6 − φ aus B4, S6, S8 ohne die Zweig-Rolle von S11): nicht erfüllt.** B4-Zeile Z01 (ε_R = ε_I = +1, j = 0) mit S6 (s = +1): an beiden Zweigen σ_rel = +1, Kopplung |W[G]| = 3/2, Bahn besteht (Rest ≤ 2·10⁻¹⁶). Nur das Vorzeichen von σ_Re ändert sich (σ_Re·σ_Im = +1 bei π/6 − φ, −1 bei π/6 + φ). Der Zweig wird nur durch die Gleichsetzung σ_Re = σ_Im selbst gewählt, das ist die Zweig-Rolle von S11. Im k664-Modell trifft x = +φ (Re-Phase aus π/6 − φ) die Daten (Basis, sin δ_CP = −0,97989), x = −φ (Zweig π/6 + φ) gibt „keins“; das ist die gemessene Eingabe φ und die Positivität (H245/H413), nicht B4, S6 oder S8.
- **K4 (Kontrolle, zählt nicht für „trägt“): reelle Form unter B4 nicht erzwungen (H414 bestätigt).** Auf der Feldebene hat die Z01-Konfiguration bei den Datenwerten und beim Baum keine antilineare Selbstsymmetrie A∘K (0 von 1344 Automorphismen, kleinster Rest 0,59 bzw. 0,52), die Kontrollen δ = 0 und δ = π/6 haben genau eine (Rest 10⁻¹⁶). Die B4-Optionen (ε, j, t) sind lineare Abbildungen (H460 K1: Umbenennen k → −k ist ein G₂-Automorphismus). Die Aussage über die Brannen-Form G = 1 am Träger ist damit nicht neu hergeleitet, sondern aus H414 K1–K3 und H413 K2 übernommen.

## Befunde je Teil

| Teil | Befund |
|---|---|
| A | σλ = 2ℓ sin 6sδ in allen Zeilen, ε-, j- und tripelunabhängig (Streuung 7·10⁻¹⁶; ε = ±1 gleich bis 10⁻¹⁴). σ_X hängt nur an Lage ℓ, Zeitvorzeichen s und Winkel δ (Tabelle A2: je (Lage, δ, s) ein Wert, für ε = +1 und ε = −1 gleich; δ ∈ {π/12 − φ, π/12, π/6 − φ, π/6 + φ, 0,3}). |
| B | σ_Re·σ_Im = s_R·s_I·β_Re·β_Im mit β = sign sin 6δ (ℓ kürzt sich). Der Faktor zwischen beiden Größen ist F = s_R s_I β_Re β_Im ε_R ε_I (Tabelle B4: konstant je (Zweig, s_R, s_I, σ_rel)). Bei S6 (s_R = s_I = +1) bleibt β_Re·β_Im: +1 am Zweig π/6 − φ, −1 am Zweig π/6 + φ; σ_rel nimmt beide Werte an. Gleichheit gilt in der Hälfte der Zeilen. |
| C | Z01 (ε = +, j = 0, s = +): σ_Re = σ_Im = ℓ am Zweig π/6 − φ (Produkt +1), σ_Re = −σ_Im am Zweig π/6 + φ (Produkt −1); Kopplung und Bahn an beiden Zweigen gleich. B4/S6/S8 wählen keinen Zweig. |
| D | Keine antilineare Selbstsymmetrie A∘K der Z01-Felder bei den Datenwerten. Reelle Form wird von B4 nicht erzwungen (H414). |

## Zusatzlesart (nachträglich) und warum sie nichts rettet
Nur eine Zusatzlesart lässt σ_X von ε_X abhängen: „ein Sektor wird als Ganzes konjugiert“, K auf einem Sektor allein, (ε, s) ↦ (−ε, −s), also s_X = ε_X. Dann ist σ_X = ℓ·ε_X·β_X, und σ_Re·σ_Im = σ_rel·β_Re·β_Im. Die Gleichheit mit σ_rel gilt dann genau am Zweig π/6 − φ (β_Re = β_Im) und am Zweig π/6 + φ gilt das Gegenzeichen (Tabelle B6: 3360 Zeilen je Fall). Die Gleichsetzung gelingt also nur, wenn der Zweig schon gewählt ist: zirkulär. Das passt zu H413 K1 (Positivität im Im-Sektor wählt den Datenzweig bei 18 von 36 Darstellungswahlen, genau ε_Re = ε_Im in der D₃×D₃-Lesart des Brannen-Winkels): Dort ist ε das Vorzeichen des Brannen-Winkels (δ ↦ ±δ + 2πk/3), im Feldbild also das Zeitvorzeichen s des Versatzes, nicht der Drehsinn der Phasenfolge. Diese Zuordnung (D₃-ε ↔ s) ist hier nur gelesen, nicht in einer eigenen Rechnung hergeleitet.

## Hergeleitet, gesetzt, nachträglich
| Aussage | Status |
|---|---|
| σλ = 2ℓ sin 6sδ, Rest² = cos²6δ, ε- und j-unabhängig, alle 1680 Konfigurationen | **hergeleitet** (Python 100 800 Zeilen; Wolfram exakt symbolisch und für alle Konfigurationen bei π/12) |
| σ_Re·σ_Im = s_R s_I β_Re β_Im, unabhängig von σ_rel; Gleichheit in 50 % | **hergeleitet** (Python 161 280 Zeilen; Wolfram exakt) |
| Zweig unter B4, S6, S8 nicht gewählt | **hergeleitet** (Z01 an beiden Zweigen) |
| σ_Re = σ_Im als Zweigregel | **gesetzt** (S11, Rolle Zweig), unverändert |
| „ein g“, t, j (B4) | **gesetzt**, unverändert |
| Zusatzlesart s_X = ε_X (K auf einem Sektor) und Deutung D₃-ε ↔ s | **nachträglich**, nicht eigens hergeleitet |
| K4: G = 1 nicht erzwungen | übernommen aus H414/H413; nur der Feldebenen-Test (A∘K) neu gerechnet |

**Nicht blind:** Dass σ_P ε-unabhängig ist, war aus H378 D (alle 6 Bijektionen gleiches σλ) und H460 B2 (Prüfgleichung trennt σ nicht) vorhersehbar. Blind waren die Abzählungen über alle Konfigurationen und Zweige, der Faktor F und der Z01-Zweigtest.

## Seed-Liste
Nicht angefasst. **Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen; S9 seit H468/H469 gestrichen).** S11 behält beide Rollen (Zweig und reelle Form); B4 enthält die Zweig-Rolle nicht (anders als in der Hypothese). Vermerk-Vorschlag für S11/B4 (Entscheidung des Autors): „H470: σ_Re = σ_Im (Prüfgleichungs-Vorzeichen, H378) ist eine andere Größe als σ_rel = ε_R·ε_I (Drehsinn, H461); σ_P = ℓ·s·sign sin 6δ hängt weder an ε noch an j; B4, S6, S8 wählen den Zweig π/6 − φ nicht.“ Wiki, Seed_Liste.md und Übergabe nicht angefasst.

## Werkzeuge und Grenzen
Python (Hauptrechnung, importierte Bestandsskripte), Wolfram exakt (K1 symbolisch und vollständig bei δ = π/12; K2 symbolisch in x). Qiskit nicht einschlägig. Grenzen: nur Feldbild aus H293/H295/H378 (Ströme = Kommutatoren der Generationsfelder); Tripel gleich in beiden Sektoren (Bestand k660/k689); Re-δ-Werte bei π/6 ± φ mit dem Datenwert φ; die Gegenprobe prüft σ_X-Formel und Produkt exakt, nicht die Observablen (k664), die Bahn-Reste und den Test A∘K (nur Python). In Aufruf 9 hießen Hilfsnamen im Lauf anders als in der abgelegten Datei (`sg`, `br` gegen `sgp`), inhaltlich gleich. D-Test nur für die kanonische Z01-Konfiguration mit Automorphismen aus signierten Permutationen.
