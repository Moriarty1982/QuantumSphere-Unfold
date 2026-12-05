# Ergebnis H453 · Folgt die Re-Klasse j = 0 ohne Z5 aus H264 und dem Wörterbuch aus H430?

Datum 05.12.2026. Vorab: `Vorab_H453.md` (Commit 182bbfa8, vor der Rechnung, unverändert). Rechnung `k683_klasse_j_h453.py` → `k683_out.txt`; exakte Gegenprobe
`k683b_gegenprobe.wl` → `k683b_out.txt` (Wolfram, drei zustandslose Blöcke A, B1, B2, je unter 60 s; Warnung `Symbol::undefined2` nur wegen lokaler Namen). Python und
Wolfram stimmen überein (Strom-Phasen aller 6 Zuordnungen, n'_k, Bahn, Spektrum, Tabelle (j, x) → c_F, Zweig, Versatz). Nicht in Wolfram wiederholt: Lage a(φ) und s_b (nur
Python, numerisch; Werte identisch mit k682). Seed-Liste unverändert (7 Zahlen, 0 Bits, 9 Setzungen), nicht angefasst.

## Urteil: widerlegt (Regel der Vorab-Notiz)

K1 erfüllt, K2 und K3 nicht: Ohne zusätzliche Wahl legen H264 und die H430-Regeln den Versatz t im Re-Sektor nicht fest (0 von 9 Varianten eindeutig).
j_eff = 0 entsteht nur mit zwei Wahlen, die der Bestand im Re-Sektor nicht trifft (welche Kopie auf der g-festen Richtung liegt, und die S8-Lesart);
mit S8 nach der Re-Ablesung gibt dieselbe Rechnung j_eff = 1. Die Re-Klasse j = 0 hängt damit an Z5/H263. B2 bleibt gestrichen, weil Z5 ein
Eintrag der Seed-Liste ist (die Herleitung von B2 aus S6, S8 und Z5 gilt unverändert); die Abhängigkeit von Z5 wird offen vermerkt. Seed-Liste gleich
(7 Zahlen, 0 Bits, 9 Setzungen). Bestätigt die Vorwarnung aus H431/H432 (Re-Fluss lässt j frei).


