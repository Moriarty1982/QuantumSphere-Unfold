# Ergebnis H547 (k816): Blattvertauschung der Wand-Überlagerung und Kern bei 45° (Z2)

**Stand:** 11.12.2026. Vorab-Notiz `Vorab_H547_Blattvertauschung_und_Kern_45_Grad.md` (Commit f375627, vor der Rechnung, unverändert).
Rechnung `k816_deck_kern_z2.py` → `k816_out.txt` (Python), Gegenprobe `k816b_gegenprobe.wl` → `k816b_out.txt` (Wolfram, exakt, über den
Wolfram-Dienst; V0 und Schritte 1 bis 4 und 6, gleiche Ergebnisse), Auszählung `k816_auszaehlung.md`. Rechnung von Claude Sonnet (Subagent),
Hypothese, Kriterium und Urteil von Claude Fable 5.2. Freier Arbeitsspeicher vor dem Lauf 15 GB. Kontrollen V0 bestanden (alle Reste 0).

## Urteil: nur umbenannt (nach Wortlaut widerlegt)
Nach der Regel der Vorab-Notiz: H547a und H547b sind erfüllt, H547c ist in beiden Teilen nicht erfüllt, H547d besteht nicht, und nichts bisher
Offenes wird entschieden. „Der Kernstrahl ist unter der Monodromie eindeutig“ ist exakt dieselbe Aussage wie „Kern fest unter J_B“ (T1, Setzung
aus H319/H386). Die Wandkette liefert dafür ein Bild, keinen Grund. Z2 bleibt. Seed-Liste: **Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).**

**Vorwissen nachgetragen (in der Vorab-Notiz übersehen).** `notes/research/op1_topologie_pruefung_2026_12_09/README.md` (Abschnitt
„Der Monodromie-Ansatz“, 09.12.2026) nennt diese Verbindung schon als ungerechneten Kandidaten: „Die Z2 der Kern-Spiegelung (H478, Teilproblem 1):
Kandidat für hergeleitet statt gesetzt. Die Spiegelung der Blätter IST die Monodromie.“ H547 ist der Test dieses Kandidaten. Ergebnis: Der
Kandidat trägt als Gleichwertigkeit, nicht als Herleitung.

## Befunde
**H547a (Träger): erfüllt.** (L8, C, J_B) und (R8, C, X) erfüllen auf ganz 𝕊 exakt die Relationen der Wandalgebra (i² = −1, j² = k² = 1,
paarweise antivertauschend, k = +i·j mit i = L8; in der Konvention von k776 ist i = −L8). Die Konjugation mit J_B und mit X vertauscht die Blätter
e± = ½(1 ± C). J_L = L8⁻¹R8 tut das nicht (Eins auf dem Kern, −1 auf den Richtungen, [J_L, C] = 0). Auf den 14 Richtungen ist R8 = −L8,
auf dem Kern R8 = L8.

**H547b (Gleichwertigkeit): erfüllt.** Unter der Zustandswirkung M_k = J_B (X ist auf dem Kern dasselbe) sind die invarianten reellen
Kernstrahlen genau t = +45° (Eigenwert +1) und t = −45° (Eigenwert −1); beide haben K = ⅔ (K(t) = 1/(3 cos² t), r63.1; k614 selbst führt K nur
am Fixpunkt des Flusses). Unter der Lesart LK (e₀ ≙ CC, e₈ ≙ AA) sind das B+ und B−, und M_k ist dort diag(+1, −1) wie in k778 P8.

**Dualität (Schritt 2).** Ad_d(θ) mit d = exp(−θ·L8/2): C ↦ cos θ·C − sin θ·J_B, J_B ↦ cos θ·J_B + sin θ·C (exakt). d(π) = −L8.
Auf dem Kernstrahl wirkt d(θ) als t ↦ t − θ/2 und ist dort der Fluss S(θ/3); auf den Richtungen ist d(θ) = S(−θ); auf ganz 𝕊 ist d(θ) kein
einzelnes S(t).

**H547c1 (Zustandswirkung): nicht eindeutig.** Es gibt zwei Zustandswirkungen mit derselben Wirkung j ↦ −j auf Operatoren:

| | M_k = J_B | M_i = d(π) = −L8 |
|---|---|---|
| Ordnung | 2 | 4 |
| Wirkung auf J_B (Konjugation) | J_B ↦ +J_B | J_B ↦ −J_B |
| invariante reelle Kernstrahlen | ±45° | keine |
| reelle Eigenräume auf 𝕊 | 8 und 8 | 0 |
| in der B±-Basis (LK) | diag(+1, −1) | tauscht B+ und B− |

Die Auszählung (blind) zeigt: Die Skripte der Wandkette benutzen als Zustandswirkung an allen 11 Stellen M_k (k776, k778, k779, k787, k788),
an keiner Stelle M_i. Auf der Operator-Ebene steht aber beides: Konjugation mit k (k776, k777, k787) und Ad_d(π) als Monodromie in der Familie
der Kräuselung (k777, k787 P1). Die Vorab-Erwartung, der Bestand benutze M_i auch auf Zuständen, war falsch. Eine Bestandsaussage, die M_i
ausschließt, gibt es nicht: Die Annahme I2 schließt nur diag(+1, −1) auf (CC, AA) aus. Nach dem Kriterium ist die Zustandswirkung damit nicht
eindeutig. Dazu kommt, dass die Zuordnung k ≙ J_B in k776 ausdrücklich „Zuordnung, keine Herleitung“ ist und das README an anderer Stelle sagt,
die Monodromie sei „auch nicht J_B“ (README Zeilen 39 bis 41 gegen 86 bis 87).

