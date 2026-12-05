# Vorab H486 · Ist der Tiefen-Erzeuger des Bestands auf der Spiegel-Leiter der Fluss von J_B?

Datum 06.12.2026 (00:25 MEZ), vor der Rechnung festgeschrieben. Rechnung k717 (Python, sympy/numpy/mpmath), Gegenprobe k717b (Wolfram,
exakt). Ordner `tiefe_fluss_jb_h486/`. Modell: Fable für Hypothese, Kriterium, Vorwissen und Urteil; Rechnung durch ein kleineres Modell.
Anlass: mögliche nächste Frage aus `s6_spiegel_lesart_h485/Ergebnis_H485.md`; der Autor hat sie auf der Karte gewählt („Tiefe = Fluss von
J_B? (H486)“).

**Blindheit: überwiegend nicht blind.** Beim Schreiben dieser Notiz ist auf Papier klar geworden: (i) Die Streckung D aus H371 ist auf jedem
Grad ein Vielfaches der Eins (Euler-Grad plus Gewicht) und kann deshalb nicht der Schub sein, der die Stufen −k … k trennt. (ii) Der Fluss
e^{sJ_B} wirkt auf der Höhenlinie als t ↦ (t + tanh s)/(1 + t·tanh s), also als der Schub aus H285, der R nach M führt. (iii) Die
geometrische Reihe Σ_{k≥1} 2·q^k = 1 hat die Lösung q = 1/3. Blind sind K2 (Turm), die Varianten in K3 und die Fundstellen in K4.

## Vorwissen geprüft
- **H371** (`tiefe_logarithmus_h371/`): konforme sl(2) längs der Tiefe e₈: D = E + 3/2 (Spiegel), P₈ (Null), P₈ + K₈ (Verdrehung);
  „Tiefe = ln r“ ist die Spiegel-Lesart; der Bestand wählt nicht zwischen D und P₈.
- **H275, H276**: Verschieben längs der Wand ist Einstein-Addition, Tiefe = Rapidität; Null-Fluss: Tiefe = Geschwindigkeit (gesetzt).
- **H285, H296, H319**: Schub quer zum Feld wirkt auf der Höhenlinie als t ↦ (t + tanh η)/(1 + t·tanh η); R → M ist ein Wechsel des
  Beobachters mit der Rapidität artanh β_sym; unter J ist der Schub gerade, fest sind ±1.
- **H438** (`jb_sprung_austausch_h438/`): J_B = Dualität ∘ Schub(2η_M) auf den Feldern (J_B als Sprung).
- **H483–H485**: Höhenlinie = projektive Gerade der Kern-Ebene; der Schub-Erzeuger hat dort die Matrix von J_B; sein Fluss erhält im Turm
  die Spiegel-Leiter W_k mit Raten −k … k; je Seite klingt ein Frame-Zustand ab.
- **H271, H288, H316** (`beta_lorentz_h271/`, `eingabe_halb_h288/`, `naehe_casimir_h316/`): ½ ln 3 = artanh ½ liegt bei −0,68 σ im
  m_W-Fenster (Lesart Tiefe = β, nicht blind); die glatte Zählung gibt γ_s = 2 und artanh(1/γ_s) = ½ ln 3; die Nähe zum Zählpostulat besteht
  nur bei Gewicht 2 und allen Spins (H316, widerlegt als Folge der Form der Regel). **H375**: Ratenverhältnis 3 : 1 ⇒ ½ ln 3 über H275.
- **H45**: Maske ε = artanh β_sym. **H480**: eine Seite allein gibt die Exponenten j bzw. j + 1.
- Nicht gefunden: die Gleichsetzung des Flusses e^{sJ_B} auf der Leiter mit dem Schub R → M und eine Zählsumme mit den Abklingraten der
  Frame-Zustände.

## Hypothese
Der Schub, der in der Spiegel-Lesart die Rolle der Uhr hat (H485), steht im Bestand: Es ist der Schub aus r70/H285, der den Beobachter von R
nach M führt, mit der Rapidität als Tiefe (H275). Die Streckung D aus H371 ist es nicht. Der abklingende Frame-Zustand vom Grad k hat in der
Tiefe η die Amplitude e^{−kη}. Zu prüfen ist, ob daraus eine Zählung folgt und welche Zahl sie gibt.

