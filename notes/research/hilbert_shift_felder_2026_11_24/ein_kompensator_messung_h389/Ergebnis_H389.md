# H389 · Ist der Kompensator ein einziges Objekt, das sich erst beim Messen als J_B oder als L8⁻¹R8 zeigt? Ergebnis

03.12.2026. Vorab `Vorab_H389.md` (6621ce8). Hauptrechnung k617 (Python, reelle 16×16-Matrizen auf ℝ¹⁶, `k617_test_h389.py` → `k617_out.txt`),
Gegenprobe k617b (Wolfram exakt, `k617b_out.txt`, über den Wolfram-Evaluator ausgeführt). Rechnung von einem kleinen Modell, Hypothese, Kriterium und
Urteil vom starken Modell. Python und Wolfram stimmen in allen Punkten überein.

**Urteil: trägt teilweise.** Die beiden Kompensatoren sind keine fremden Objekte: J_B und J_L = L8⁻¹R8 **vertauschen exakt** und erzeugen mit
X = J_B·J_L = **R8·C** eine Klein-Vierergruppe {1, J_B, X, J_L}. Mit J_B = L8·C (Frame-Tausch von links) und X = R8·C (derselbe Tausch von rechts)
gilt **J_L = J_B·X**: der Kern-Projektor ist das Produkt aus linkem und rechtem Frame-Tausch. Gleich sind die beiden Kompensatoren aber nur an einer
Stelle: auf dem **45°-Strahl des Kerns** (Koide-Punkt). Dort geben C_B und C_L dieselbe Wirkung und dasselbe Gewicht (1); an allen anderen
Ablesezuständen des Bestands unterscheiden sie sich (−45°, e₀, e₈, T-feste Zustände, Richtungen). Nach Kriterium ist das „Übereinstimmung nur an einem
Teil der Ablesezustände (nur am 45°-Punkt)“. Seed-Liste: **gleich**.

## A · Invarianten (nicht blind)
J_B: Eigenwerte 8 gegen 8, Spur 0, antilinear ({J_B, L8} = 0). J_L: 2 gegen 14, Spur −12, linear. Keine invertierbare Abbildung führt eines ins andere
über; eine Verbindung kann nur über einen nicht umkehrbaren Schritt laufen (wie vorab gesagt).

## B1 · Faktor (blind)
- [J_B, J_L] = 0 exakt. X = J_B J_L = J_L J_B, X² = 1, Eigenwerte 8 gegen 8, antilinear, **X = R8·C exakt**; X|Kern = σ_x. Gruppe der Ordnung 4
  (Klein), −1 nicht enthalten. X ist keine der geprüften Messoperationen (C, L8, R8, L8R8, G-Funktionen, Pker), sondern die Rechtsform des Frame-Tauschs
  (im Bestand nur nebenbei, H386 B1: „ebenso R8·C“).
- Gemeinsame Eigenräume (aus den Zahlen): (J_B, J_L) = (+, +) ist genau der 45°-Strahl des Kerns (1-dim), (−, +) der −45°-Strahl, auf den 14 Richtungen
  ist J_L = −1 und J_B teilt 7 gegen 7. **Der einzige Zustand, an dem alle drei Kompensatoren ½(1 + J_B), ½(1 + X), ½(1 + J_L) den Wert 1 haben,
  ist der Koide-Punkt.**

## B2 · Ablesezustände (blind)
| Zustand | ‖C_Bψ − C_Lψ‖ | ⟨C_B⟩ − ⟨C_L⟩ |
|---|---|---|
| Kern 45° | 0 | 0 (beide 1) |
| Kern −45° | 1 | −1 (0 gegen 1) |
| e₀, e₈ (Re/Im der G-Eigenvektoren) | 1/√2 | −½ |
| T-feste Zustände | 1/√2 | ½ (exakt) |
| Richtungen | 1/√2 | ½ |
| Zufall (Kontrolle) | bis 0,97 | bis 0,93 |
Frame-Zustände auf dem Doublet: J_L dort nicht definiert (H388), nicht gerechnet.

## B3 · Kompression (blind)
P C_B P = P C_L P gilt nur für den Projektor auf den 45°-Strahl (und den HC-Projektor, der hier mit j := J_B|Kern als Annahme der Rechnung derselbe ist,
also kein unabhängiger Treffer). Kern-Projektor, Ports ½(1 ± C), C_B, C_L, A_B, A_L: ungleich.

## C · Folge für 𝓗_C und H387
Am 45°-Punkt stimmen die induzierten Quartiken in Wert und Steigung überein (V = −g, V′ = 0); die Krümmung trennt sie: Kanal {J_B} +8g, {C_B} +4g,
{J_L} und {C_L} flach. Die Frage aus H387 (Minimum oder flach) ist also genau der Teil, in dem sich die Ablesungen unterscheiden, nicht der Messpunkt
selbst. Für die Feldwirkung wird die Weggabel damit zu: **welches Element der Klein-Gruppe {J_B, X, J_L} ist der Kanal von 𝓗_C** (links, rechts
oder beide Seiten). Der Bestand wählt das weiterhin nicht.

## Hergeleitet / gesetzt / nachträglich
| Aussage | Status |
|---|---|
| J_B und J_L vertauschen; Klein-Gruppe mit X = R8·C; J_L = J_B·X | hergeleitet (blind, exakt) |
| Gleichheit von C_B und C_L nur am 45°-Strahl | hergeleitet (blind) |
| 45°-Strahl ist einziger gemeinsamer Fixstrahl aller drei Kompensatoren | hergeleitet aus den Eigenräumen (nachträglich formuliert) |
| Kanal von 𝓗_C in der Klein-Gruppe | offen, Weggabel bleibt |
| j := J_B|Kern im HC-Projektor | Annahme der Rechnung, kein Bestandswert |

## Lesart für Marcs Idee
Ein einziges Operator-Objekt ist es nicht (Invarianten verschieden). Es ist aber **eine Familie**: ein Paar Frame-Täusche (links L8·C, rechts R8·C),
deren Produkt der Kern-Projektor ist. Am Koide-Punkt sieht man den Unterschied nicht, jede Ablesung gibt dort dasselbe. Der Unterschied zeigt sich erst,
wenn man vom Koide-Punkt weg misst. Das ist die Umkehrung von „gleich, bis man misst“: gleich genau dort, wo gemessen wird (K = ⅔), verschieden daneben.

## Folgen
- **Seed-Liste:** Zahl gleich. Z2-Zeile: Kompensator-Weggabel umformuliert zu „Kanal von 𝓗_C in der Klein-Gruppe {L8·C, R8·C, L8⁻¹R8}“ (H389).
- **Namensvorschlag (statt H388):** Frame-Tausch links J_B = L8·C, rechts X = R8·C, Kern-Projektor J_L = J_B·X; „Kompensator“ für die Familie.
- **Weggabel bei Marc:** (a) Strang Z2 anhalten, H382–H389 als Runde v5-r10 einbauen (Empfehlung); (b) H390: trägt die Feldwirkung eine Links-rechts-
  Symmetrie, die unter den drei Kanälen wählt (z. B. Gleichbehandlung von L und R ⇒ Kanal J_L oder Summe)? (c) zurück zu OP5.
