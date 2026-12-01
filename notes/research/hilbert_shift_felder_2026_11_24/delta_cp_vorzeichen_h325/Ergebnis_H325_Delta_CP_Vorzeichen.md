# Ergebnis H325 (k552): Relativ zur Zeitrichtung des eigenen Zweigs ist sin δ_CP < 0 (258,5°), wie bei H125; der Weg braucht zwei benannte Setzungen

**Datum:** 2026-12-01. **Vorab:** `Vorab_H325_Delta_CP_Vorzeichen.md` (Commit 97a0c5f, vor der Rechnung).
**Urteil: trägt teilweise** (K1 und K2 erfüllt, K3 nicht; so erwartet). **Im Ergebnis nicht blind:** Die Kette war vor der Vorab-Notiz auf
Papier skizziert, H125 und der Datenstand waren bekannt. **Blind** waren die Polarzerlegung als Rechnung, die Abzählung über 1344 + 336 Fälle
und der Nachtrag zur Matrix-Konvention. OP4 bleibt offen. Das Register bleibt, wie es veröffentlicht ist.

## Werkzeuge und Prüfungen
- `k552_test_h325.py` → `k552_out.txt` (Python: numpy, scipy `expm` und `polar`; 𝕊 wie k550/k551; Prüfgleichung aus H269/H293 in eigener
  Fassung; Registermodell `k525_modell.py`). Keine Warnungen.
- `k552c_nachtrag_konvention.py` → `k552c_out.txt` (Nachtrag **nach** der Hauptrechnung: Abhängigkeit von Matrix-Konvention und Lage). Der
  erste Lauf des Nachtrags band das Vorzeichen von δ_e unter Konvention (ii) falsch; er liegt als `k552c_out_lauf1_fehlerhaft.txt` bei und
  wird nicht verwendet.
- `k552b_gegenprobe.wl` → `k552b_out.txt` (Wolfram Language, exakt: Fluss symbolisch in θ, Polarzerlegung rational, Prüfgleichung exakt für je
  einen Fall der Lagen (N) und (G), eigene Mischungsrechnung mit 25 Stellen). Alle gemeinsamen Aussagen und Zahlen stimmen. Eine Zeile (Teil C)
  wurde mit FullSimplify einzeln neu gerechnet; das steht in der Ausgabedatei.
- Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein endlicher Such- oder Guard-Ablauf).
- Grenzen: Der Stoß ist als Fluss von G gefasst; die Daten liegen um den Versatz φ neben den Bäumen (das Vorzeichen der Phase ändert das
  nicht); die Prüfgleichung ist ein Kriterium aus H269, kein Teil der Feldgleichung; das Mischungsmodell ist k525 (Register v5.8.0).

## Antwort auf die Frage des Autors
**Die Frage ist im Bestand schon einmal beantwortet, und der neue Weg gibt dasselbe Vorzeichen.**
- **Anker Quarks (H125, seit 24.11.2026):** Die Struktur legt das relative CP-Vorzeichen zwischen Leptonen und Quarks fest. Mit der Setzung S1
  und dem gemessenen J_CKM > 0 folgt sin δ_PMNS < 0, im vollen Modell also δ_CP = 258,5°. Das Register führt diesen Kandidaten als „mit H125“.
- **Anker Zeitrichtung (neu, dieser Test):** Bindet man δ_CP an die Zeitrichtung des eigenen Zweigs (positive Frequenz legt fest, was „i“
  heißt), dann ist sin δ_CP = −0,97989, δ_CP = 258,49°, in beiden Zweigen gleich. Das ist dasselbe Vorzeichen wie bei H125.
- Die Übereinstimmung eines einzelnen Vorzeichens hat die Zufallsquote ½. Sie ist eine Stütze, kein Beweis.

## Die Kette (was gerechnet ist)
1. **Der Stoß in 𝕊 (Teil A, exakt).** S(θ) = exp(θG) wirkt auf dem Kern als cos(3θ/2) − sin(3θ/2)·e₈ und auf den Richtungen als
   u(φ, n) ↦ u(φ − θ/2, n). Aus dem reellen Feld (Kern 1, Richtungsphase 0) erreicht der Fluss den Im-Baum bei θ = ±π/6 (Kern ∓45°, δ = ±π/12,
   K = ⅔, kleinste Wurzel null) und den Re-Baum bei θ = ±π/3 (Kern ∓90°, δ = ±π/6). Die Zustände zu +θ und −θ sind Zeitumkehr-Bilder
   (C·S(θ) = S(−θ)·C, Kopien 1 und 2 umbenannt). Beide Sektoren liegen bei demselben Vorzeichen von θ.