**H547c2 (Forderung): nicht erfüllt.** Keiner der vorab genannten Kandidaten trägt die Forderung für den Kern, ohne selbst Setzung oder
Zuordnung zu sein: k776 P5 gilt für die Frames auf dem Dublett und ruht auf der Zuordnung; I2 ist Annahme; H319/T1 ist die Setzung selbst.
Der Gegenkandidat steht: H539 führt B− als physikalischen Zustand, und unter LK sind e₀ und e₈ (CC, AA) zulässige Zustände.

**H547d (Reichweite): besteht nicht.** Das Kopien-Tripel (reelle Formen bei 0°, 60°, 120°, H290) ist unter C als Menge invariant, unter
J_B, X und d(π) nicht (Bild 30°, 90°, 150°). Ein Bestandsgrund, der die Forderung auf den Kern beschränkt, ist nicht benannt.
Nachträglich: Unter J_B und X invariant sind genau die Tripel bei 15° + n·30° (zum Beispiel 15°, 75°, 135°); das ist die Phase π/12 des
Im-Baums (H293: Felder bei π/12). Das ist eine Beobachtung nach der Rechnung, kein Test.

**Kompensator-Weggabel (H387 bis H389).** Liest man den Kanal von 𝓗_C als Decktransformation, so scheidet J_L exakt aus und es bleibt J_B
(gleich X auf dem Kern), also das Minimum bei 45° statt des flachen Potentials. Diese Lesart ist aber selbst die Wahl von J_B (die Zuordnung
k ≙ J_B aus k776); sie entscheidet die Weggabel nicht, sie benennt sie um. Das Vorzeichen (Minimum oder Maximum, β > 0 aus H386) berührt die
Überlagerung nicht. Deshalb greift die Stufe „trägt teilweise“ der Urteilsregel nicht.

## Hergeleitet, gesetzt, nachträglich, nicht blind
| Aussage | Status |
|---|---|
| Zwei Wandalgebren (links, rechts) auf ganz 𝕊; J_B, X Blattvertauschungen, J_L nicht | hergeleitet (exakt; auf dem Kern nicht blind) |
| invariante Kernstrahlen von M_k = ±45°, K = ⅔; unter LK = B± | hergeleitet (nicht blind) |
| M_i = −L8 ohne invarianten reellen Strahl, Ordnung 4, tauscht B± | hergeleitet (vorab erwartet) |
| Bestand benutzt auf Zuständen nur M_k, auf Operatoren beide Formen | Auszählung (blind); Erwartung „M_i auch auf Zuständen“ falsch |
| Kopien-Tripel nicht J_B-invariant | hergeleitet (blind) |
| Zuordnung k ≙ J_B, Lesart LK, Forderung „Kernstrahl eindeutig“ | gesetzt |
| Tripel bei π/12 ist J_B-invariant | nachträglich |

**Grenzen:** K(t) nach r63.1 (Lesart θ = t), nicht aus k614. Auszählung von einem kleinen Modell, nur die sieben genannten Skripte. Ein erster
Python-Lauf enthielt eine falsche Textzeile (Vorzeichen der Verschiebung bei d(π/2)) und noch nicht die zweite Phasenkonvention zu Schritt 6;
aufgehoben als `k816_out_lauf1_fehlerhaft.txt`, Zahlen gleich. Zwei Wolfram-Aufrufe scheiterten an einem geschützten Symbol und an unvereinfachten
Phasen, vermerkt in `k816b_out.txt`.

## Folgen
- **Seed-Liste:** Zahl gleich; `Seed_Liste.md` nicht geändert. Vermerk-Vorschlag bei Z2: „H547: ‚Kernstrahl eindeutig unter der Blattvertauschung
  J_B der Wand-Überlagerung‘ ist gleichwertig mit T1; unter der Lesart e₀ ≙ CC, e₈ ≙ AA sind die Kernstrahlen ±45° die Zustände B±. Kein Grund
  aus der Wandkette.“
- Register v5.13.0 unverändert. OP3 offen. Der Strang Z2 bleibt, wie vom Autor am 03.12.2026 festgelegt, angehalten.
- **Hinweis für die Wandkette:** Die Operator-Aussagen „Blattvertauschung = Konjugation mit k“ (k776 P2) und „Monodromie = Ad_d(π)“ (k787 P1)
  unterscheiden sich in der Wirkung auf k (k ↦ k gegen k ↦ −k) und, als Zustandswirkung gelesen, in B± (fest gegen vertauscht). H539 und H540
  benutzen die erste Form. Ein eigener Abgleich wäre eine Berichtigung oder Präzisierung in einer künftigen Runde; hier nicht begonnen.
