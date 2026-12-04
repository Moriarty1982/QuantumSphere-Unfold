# Vorab H439 · Legt der Bestand das Vorzeichen des J_B-Austauschs fest?

Datum 04.12.2026, vor der Rechnung. Anlass: Entscheidung des Autors vom 04.12.2026 (Karte nach H438, Option „Vorzeichen aus der Lage suchen“).
Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H439, k669 (mit dem Koordinator abgestimmt,
gegen `origin/main` und offene Zweige geprüft).

## Vorwissen geprüft
- **H438** (`jb_sprung_austausch_h438/`): J_B(M) = D ∘ Schub(2η_M)(M); zwischen A = M und B = J_B(M) (Gesamtfluss null) Impulsübertrag ΔS_A = −2S_A = −ΔS_B,
  Komponente längs der Verbindungslinie ê = (B − A)/|B − A|: ΔS_A·ê = −b_3·u·cos ϑ, ϑ = ∠(S_A, ê). Vorzeichen frei. Konvention dort: positiv = Anziehung.
- **H436**: stetiges Leck = Dualitätsdrehung, im Fluss unsichtbar.
- **H267** (`hand_feldgleichung_h267/`): G = −3 : 1, linkshändig; Hand absolut Konvention (H405). **H424**: Hand von G legte ein Bit nicht fest (Falle: Spiegelung
  bildet beide Klassen auf sich ab).
- **S6 / H343 / H404 / H426**: Zeit = Fluss von c·G, positive Frequenz; sign(c) unter der Kette Konvention ((c, δ) ↦ (−c, −δ) exakte Symmetrie).
- **H319** (Teil D): J-ungerader Fluss a V_i + c V_j mit c/a = −1/v (v = 2β/(1 + β²)) läuft auf der Höhenlinie von T nach M (M zieht an, T stößt ab);
  das Gewicht ist gesetzt (β umgeschrieben). Unter Zeitumkehr kehrt sich die Laufrichtung um.
- **H297/r83**: T ist als J_B-Bild von M definiert (Konvention V1).

## Hypothese H439
Das Vorzeichen von S_A·ê (und damit von Anziehung oder Abstoßung) folgt aus dem Bestand: entweder aus der Hand von G (H267) oder aus der Zeitrichtung S6
zusammen mit der Rolle der Sonden im J_B-Paar (welche Sonde M, welche T ist), und der Austausch gibt im Zyklusmittel eine Kraft mit diesem Vorzeichen.

## Tests
- **T1 Symmetrieklassen:** Für das Paar (A = M, B = J_B(M), Abstand längs ê) die Wirkung von Parität P (x ↦ −x: E ↦ −E, B fest, ê ↦ −ê), Zeitumkehr
  (E fest, B ↦ −B, ê fest), C (E, B ↦ −E, −B), J_B, D, Spiegel der Hand von G (P) auf S_A·ê, B_A·ê, E_A·ê, E_A·B_A und auf die Rolle r_A = sign(b_S(A))
  (+1 für M, −1 für T) tabellieren. Welche Produkte aus {h (Hand, P-ungerade), sign(c) (Zeit, T-ungerade), r_A} haben dieselben Paritäten wie sign(S_A·ê)?
  Ergebnis als Liste der zulässigen Regeln sign(S_A·ê) = σ·(Produkt) mit einem Vorzeichen σ.
- **T2 Zyklusmittel:** J_B² = 1. Für jede Folge von Sprüngen (Sprung, Rücksprung, beliebige Verweilzeiten, auch zufällige Folgen mit Poisson-Zeiten,
  10⁴ Sprünge) Summe der Impulsüberträge auf A und B längs ê, Zeitmittel der Kraft, Varianz. Formel für Mittel (Erwartung 0) und Varianz in Γ, b_3, u.
- **T3 Richtung im Bestand:** Der Fluss aus H319 (a V_i + c V_j, c/a = −1/v) auf der Höhenlinie t = tan(θ/2): Laufrichtung zwischen M und T, Verhalten unter
  t ↦ 1/t (J) und unter Umkehr der Flusszeit (a, c) ↦ (−a, −c). Gibt der Fluss eine Rolle „Quelle/Senke“ (M zieht an), die mit sign(c) aus S6 umkippt?
  Zusätzlich: Erzeugt dieser Fluss eine Lage von S relativ zu einer Richtung (also ê), oder lebt er nur auf der Höhenlinie (ohne Ortsrichtung)?

## Kriterien
- **K1 Vorzeichen:** Eine Regel aus T1 wird vom Bestand ohne neue Wahl erfüllt (Hand oder S6 mit Rolle), sodass sign(S_A·ê) festliegt.
- **K2 Kraft:** Das Zyklusmittel der Kraft ist ungleich null und hat dieses Vorzeichen.

## Urteil (Regel vor der Rechnung)
- **trägt:** K1 und K2 erfüllt.
- **trägt teilweise:** K1 erfüllt oder nur mit einer neuen, benannten Lesart (ein Vorzeichen σ), K2 verfehlt; oder K2 erfüllt mit gesetztem Vorzeichen.
- **widerlegt:** K1 auch mit Lesart nicht erreichbar (keine Regel mit passenden Paritäten), und K2 verfehlt.

## Erwartung vor der Rechnung (teilweise nicht blind)
Nicht blind: S·ê ist P-gerade und T-ungerade (S polar und T-ungerade, ê polar und T-gerade); die Hand von G ist P-ungerade, kann es also allein nicht festlegen
(H424-Falle). Wegen J_B² = 1 ist der Nettoimpuls je Sprung-Rücksprung-Paar exakt null (H438 T2), K2 also voraussichtlich verfehlt: es gibt dann nur
Schwankungen. Offen (blind): ob S6 mit der Rolle r_A eine Regel ohne neue Wahl gibt, ob der Fluss aus H319 eine Ortsrichtung trägt, und die Varianz.
Erwartetes Urteil: trägt teilweise (Vorzeichen nur mit Lesart) oder widerlegt.

## Seed-Liste
Kein Eintrag kann sinken. Braucht das Vorzeichen eine Lesart σ, wäre das ein neues Bit (nicht übernommen); eine Herleitung aus S6 fügt nichts hinzu.