2. **Welche Einheit „i“ heißt (Teil B, exakt).** Die Polarzerlegung ist eindeutig: **G = −I·H mit I = R(e₈) und H positiv, H = 3/2 auf dem
   Kern und ½ auf den Richtungen.** Also S(θ) = exp(−θ·I·H): Für wachsendes θ laufen Kern **und** Richtungen bezüglich I mit positiver
   Frequenz. Von den vier Einheiten ±L(e₈), ±R(e₈) leistet das nur +R(e₈); bezüglich ±L(e₈) laufen Kern und Richtungen gegensinnig (das ist
   das Verhältnis −3 : 1 aus H267). Im Spiegelzweig ist die positive Einheit −I.
3. **Phase der Richtungen (Teil C).** Im Zustand nach +θ ist die Phase bezüglich I gleich −θ/2 (−15° am Baum), bezüglich −I gleich +15°.
4. **Wörterbuch zur Matrix (Teil D).** In Lage (N) löst die Prüfgleichung in allen 1344 Fällen mit σ = −1 für Flavor-i = I und mit σ = +1 für
   Flavor-i = −I (im Spiegelzustand umgekehrt). Das Modell k525 mit (sign δ_e, s) = (−, −) bzw. (+, +) trifft in beiden Fällen dieselben
   Winkel (sin²θ₁₂ = 0,30405, sin²θ₁₃ = 0,02180, |U_e1|² = 0,6808); sin δ_CP ist −0,97989 bezüglich I bzw. +0,97989 bezüglich −I, also
   **in allen vier Kombinationen (Zustand, Spiegelzustand) × (Flavor-i = ±I) dasselbe physikalische Vorzeichen: sin δ_CP < 0.**

## Der Nachtrag: woran das Vorzeichen wirklich hängt (k552c, nach der Hauptrechnung)
Die Prüfgleichung legt nur s = σ fest. Das Vorzeichen von δ_e in der Matrix legen die Daten fest (s · sign δ_e = +1, H268). Über beide
Matrix-Konventionen aus H266 und beide Lagen:

| Konvention | Lage | σ | δ_e gegen Feldphase δ_I | sin δ_CP bezüglich I | δ_CP |
|---|---|---|---|---|---|
| (i) von links | (N) | −1 | δ_e = δ_I | −0,97989 | 258,49° |
| (ii) von rechts | (G) | −1 | δ_e = δ_I | −0,97989 | 258,49° |
| (i) von links | (G) | +1 | δ_e = −δ_I | +0,97989 | 101,51° |
| (ii) von rechts | (N) | +1 | δ_e = −δ_I | +0,97989 | 101,51° |

