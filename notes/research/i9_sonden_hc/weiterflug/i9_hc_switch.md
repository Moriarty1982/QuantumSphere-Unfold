# I9 – Beendet der HC die Messung am Mittelpunkt?

Lokale Erkundung auf 32a6bf22, nicht blind. Bezug auf i9_op5_order,
i9_continuous_wall, i9_full_detector sowie die vorhandenen I9-Skripte
i9_wandmessung und i9_dephasierung. Der Erhaltungssatz trägt exakt.
Ein dynamischer Schalter bei t=0 ist aus den untersuchten Termen nicht
hergeleitet. OP5 und die physikalische Messvorschrift bleiben offen.

## Drei getrennte Voraussetzungen

Die Alternativen des gemessenen Systems seien mit zwei normierten
Paarzuständen M₀ und M₁ korreliert. Bei einer reinen Dephasierung
multipliziert ihr Skalarprodukt die ursprüngliche Nebendiagonale.
Für bedingte Zeiger-Hamiltonoperatoren H₀,H₁ gilt mit ℏ=1

    d〈M₁|M₀〉/dt = i〈M₁|(H₁−H₀)|M₀〉.

Ab dem Abschaltzeitpunkt genügt identische Zeigerdynamik bis auf eine
skalare Phase, um den Betrag zu erhalten. Insbesondere können die zwei
Flugrichtungen unterschiedliche Uᵣ und Uₗ haben. Entscheidend ist, dass
beide bedingten Alternativen demselben Uᵣ⊗Uₗ unterliegen. Die Unitarität
des H512-Flugs folgt aus Tᵀ=−T und D†=D. Das erhält jeden Startwert.
Der Vergleich eines einzelnen ankommenden Arms mit dem anderen im
offenen Streumodell ist eine andere Messgröße.

## HC als möglicher Schalter

P±=(I±B)/2 sind Projektoren, B vertauscht die beiden H512-Hälften
mit den bekannten Vorzeichen. P± D P±=0, aber die Querabbildung
P∓ D P± hat Rang 7. Für reelles m=√15/(4t³) ist der Querblock von
iT+mD in den im Skript konstruierten Basen stets invertierbar, denn
sein Determinantenbetragsquadrat ist

    (m²+64) ((m²−8)²+4m²)³ / 65536 > 0.

Diese Aussage gilt für reguläres t. Am Mittelpunkt selbst ist der
H512-Generator singulär. Einmalige Projektion stabilisiert den Port
nicht. Das ist von der Erhaltung der Gesamtkohärenz zu unterscheiden.

Beide H561-Kontaktoperatoren a,b erfüllen P± h P±=0 und Rang(P∓ h P±)=8.
Auch a−b hat Rang 16, der durch gemeinsame Drehung der Feldbasis erhalten
bleibt. H561 ist eine räumliche Übertragung. Die Zuordnung von a,b zu
bedingten Messzweigen ist selbst eine Zusatzannahme. Die symmetrischen
Profile P3,P4 haben bei null maximale Pulsrate und die Hälfte der
Pulsfläche noch vor sich. Keine vorhandene Vorschrift setzt die
bedingte Kopplung auf der zweiten Hälfte auf null.

Im Zusatzmodell A (HC als Z-Basis je Zeiger, bedingte Y-Drehung) werden
beide Hälften getrennt ausgeführt. Eine unbeobachtete Aufzeichnung
der beiden Zeigerports am Mittelpunkt ist eine Kopie der Portinformation
in Hilfsqubits. Sie misst nicht das steuernde System. Ohne Aufzeichnung
und bei vollem Puls ist r am Ende 0. Mit Aufzeichnung und vollem Puls
ist r=1/4. Wird die zweite Hälfte weggelassen, ist r in beiden Fällen
1/2. Das ist ein Gegenbeispiel zur Gleichsetzung von Aufzeichnung und
Abschalten, keine Herleitung des Modells A aus H512.

## Konkreter geordneter Kontakt

Für das symmetrische Paar p aus f und Lf und die zweite Alternative
−(U₅₇₁⊗U₅₇₁)p geben die gegensinnig angeordneten H561-Kontakte a,b
nach Normierung in den beiden Kernbasen (e₀,e₈)

    M₀ = σₓ/√2,   M₁ = (σₓ−√3 σ_z)/(2√2).

Das sind Koeffizientenmatrizen eines Paars, keine Dichtematrizen.
Diese Präparation ist bedingt auf den Wandkontakt. Insbesondere
ist die zweite nackte Schalenalternative nicht neutral unter D₁+D₂.
Die Kontaktrechnung erfolgt in der bisherigen phasenbereinigten
Konvention. Erst die Ausgänge in den Kernmoden sind hier die Daten des
H512-Weiterflugs bei null, da D K=0. Eine dynamisch eindeutige Erzeugung
der beiden Eingangsalternativen folgt daraus nicht.

Exakt tr(M₀† M₁)=1/2. Beide Einsondenzustände sind I₂/2 im Kern.
Mit reellen Drehmatrizen gilt M₁=R(30°) M₀ R(30°)ᵀ=R(60°) M₀.
Die Faktorisierung in zwei unabhängige Zeiger ist hier nicht gegeben.
22,5° folgt nur im anderen Modell mit r=cos²(2α) auf dem kleinsten
positiven Zweig. η=artanh(r) ist ebenfalls eine zusätzliche Identifikation.

## HC am Gegenende

Nach H512 bis ±1 werden alle vier Paare von HC-Ausgängen berücksichtigt.
Die Summe der unnormierten komplexen Kreuzterme ist weiterhin 1/2,
weil die Projektoren vollständig sind. Die normierten bedingten Werte
sind verschieden. Im verschränkten Beispiel ergeben sich ohne vorherige
Aufzeichnung 0,82956 für gleiche und 0,10003 für ungleiche Ports, mit
unbeobachteter Aufzeichnung der beiden Kernports am Start 0,62932 und
0,38064. Ein vollständiger lokaler spurtreuer Kanal auf den Zeigern
allein verändert nach dem Abschalten den reduzierten Systemzustand
nicht. Eine bedingte Auswahl kann dies sehr wohl. Der Wert 1/2 ist
kein Mittelwert der bedingten Beträge und keine Trefferwahrscheinlichkeit.

## Lokal reproduzieren

- python -B notes/research/i9_sonden_hc/weiterflug/i9_hc_switch.py prüft die exakten Identitäten mit SymPy
  und den H512-Transport aus i9_full_detector.py mit Startabstand 0,003125.
- python -B notes/research/i9_sonden_hc/weiterflug/i9_hc_switch_check.py prüft die Modell-A-Schaltung
  und bildet die bedingten Kernzustände mit zwei 16-dimensionalen
  Ausgängen und Hilfsqubits in Qiskit ab. Sie nutzt dieselbe H512-Routine
  mit Startabstand 0,00625 und polarer Korrektur des Rundungsfehlers.
  Unabhängig ist die Auslese, nicht der zugrunde liegende ODE-Code.

Die gleichnamigen txt-Dateien enthalten die Ausgaben. Die lokale
Wolfram Engine war nicht aktiviert. Keine Registeränderung.