## Befunde (Zahlen)
**A · H264 bildet (t, Orientierung) auf j_eff ab.** Setzung (N1): Generation g sitzt auf Kopie σ(g) = ε·g + t. Das ist exakt `fields(δ, order, j)` mit j = −ε·t (ε = +1,
Reihenfolge g) bzw. j = +t (ε = −1, Reihenfolge g⁻¹) (Python 1,3·10⁻¹⁵ über 1344 Tripel; Wolfram symbolisch in δ). H264 an den Generationen: der Kantenstrom J_g liegt in Kopie
σ(g) (Betrag 1, Rest 0, alle 6). Strom-Phasen exakt (Wolfram, δ = π/12): K_k = u(2δ + 2π(pos_k + j)/3, n'_k).

| t | ε | Reihenfolge, j | Strom-Phasen (k = 0,1,2) | j_eff | a(φ) | a − Z01 | Z01 | s_b |
|---|---|---|---|---|---|---|---|---|
| 0 | + | g, 0 | 30°, 150°, 270° | 0 | −31,1338° | 0 | ja | +1 (Basis) |
| 1 | + | g, 2 | 270°, 30°, 150° | 2 | −151,1338° | −120° | nein | −1 (passt 0,01) |
| 2 | + | g, 1 | 150°, 270°, 30° | 1 | +88,8662° | +120° | nein | keiner |
| 0 | − | g⁻¹, 0 | 30°, 270°, 150° | 0 | +91,1338° | +122,27° | nein | keiner |
| 1 | − | g⁻¹, 1 | 150°, 30°, 270° | 1 | −28,8662° | +2,27° | nein | +1 (passt 0,01) |
| 2 | − | g⁻¹, 2 | 270°, 150°, 30° | 2 | −148,8662° | −117,73° | nein | −1 (Partner) |

(s_Re = +1, S6; Ebene S; Wert bei x = φ.) Die 6 Zuordnungen geben 6 verschiedene Strom-Signaturen, die Abbildung ist eindeutig und injektiv; nur (t = 0, ε = +) ist Z01
(Kontrolle D: 36 von 72 exakt, Z01-Treffer nur (+1, g, 0) und der K-Spiegel (−1, g⁻¹, 0); Rest bei x = φ 0,118453, a = −31,13380729°, s_b = +1 wie H449/H452). Der zweite Block der
Tabelle für s_Re = −1 steht in `k683_out.txt`.

**B · H430-Regeln im Re-Sektor** (Re-Strom-Kopien als Kopien; Operator C_g(x), g n'_k = n'_{k+1}; F' = (n'₀ + n'₁ + n'₂)/√3; S8). Exakt/numerisch gleich:
- Bahn K_k = τᵏ K₀ gilt für die Reihenfolge g und **jede** Klasse j, für g⁻¹ nie (Wolfram: True/True/True gegen False/False/False). Die Bahn schließt ε = −1 aus, legt j nicht fest.
- Spektrum von C_g(x) = Kopien-Massen für sechs x = ±θ_c (30°, 90°, …, 330°) in jeder Klasse j; F' trägt immer eine Kopie (Eigenwert 1 + √2 cos x), C_τ(x − 120°) = C_g(x) (symbolisch).
- Die Klasse j geht in keine dieser Regeln ein: j verschiebt nur, welche Kopie welche Masse trägt. Nur das S8-Vorzeichen (Ablesung der Kopie 0: j = 0, 1: +; j = 2: −) hängt an j.
- Tabelle „welche t lassen die Regeln zu" (Reihenfolge g, t = −j): **ohne Wahl der Re-Generation auf F' ist t in 0 von 9 (S8, Zweig)-Varianten eindeutig** (immer j = 0, 1, 2).
  Mit Wahl (Kopien-Index c_F oder Massenrang; 3 S8-Varianten × 3 Zweig-Varianten × 6 Wahlen = 54 Zellen) ist t in 8 Zellen eindeutig, davon j_eff = 0 in 2:
  (c_F = 1, S8-R, Zweig +) und (c_F = 2, S8-Im, Zweig +). Die anderen sechs eindeutigen Zellen geben j = 1 oder 2. Die Im-Regel „leichteste Re-Generation auf F', Zweig +, S8 wie Im
  (Vorzeichen −)" lässt **keine** Klasse zu; mit S8-R (Vorzeichen der Re-Ablesung) bleiben j = 0, 1. Volle Tabelle: `k683_out.txt` Teil B3.
