# Vorab H567 (k836): Steht die Viertelzelle aus H565 im Bestand?

**Stand:** 11.12.2026, vor jeder Rechnung festgeschrieben. Auftrag des Autors (Karte nach H565): „Viertelzelle im Bestand prüfen“.
Hypothese, Kriterium und Vorwissen: Claude Fable 5.2. Rechnung und Gegenprobe folgen (Sonnet-Subagent, Python exakt und Wolfram).

## Anlass
H565 (k834, rückwärts bestimmt) fand: Hat das Band je Umlauf eine Viertelzelle Versatz (x = n/2 + ¼), sind die Ablesungen zu OP2
(Versatz ½ nach zwei Umläufen) und OP3 (Kern bei 45°, Zellenwinkel α = π) eine einzige Bedingung. Das war eine gesetzte Lesart.
H567 fragt, ob der Bestand diese Kopplung selbst enthält und ob er die Viertelzelle erzwingt.

## Aufbau (nur Bestand)
- Wandalgebra i² = −1, j² = k² = +1, gekräuselte Wand u(ℓ) = s·i + cos(Kℓ)·j + sin(Kℓ)·k = Ad_d(Kℓ)(s·i + j), d(θ) = exp(θ·i/2)
  (H280, k787 P1). Zelle = Ganghöhe 2π/K, also Ad-Winkel 2π je Zelle; Viertelzelle = Ad-Winkel π/2, halbe Zelle = π (Monodromie,
  H551), ganze Zelle d(2π) = −1.
- Kern-Ebene der Wand und ruhender Strahl wie in H479 (k709): Wörterbuch D(χ): 1 ↦ 1, e₈ ↦ cos χ·j + sin χ·k (χ = 0 ist D1,
  χ = π/2 ist D3), dazu DW (G-verträglich, komplexe Einheit am e₈-Anteil). „Ruht“ heißt L_u v = 0 für das Bild v des Kern-Strahls.
- Naht der Kette: je Umlauf dreht die Spiegelrichtung um τ₀ (mod 2π), τ₀ = −2·arctan(3/√2), cos τ₀ = −7/11.

## Hypothese und Kriterien
- **H567a (Viertelzelle = Kern ruht).** Auf der gekräuselten Wand ruht ein reeller Kern-Strahl unter D(χ) genau an den Stellen
  Kℓ ≡ χ ± π/2 (mod 2π), also eine Viertelzelle und eine Dreiviertelzelle hinter der Stelle, an der die Spiegelrichtung der Wand auf
  der Kern-Achse liegt, und der ruhende Strahl ist dort 45° bzw. 135° (K = ⅔). Unter DW ruht nirgends ein reeller Strahl.
  *Erfüllt*, wenn die Lösungsmenge von L_{u(ℓ)} v_κ = 0 in (ℓ, κ) für beide s genau diese ist. *Nicht erfüllt* bei jeder weiteren
  oder fehlenden Lösung.
- **H567b (Versatz ½ an derselben Zelle).** Der Versatz ½ aus H270 ist S(2π) = −1. Geprüft wird, an welchem Bruchteil der Zelle die
  Zustandswirkung d(θ) (und X ⊗ X auf dem Paarraum) erstmals −1 bzw. die Halbverschiebung gibt. *Erfüllt*, wenn die Ablesung B aus
  H565 (Halbverschiebung bei einer halben Zelle, also dem Doppelten der Viertelzelle) mit dem Versatz ½ des Bestands zusammenfällt,
  das heißt wenn d(π) auf einem Bestandsraum (Strang, Paarraum, Kern-Ebene unter D(χ)) wie S(2π) = −1 wirkt. *Nicht erfüllt*, wenn −1
  erst bei der ganzen Zelle steht und die halbe Zelle nur die Seiten tauscht.
