# Ergebnis H518: Zwei zulässige Zählungen über einen dritten Frame verbinden

**07.12.2026.** Vorab-Notiz `Vorab_H518.md` (Commit 38e422a, Ergänzung K3 Commit 0f2a48b, beide vor der Rechnung). Hauptrechnung
`k749_zaehlungen_dritter_frame.py` (Python, mpmath), Ausgabe `k749_out.txt`; Gegenprobe `k749b_gegenprobe.wl` (Wolfram-Kernel), Ausgabe `k749b_out.txt`.
Beide Rechnungen stimmen auf 12 Stellen überein. Keine Warnungen.

## Urteil
**Widerlegt.** K1 ist nicht erfüllt: Kein Paar zulässiger Zählungen gibt β_sym im Fenster der W-Masse, weder als Spiegel über R (V1) noch als
Schub ab R (V2). Der nächste Wert liegt 0,0175 neben β_sym, also rund fünfzigmal weiter als die halbe Fensterbreite. K2 ist für V1 analytisch
ausgeschlossen (S1). Über P (V3) gibt es kein reelles Verhältnis. Seed-Liste: **Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).**

## Befund

**Katalog (unterscheidbare Durchstoßpunkte, alle Spins):**

| Regel | Spektrum | Gewicht | γ |
|---|---|---|---|
| S1 | √(j(j+1)) | 1 (Register von R) | 0,161586 |
| S2 | √(j(j+1)) | 2 (DL/Meissner) | 0,237533 |
| S3 | √(j(j+1)) | 2j + 1 (Ghosh–Mitra, Register von P) | 0,274067 |
| E1 | j + ½ | 1 | 0,153174 |
| E2 | j + ½ | 2 | 0,220636 |
| E3 | j + ½ | 2j + 1 | 0,257700 |
| Kontrolle ABCK | √(j(j+1)), nur j = ½ | 2 | 0,127384 |

Die Kontrolle bestätigt den Bestand: S2/ABCK = 1,8646998, V1 gibt β = 0,5494056.

**Paare (15, beide Lesarten):** Die Verhältnisse liegen zwischen 1,055 und 1,789. Für V1 bräuchte es 1,8647, für V2 1,1968. Kein Paar trifft.
Am nächsten kommen S3/E1 unter V1 (β = 0,5319) und S2/S3 unter V2 (β = 0,4988). Das größte zulässige Verhältnis (1,789) bleibt unter γ_L:
Unter V1 reicht keine zulässige Kombination bis zu β_sym.

**Rückwärts (nicht Teil des Urteils):** Als Partner von S2 bräuchte V1 genau γ = 0,127384, also die ABCK-Zahl selbst. Unter V2 bräuchte
S2 einen Partner mit γ = 0,2843 (oder 0,1985); der nächste zulässige Wert ist S3 = 0,2741, 3,6 % daneben. Die Verbindung über R ersetzt die
ABCK-Zählung also nicht. Sie verlangt sie unter einem anderen Namen zurück.

**K2 (Zuordnung):** Unter V1 liegen die beiden Frames spiegelbildlich um R (M und M̄). S1 verlangt für gespiegelte Frames dieselbe Zählung,
also Verhältnis 1. Damit kann V1 nie ein Verhältnis ≠ 1 zwischen zwei zulässig und S1-treu zählenden Frames liefern. Unter V2 ist ein Frame R,
der nach dem Register (op1_entropy_count) mit Gewicht 1 zählt (S1 oder E1). Seine Paare mit S2/S3/E2/E3 geben β = 0,68 bis 0,81. Das ist zu schnell.

**V3 (über P):** P ist Fixpunkt jedes Schubs. Die einzige Bestandsabbildung durch P ist J_B mit Rapidität iπ/2, cosh(iπ/2) = 0, und das
Doppelverhältnis (A, J_B A; P, P̄) ist für jedes A gleich −1. Über P gibt es keine Zahl.

## K3: Zählweise als Messbasis (Marcs Ergänzung, Erkundung)
- Alle vier Frames sind in **derselben** Achse b_S diagonal (H297): R 1 : 0, M 0,768 : 0,232, P ½ : ½, T 0,232 : 0,768; quer zur Achse zeigen
  alle ½ : ½. Kein Frame hat eine eigene Zählbasis. Die Achse ist die gemeinsame Konvention des Dualitätsrahmens; die Frames unterscheiden sich
  nur in der Reinheit.
- In dieser gemeinsamen Basis gibt das Register von R eine Zählung von 1 je Spin, das von P alle 2j + 1 (op1_entropy_count). Das sind S1 und S3,
  beide zulässig. Ihr Verhältnis 1,696 gibt unter V1 β = 0,508, unter V2 0,808, beide außerhalb.
- Zu Marcs Frage, ob das Zählen das System in den Zustand zwingt: Im Bestand legt das Zählen nicht die Achse fest, sondern liest sie in einer schon
  gemeinsamen Basis ab. Der Unterschied zwischen U(1) (Achse) und SU(2) (keine Achse) entspricht hier dem Unterschied zwischen einem Frame mit
  reinem Register (R, eine Richtung) und dem maximal gemischten Lichtpunkt P (keine Richtung). M liegt dazwischen und gibt keine feste Zahl. Die
  Regel „Gewicht 2 je Spin“ für M ist deshalb eine Auswahl der Endzustände (C1 in S2), keine Folge einer frame-eigenen Messbasis. Ein Boost entlang der
  Achse bevorzugt die Endzustände, wählt sie aber nicht aus (`op1_u2_boost_2026_11_18/`).

## Berichtigung der Vorab-Notiz (Rechenfehler beim Kopfrechnen, Schluss unverändert)
Die Vorab-Notiz nannte für S3/S2 unter V2 β = 0,4955 und unter V1 β = 0,3802; richtig sind 0,4988 und 0,2672. Das Ziel unter V2 hieß dort 1,19654,
richtig ist 1/√(1 − β_sym²) = 1,19681. Alle drei Werte liegen weiterhin weit außerhalb des Fensters.

## Was hergeleitet, gesetzt, nachträglich ist
- Hergeleitet: die sechs γ-Werte (zwei unabhängige Rechnungen), die Paare, V3 als Satz, K2 für V1 aus S1.
- Gesetzt (vom Test übernommen): Katalog der zulässigen Zählungen, die beiden Lesarten V1/V2, das Fenster.
- Nachträglich: Die Rückwärtsrechnung (V1 braucht genau ABCK) und die Feststellung, dass das größte zulässige Verhältnis unter γ_L bleibt.

## Einordnung
Marcs Idee scheitert nicht an der Geometrie der Frames, sondern an den Zahlen: Zulässige Zählungen liegen zu nah beieinander (Verhältnisse bis 1,79).
γ_L = 1,8647 braucht eine Zählung, die viel weniger Zustände sieht als jede zulässige; das ist genau die ABCK-Zählung mit nur j = ½. Das Modell bleibt
auf die T-Regel angewiesen, die in der Literatur als Unterzählung gilt (`literatur_casimir_gewicht_2026_12_07/`). OP1 offen, Register unverändert.