Alle vier Zeilen treffen dieselben Winkel. Das Vorzeichen folgt also **nicht** aus Lage oder Konvention, sondern aus einer einzigen Angabe:
**Die Brannen-Phase δ_e der Matrix ist die Feldphase der Richtungen in derselben Einheit i (δ_e = δ_I), nicht ihre Konjugierte.** Das ist die
ℂ-Linearität des Wörterbuchs aus H295 (mit H247: δ = θ/2), dort gesetzt. Mit ihr ist die Kette kurz: sin δ_CP hat das Vorzeichen von δ_e
(k525 mit dem von den Daten verlangten s), δ_e = δ_I, und δ_I ist in der Zeit-Einheit negativ. Dass unter (i) die Lage (N) und unter (ii) die
Lage (G) dazugehört, ist H293/H295 und H266 in einem Bild.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A | Fluss aus dem reellen Feld erreicht beide Bäume bei demselben Vorzeichen von θ (π/6, π/3); ±θ sind C-Bilder | K1 | erfüllt (nicht blind) |
| B | G = −R(e₈)·H, H = 3/2 (Kern), ½ (Richtungen), eindeutig; I² = −1 (Rest 0); nur +R(e₈) macht beide Frequenzen positiv | K1 | **erfüllt** (Rechnung blind, Erwartung eingetroffen) |
| C | δ_I = −15° bezüglich I = R(e₈), +15° bezüglich L(e₈) | – | exakt |
| D | σ eindeutig in 1344 (N) und 336 (G) Fällen; sin δ_CP = −0,97989 bezüglich der Zeit-Einheit in allen vier Kombinationen | K2 | **erfüllt** |
| Nachtrag | Vorzeichen hängt an δ_e = δ_I (ℂ-linear); (i)+(N) und (ii)+(G) geben 258,5°, die konjugierten Paarungen 101,5° | – | Einschränkung, nachträglich |
| E | H125: sin δ < 0; H325: sin δ < 0. Umgekehrt: Anker Z + H125 Stufe A + S1 ⇒ J_CKM > 0 (gemessen: > 0) | kein Kriterium | Quote ½ |
| K3 | (a) „Stoß = Fluss von G aus dem reellen Feld, die Zeit des Zweigs läuft längs des Flusses“ steht nicht im Bestand (Lesart des Autors aus H317/H324); (b) „positive Frequenz legt i fest“ ist übliche Quantenmechanik, im Bestand nicht benutzt; (c) ℂ-lineares Wörterbuch gesetzt (H295); (d) π = id (H265), s_b = +1 und SÂ (Daten) | K3 | **nicht erfüllt** |

## Urteil nach den festen Kriterien
- **K1 erfüllt.** Es gibt genau eine Einheit, in der Kern und Richtungen längs des Flusses mit positiver Frequenz laufen: I = R(e₈).
- **K2 erfüllt.** Für beide ℂ-linearen Wörterbücher und beide Zweige ist sin δ_CP bezüglich der Zeit-Einheit negativ.
- **K3 nicht erfüllt.** Zwei Glieder sind Setzungen: (a) neu, (c) aus H295.
- **trägt teilweise.**

## Was davon Fortschritt ist und was nicht
- **Fortschritt (Rechnung blind):** G hat eine ausgezeichnete komplexe Einheit, R(e₈), in der es durchweg positiv ist (3/2 und ½). Die
  „Gegensinnigkeit“ −3 : 1 aus H267 ist die Schreibweise in L(e₈). H290 hatte dieselben Zahlen (−3i/2, −i/2) ohne den Grund für die Einheit.
- **Fortschritt:** Die Frage „welches Vorzeichen gehört zu unserer Materie“ ist richtig gestellt erst relativ zu einem Anker. Mit dem Anker
  Zeitrichtung messen beide Zweige dasselbe Vorzeichen; die 50:50-Entscheidung aus H324 ändert daran nichts. Das Vorzeichen ist also keine
  Sache des Zufalls beim Stoß, sondern der Wörterbücher.
- **Fortschritt (nachträglich gefunden):** Lage und Matrix-Konvention fallen aus dem Vorzeichen heraus; es bleibt eine Angabe (δ_e = δ_I).
- **Stütze, kein Beweis:** Zwei unabhängige Anker (Quarks, Zeitrichtung) geben dasselbe Vorzeichen. Quote ½, und das Ergebnis war nicht blind.
- **Nachträglich, zählt nicht:** Rückwärts gelesen gäbe der Anker Zeitrichtung zusammen mit Stufe A von H125 und S1 das Vorzeichen von J_CKM
  (positiv, wie gemessen). Das ist dieselbe Übereinstimmung, anders herum gelesen.