- **H567c (erzwingt die Kette die Viertelzelle?).** Nach m Umläufen steht die Spiegelrichtung bei m·τ₀ (mod 2π) gegen den Start.
  *Erfüllt*, wenn für D1 oder D3 und ein m ∈ {1, 2, 3, 4} exakt m·τ₀ ≡ χ ± π/2 (mod 2π) gilt (der Kern ruht dann nach m Umläufen
  ohne weitere Wahl), oder wenn eine Bestandsgleichung die Lage χ der Kern-Achse gegen die Spiegelrichtung festlegt. *Nicht erfüllt*
  sonst. Zur Einordnung wird der kleinste Abstand von m·τ₀ zu den Ruhestellen in Zellen ausgegeben (kein Kriterium, kein Fenster).

## Urteilsregel
a, b und c erfüllt: trägt. a und genau eines von b, c: trägt teilweise. Nur a: nur umbenannt (H479 an der gekräuselten Wand, die
Viertelzelle ist dann die Lage der Kern-Achse quer zur Spiegelrichtung, also die Wahl des Wörterbuchs). a nicht erfüllt: widerlegt.

## Erwartung (offen gesagt, nicht blind)
- a folgt im Kern aus H479 K2 (ruhende Strahlen nur für u ∝ i ± k) zusammen mit Ad_d(π/2)·j = k. Erwartet: erfüllt. Blind sind nur
  die Vollständigkeit über alle (ℓ, κ, χ, s) und der Fall DW an der gedrehten Wand.
- b: erwartet nicht erfüllt. d(2π) = −1 steht an der ganzen Zelle, d(π) ist die Monodromie (H551: Strang A ↔ C, Paarraum σ_x,
  Ordnung 4 auf Strängen). Die Ablesung B aus H565 läse dann die Monodromie, nicht den Versatz aus H270.
- c: erwartet nicht erfüllt, weil τ₀/π irrational ist (k786, Niven). Abstände nach H563: m·c mod 1 = 0,6402; 0,2804; 0,9207; 0,5609.
- Gesamterwartung: nur umbenannt.

## Vorwissen geprüft
- H479 (k709): ruhender Kern-Strahl nur bei 45°/135°, nur unter D1/D3, nicht unter DW; W′ ⇔ Z2 und u² = 0 unter D1, Lesart gesetzt.
- H547 (k816): J_B-invariante Kernstrahlen ±45° = B± unter e₀ ≙ CC, e₈ ≙ AA, gleichwertig mit T1, nur umbenannt.
- H551 (k820): Zustandswirkung der Monodromie eindeutig d(±π); vier Umläufe bringen den Strang zurück.
- H270 (k487), H545 (k814): Versatz ½ = S(2π) = −1; auf dem Ring nur umbenannt, kein β.
- H380, H386, H472, H484: Z2 ⇔ Kern fair unter C ⇔ zweite Zeitumkehr 45° gegen C; Viertelphase z ↦ iz führt D1 in DW über (H479).
- H290, H295: Kern-Phase = dreifache Richtungs-Phase (Kern 45° ⇔ δ = π/12); das ist bekannt und zählt hier nicht als Treffer.
- H563, H565: Kette hat 4 + c Zellen (c = τ₀/2π), Viertelzelle 3,75; H565 rückwärts bestimmt.
- Strang Z2 ist seit 03.12.2026 angehalten; dieser Test ist der vom Autor gewählte Anschluss an H565, keine Wiederaufnahme des Strangs.

## Frame und Versatz
Rahmenfreie Wandalgebra, Rechnung in Wandeinheiten, keine Abbildung nach M, das m_W-Fenster geht in kein Kriterium ein. Werkzeuge:
exakte lineare Algebra (invariant), keine Lehrbuchformel mit Frame-Bezug.

## Seed-Liste
Senken könnte der Test Z2 (K = ⅔), falls a, b und c erfüllt sind und die Kette die Ruhelage ohne Wahl liefert. Erwartung: Zahl gleich
(6 Zahlen, 1 Bit, 8 Setzungen).

## Werkzeuge
Python/sympy exakt (`k836_test_h567.py` → `k836_out.txt`), Gegenprobe Wolfram (`k836b_gegenprobe.wl` → `k836b_out.txt`). Kein Qiskit
(keine Schaltung), kein HDL-Vergleich (kein endlicher Auswahl-Ablauf).
