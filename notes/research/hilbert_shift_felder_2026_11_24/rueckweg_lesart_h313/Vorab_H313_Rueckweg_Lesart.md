# Vorab-Notiz H313 (k537): Liefert der Rückweg des Bestands eine eigene Zahl für β?

Stand 30.11.2026, vor der Rechnung. Anlass: Der Autor wählt aus der Weggabel von H312 („prüfe das mal mit dem rücklauf zuerst dann und das
postulat“). Diese Notiz betrifft den Rückweg; das Zählpostulat folgt als H314. Bezug: OP1; k395, H275 bis H277, H285, H311, H312. Nummern
H313, k537 gegen `main` und offene Zweige geprüft (frei).

## Frage
H312: Im Bestand läuft der Übergang über den HC in beide Richtungen; kohärent 1 : 1, in Gewichten Rückweg : Hinweg = x = (1 − b)/(1 + b).
Setzt man diesen Rückweg in den Fluss an der Wand ein (t′ = A + B t², H277/H285), entsteht dann eine eigene, dritte Zahl für β neben dem
Zählpostulat (0,5494056) und der Null-Lesart (½ ln 3 = 0,549306), und liegt sie im Fenster der W-Masse?

## Vorwissen geprüft
- **H277/H285:** t′ = A + B t² von R aus, t(s) = A tan(√(AB) s)/√(AB); Fenster B/A ∈ [−0,0042; +0,0086] bei Tiefe p₀ = ½ ln 3 und A = 1.
  H285 C1/C2: Für B < 0 endet der Fluss bei t* = 1/√(−B/A); „T erreichbar“ verlangt B/A > −x.
- **H276:** Spiegel-Lesart ½, Verdrehung 0,612151, Null 0,549306; Familie ρ = tanh(qp)/q.
- **k395:** Die Schleifen L2 und L3 landen bei b = ½, x = ⅓, β = 1/√3 (Hopf-Punkt), nicht bei der Zahl des Modells. Das ist die Zahl der
  Runde ohne Wand und bekannt; sie wird hier nicht noch einmal als Befund gezählt.
- **H312:** Gewichte Rückweg : Hinweg = x (⅓ an den Fixpunkten, β_sym² für M); Gegenwelle des Zustands M: (1 − β)/(1 + β).
- **H278:** Wörtliche Lesart −3 : 1 (B/A = −⅓: 0,5316; −3: 0,4275) liegt außerhalb.
- Suche nach „Rückweg“ zusammen mit „Lesart“ und „selbstkonsistent“ unter `notes/research/hilbert_shift_felder_2026_11_24/`: kein weiterer Vorbefund.

## Suchrichtung (rückwärts) und was vorab feststeht (nicht blind)
- Das Fenster verlangt |B/A| ≤ 0,0086. Ein Rückweg von der Größe x (0,30) oder √x (0,55) liegt um mehr als eine Größenordnung daneben.
  Dass die Kandidaten K1 bis K4 unten bei der Tiefe p₀ außerhalb des Fensters landen, steht damit vorab fest; blind sind nur ihre Zahlen.
- Auf Papier: B/A = −x heißt t* = 1/√x = 1/β. Der Fluss von R aus endet dann genau bei T. Das ist der Rand „T erreichbar“ aus H285 C2.
- Offen (blind): ob eine der selbstkonsistenten Zahlen eine Bestandsgröße trifft (1/γ_L, 1/√3, β_sym), bei welcher Tiefe die Kandidaten M
  erreichen, und wie dicht Treffer im Fenster liegen, wenn man Potenzen von x zulässt.

## Kandidaten (fest, vor der Rechnung)
Normierung A = 1 (Anschluss aus H275), Tiefe p₀ = ½ ln 3, Start R (t = 0). Der Rückweg wird aus der einen Runde des Bestands genommen:
- **K1:** B/A = −x (Gewichtsverhältnis als Rückweg, Vorzeichen des Schubs),
- **K2:** B/A = +x (Vorzeichen der Verdrehung),
- **K3:** B/A = −√x (Amplitude zum Gewichtsverhältnis), **K4:** B/A = +√x.
Jeweils in zwei Fassungen: (a) selbstkonsistent, x = β² mit der abgelesenen Zahl β selbst; (b) mit dem Fixpunkt der Schleifen, x = ⅓.
Das kohärente Verhältnis 1 : 1 gibt die bekannten Lesarten ½ und 0,612151 (H276) und ist kein neuer Kandidat.

## Rechnung (k537 Python, k537b Wolfram exakt bzw. mit hoher Genauigkeit)
- **Teil A:** die acht Zahlen β aus K1 bis K4, (a) und (b); Lage zum Fenster; Abstand zu β_sym, ½ ln 3, 1/γ_L, 1/√3.
- **Teil B:** für jeden Kandidaten die Tiefe s_M, bei der M (t = β_sym) erreicht wird, und die Tiefe von P und T; Vergleich mit den
  Tiefen des Bestands für M: p₀ = 0,549306, η_b = −ln β = 0,598918, arctan β = 0,502375, artanh β = 0,617492.
- **Teil C:** Rand „Fluss endet bei T“ (K1) exakt; was er für die Leiter bedeutet (Lage von M, P, T in der Tiefe).
- **Teil D (Kontrolle der Trefferdichte):** B/A = ±xⁿ und ±(√x)ⁿ für n = 1 bis 8 mit x = β_sym² und x = ⅓: Wie viele dieser 64 Werte
  liegen im Fenster? Diese Liste ist Kontrolle, kein Kandidat: Eine Potenz hat im Bestand keine Herkunft aus der Runde.
- **Teil E (rückwärts):** Welche Zahl von Runden n mit Rückweg xⁿ bräuchte das Fenster und das Zählpostulat (B/A = +0,0018)?

## Entscheidungskriterien (fest)
- **Treffer:** Ein Kandidat aus K1 bis K4 liegt mit seiner Zahl im Fenster [0,549074; 0,549784] (beide Werkzeuge).
- **Zweites Kriterium (unabhängig von p₀):** Ein Kandidat erreicht M bei einer der vier Bestandstiefen mit |Δs| ≤ 3·10⁻⁴ (das ist die
  halbe Fensterbreite, in Tiefe umgerechnet).
- **Urteil:** *trägt*, wenn ein Kandidat das erste Kriterium erfüllt. *Trägt teilweise*, wenn nur das zweite erfüllt ist. *Widerlegt*,
  wenn keines erfüllt ist.
- **Was nicht zählt:** Treffer aus Teil D oder E (Potenzen); eine Übereinstimmung mit 1/√3, die nur k395 wiederholt; Abgleich mit φ.

## Erwartung (vor der Rechnung)
Widerlegt. Erwartet werden für K1(a) etwa 0,534, für K2(a) etwa 0,57, für K3(a) etwa 0,52 und für K4(a) etwa 0,58 (Überschlag von Hand),
alle weit außerhalb. Offen ist, ob eine davon eine Bestandsgröße trifft und ob das zweite Kriterium greift.

## Folge
Unabhängig vom Ausgang: Register bleibt beim Zählpostulat, OP1 bleibt offen, keine Companion-Runde aus diesem Thread. Kurzfassung und Wiki
bekommen einen Absatz.