- **Kein Fortschritt:** S1 (H125) ist nicht begründet, und die Lesart (a) ebenfalls nicht.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| S(θ) auf Kern und Richtungen; Bäume bei θ = ±π/6, ±π/3; ±θ Spiegelbilder | **hergeleitet** (exakt, nicht blind) |
| G = −R(e₈)·H, H = 3/2 und ½ positiv, Zerlegung eindeutig | **hergeleitet** (exakt) |
| sin δ_CP < 0 bezüglich der Zeit-Einheit, gleich in beiden Zweigen und für Flavor-i = ±I | **hergeleitet unter den Setzungen** (a), (b), (c) |
| Lage und Matrix-Konvention ohne Einfluss, wenn δ_e = δ_I | **hergeleitet** (Nachtrag, nachträglich gefunden) |
| (a) Zeit des Zweigs läuft längs des Flusses von G aus dem reellen Feld | **gesetzt** (neu; Lesart des Autors) |
| (b) positive Frequenz legt i fest | **gesetzt** (Standard; im Bestand neu) |
| (c) ℂ-lineares Wörterbuch, δ_e = δ_I | **gesetzt** (H247, H295; unverändert) |
| π = id (H265), s_b = +1 und s · sign δ_e = +1 | hergeleitet bzw. gemessene Eingabe (unverändert) |
| S1 (CP in beiden Sektoren aus der Familienstruktur), J_CKM > 0 | gesetzt bzw. gemessene Eingabe (H125, unverändert) |
| Übereinstimmung mit H125; J_CKM > 0 rückwärts | **nachträglich**, Quote ½ |

## Bilanz der Setzung (Regel in AGENTS.md; H324 und H325 trugen beide teilweise)
- **H324:** Gesetzt war der Drehsinn; hergeleitet wurde, dass er als 50:50-Ausgang zulässig ist und nur das Vorzeichen von δ_CP mitnimmt.
  Die Wahl wanderte zu „am Anfang steht eine Entscheidung“.
- **H325:** Gesetzt ist jetzt zusätzlich „die Zeit läuft längs des Flusses von G“; hergeleitet ist, dass damit das Vorzeichen von δ_CP in
  beiden Zweigen gleich und negativ ist. Die offene Wahl ist gewandert von „Vorzeichen von δ_CP nicht festgelegt“ zu den zwei Setzungen (a)
  und (c). Gegenüber H125 ist das ein zweiter Weg mit anderen Setzungen, kein Ersatz.
- **Ist das Ziel selbst gesetzt?** Nein: Das Vorzeichen von δ_CP ist messbar und noch nicht gemessen. **Entsteht die Frage nur in einer
  gewählten Zerlegung?** Zum Teil: „unsere Materie“ braucht einen Anker; ohne Anker ist das Vorzeichen Konvention (Drehsinn-Reihe, 24.11.).
- Beide Tests gehören zur Frage „Zeitrichtung aus dem ersten Stoß“. Für OP1 (u² = 0, β) trägt keiner etwas bei; dieser Strang bleibt angehalten.

## Festschreibung (unverändert, kein Nachjustieren)
Register v5.8.0, Zeile `Full-delta`: |δ_CP| = 101,5°, Vorzeichen „not fixed by the model“, Kandidaten 101,5° und (mit H125) 258,5°. Die
Vorhersage sin δ_PMNS < 0 steht seit H125 (24.11.2026, Frist 31.12.2035). H325 fügt keine Vorhersage hinzu und ändert keine Zahl. Der
Datenstand (Bestwert bei normaler Ordnung mit sin δ < 0, nicht entscheidend) war bekannt und ist nicht in die Rechnung eingegangen.

## Weggabel für den Autor
1. **So stehen lassen** (Empfehlung): H325 als zweite Stütze von H125 führen, Register unverändert. In der nächsten Version könnte die Zeile
   `Full-delta` einen Satz zur zweiten Begründung bekommen; das entscheidet der Autor.
2. **Die zwei Anker verbinden:** prüfen, ob die Struktur aus H125 ([R_a, R_b] = ∓2R_c auf Lepton- und Farbblock) und die Einheit R(e₈) aus
   diesem Test dieselbe Aussage sind (R gegen L auf Kern und Richtungen). Trüge das, wäre S1 keine eigene Setzung mehr. Neuer Test mit
   eigener Vorab-Notiz; nicht billig, weil H125 das Dixon-Wörterbuch aus OP3 benutzt und H325 das Kopien-Wörterbuch.
3. **Setzung (a) angreifen:** prüfen, ob die Feldgleichung D_θ selbst eine Zeitrichtung längs G vorgibt (H318: x₀ = it steht im Kern, die
   Tiefe x₈ bei L(e₈)). Das ist der Punkt, an dem H317, H318 und H322 schon gescheitert sind.

## Nummern
H325, k552, k552b, k552c. Nächste freie Nummern: H326, k553 (k546 bis k549 liegen beim Thread zu den β_sym-Grenzfällen; vor Vergabe gegen
`main` und offene Zweige prüfen).