- Brannen-Versatz b_k − k (exakt): im Zweig + einheitlich = −c_F, im Zweig − nicht einheitlich. Im-Sektor (H430): c_F = 2, Versatz (1,1,1) (= „j = k + 1"), Zweig +.

**C · ein Versatz für beide Sektoren.** Ca: gleicher einheitlicher Brannen-Versatz (1,1,1) wie Im ⇒ Zweig +, c_F = 2: zugelassen j = 0 mit S8-Im (j_eff = 0, Z01, s_b = +1), aber j = 1
mit S8-R (j_eff = 1) und alle drei ohne S8. Cb: Im-Rang-Zuordnung (e, μ, τ) → Kopien (2, 1, 0) als (t = 2, ε = −): g⁻¹, j = 2, j_eff = 2, s_b = −1 (exakter Partner, kein Z01-Treffer).
Cc: Klasse der Im-Kette j = 0 als t = 0: j_eff = 0 (das ist Z5/H263 selbst, nicht hergeleitet). Cd/Ce: Brannen-Versatz +1 als t = ±1: j_eff = 2 bzw. 1, kein Z01.

## Kriterien
- **K1 erfüllt.** (t, ε) → j_eff eindeutig und injektiv, 6 von 6 (Wolfram exakt: 6 verschiedene Phasentripel; Python: 6 Signaturen, 1,3·10⁻¹⁵). Beachte: die Übersetzung t ↔ j ist die Setzung (N1)
  (Umbenennung der Felder, geprüft), die inhaltliche Aussage von H264 ist „Strom der Kante liegt in der dritten Kopie" (geprüft für alle 6).
- **K2 nicht erfüllt.** Ohne Wahl, welche Re-Generation auf F' liegt: 0 von 9 Varianten eindeutig. Eindeutig wird t erst mit einer Wahl (8 von 54 Zellen) und dann abhängig von der
  S8-Lesart im Re-Sektor, die der Bestand nicht festlegt.
- **K3 nicht ohne zusätzliche Lesart erfüllt.** Mit Lesart: j_eff = 0 in (c_F = 2, S8-Im, Zweig +) und in (c_F = 1, S8-R, Zweig +); Variante Ca/S8-Im = die erste davon. Mit anderer Lesart
  (S8-R in Ca) j_eff = 1, mit der Im-Regel nach Rang keine Klasse.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** (1) (t, ε) ↔ (Reihenfolge, j) und j_eff eindeutig (A); H264 legt den Strom der Generation g in Kopie σ(g). (2) Die Re-Regeln (Spektrum, Bahn, F', τ-Form) sind exakt invariant
  unter der Klasse j; nur ε = + folgt aus der Bahn. (3) Zweig + gibt einheitlichen Versatz −c_F. (4) Ca mit S8-Im: j = 0.
- **Gesetzt / Wahlen, offen benannt:** (N1) σ(g) = εg + t und Phase 2πg/3 − sδ pro Generation; (N2) Übertragung der H430-Regeln auf die Strom-Kopien mit n'_k, F', Bahn aus τ; **welche Re-Generation auf F' liegt**
  (nicht im Bestand); **S8 im Re-Sektor** (R: Ablesung Kopie 0, Im: Vorzeichen −, frei); Zweig + oder −. Z5/H263 (Kopie k ↔ Generation k) steht weiter hinter t = 0.
- **Nachträglich:** Dass (c_F = 2, S8-Im, Zweig +) j = 0 gibt, wurde erst nach der Rechnung bemerkt und folgt aus der Wiederholung der Im-Konfiguration (gleiche Kopie, gleiches S8-Vorzeichen); die Zellen sind nicht vorab ausgesucht.
- **Nicht blind:** A bei t = 0 (H264 a); das Ergebnis „Regeln invariant unter j" lag nach H431/H432 nahe. **Neu:** die vollständige Abbildung (t, ε) → j_eff und die Tabelle der Zellen.
- Grenze: Re-„Massen" = 1 + √2 cos(Strom-Phase) ist die Übertragung der Im-Brannen-Formel; für Re nicht an Daten geprüft. Lage/s_b nur numerisch (k682-Maschinerie).

## Urteilsvorschlag (Regel der Vorab-Notiz)
Nach dem Wortlaut: **widerlegt**. K1 ist erfüllt, aber die Bestandsregeln geben ohne Zusatzwahl **kein eindeutiges t** (0 von 9), und K3 gilt nur in einzelnen Zellen. Einordnung zur Entscheidung des Autors:
Es gibt eine benannte Lesart, die j_eff = 0 gibt (Variante Ca: gleicher Brannen-Versatz wie im Im-Sektor, also Kopie 2 auf F', zusammen mit S8 wie im Im-Sektor, Zweig +); mit ihr wäre das Urteil „trägt teilweise".
Sie hängt aber an zwei Wahlen im Re-Sektor (Kopie auf F', S8-Lesart), die der Bestand nicht festlegt; mit S8-R gibt dieselbe Rechnung j_eff = 1.

## Heißt für die B2-Streichung
B2 bleibt gestrichen (Z5 ist ein Seed-Eintrag), aber die Re-Klasse j = 0 ist ohne Z5 aus H264 und H430 **nicht** hergeleitet: Die Abhängigkeit von Z5/H263 bleibt bestehen (oder ersatzweise von „Re-Generation auf F'" und „S8 im Re-Sektor"); dem Autor vorzulegen.