## Aufbau und Kriterien
Kern-Ebene, Sym^k (k = 1 … 8), Turm (n = 4, k ≤ 5; n = 8, k ≤ 3), Leitern S_k und W_k wie in k716.
- **K1 (welcher Erzeuger, nicht blind):** (a) e^{sS} mit S = Matrix von J_B wirkt auf t als Einstein-Addition mit tanh s; R (t = 0) wird bei
  s = artanh β_sym nach M geführt, P (t = ±1) bleibt fest, T wird nur über den Gegenpol erreicht. (b) D = E + w ist auf Sym^k ein Vielfaches
  der Eins und vertauscht mit ρ_k(S); ∂_e und die spezielle konforme Abbildung längs e ändern den Grad und vertauschen nicht mit ρ(S).
  **Erfüllt**, wenn (a) exakt gilt und (b) zeigt, dass kein Element der Tiefen-sl(2) aus H371 auf W_k wie der Schub wirkt.
- **K2 (Turm, blind):** Der Fluss f ↦ f∘e^{−sJ_B} führt den Frame-Zustand von R (Fortsetzung von x_e^k bzw. der zu R gehörigen Potenz auf W_k)
  bei s = artanh β_sym in den von M über, bis auf einen Faktor; die P-Zustände werden mit e^{∓ks} skaliert (Reste, n = 4 und 8).
  **Erfüllt**, wenn die Reste < 10⁻⁹ sind.
- **K3 (Zählung mit Abklingraten; die Hauptvariante nicht blind, die übrigen blind):** Gewicht eines Zustands in der Tiefe η: Intensität
  e^{−2kη} (Hauptvariante) oder Amplitude e^{−kη}; Zahl je Spin N = 2 (je Seite einer) oder 1; Summe über k ≥ 1 gleich 1. Dazu die Varianten
  mit Casimir-Exponent √(k(k + 2)) und mit k + 1 statt k. Für jede Variante η und die Lesarten β = η (Null-Fluss, H276) und β = tanh η
  (Rapidität, H275) gegen das Fenster [0,549074; 0,549784]. Erwartet für die Hauptvariante: e^{−2η} = 1/3, η = ½ ln 3 = 0,549306.
  Zahl der Varianten im Fenster und Quote (Zufallscheck: wie viele der Varianten-Kombinationen treffen). **Erfüllt**, wenn die Hauptvariante
  mit einer der zwei Lesarten im Fenster liegt und höchstens zwei der übrigen Kombinationen.
- **K4 (steht das im Bestand? Fundstellen):** (a) Wo führt der Bestand den Schub R → M als Fluss mit der Rapidität als Tiefe (r70, H275,
  H285, H296)? (b) Gibt es eine Regel, die die Summe der Intensitäten der abklingenden Zustände gleich 1 setzt (Normierung, Unitarität,
  Portgewichte), oder ist das neu? (c) Welche Lesart (β = η oder β = tanh η) verlangt der Bestand an dieser Stelle? **Erfüllt**, wenn (a)
  belegt ist und (b), (c) aus Regeln des Bestands folgen.
- **K5 (Kontrolle):** N = 2 mit Casimir-Fläche: β = 0,5494056; ½ ln 3 = artanh ½ = 0,5493061.

## Urteil, vorab festgelegt
- **trägt:** K1 bis K4 erfüllt. Dann steht die Tiefe als Schub im Bestand, und die Zählung mit Abklingraten folgt ohne neue Setzung.
- **trägt teilweise:** K1 und K2 erfüllt (der Schub von J_B ist der Schub R → M des Bestands, D ist es nicht), K3 oder K4 nicht oder nur als
  Lesart.
- **widerlegt:** K1 oder K2 verletzt.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Senken könnte der Test Z1 oder den Teil C2 von S2 nur bei „trägt“ und nur, wenn der Autor die Lesart
½ ln 3 statt des Zählpostulats ins Register nähme (seine Entscheidung; hier nicht vorgeschlagen). Sonst bleibt die Zahl gleich. ½ ln 3 gegen
m_W ist ein Vergleich mit schon gesehenen Daten und zählt nicht als Vorhersage.

## Grenzen, vorab
Die Hauptvariante in K3 ist beim Schreiben gefunden und nicht blind; die Zahl ½ ln 3 ist aus H271 bekannt. Die Varianten-Liste ist klein
und vorab fest. W_k ist über V_C definiert. Flacher Raum, n = 4 und 8.
