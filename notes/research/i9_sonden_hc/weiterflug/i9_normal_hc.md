# I9 – Normalenumkehr, HC-Dualität und gemeinsamer Weiterflug

Lokale Erkundung auf 32a6bf22, nicht blind. Bezug auf H512 (k743, k743b),
H561 (k830), i9_dual_surface.md, i9_continuous_wall.md und i9_hc_switch.md.
Das Vorzeichenargument trägt für bestimmte räumliche Wandterme. Ein
gemeinsamer bedingter Hamiltonoperator ab dem Mittelpunkt folgt daraus
im untersuchten Modell nicht. OP5 und die Messvorschrift bleiben offen.

## Flugrichtung und Messalternative

Eine Messalternative umfasst beide Sonden. Für den Erhalt von
r = |⟨M₁|M₀⟩| genügt die gleiche unitäre Paarentwicklung Uᵣ⊗Uₗ
in beiden Alternativen, bis auf eine globale Phase. Die beiden
Flugrichtungen dürfen verschiedene Uᵣ und Uₗ haben. Eine Symmetrie,
die die Flugrichtungen vertauscht, legt die Abhängigkeit von der
Messalternative noch nicht fest. Für bedingte Hamiltonoperatoren gilt

    d⟨M₁|M₀⟩/dt = i⟨M₁|(H₁−H₀)|M₀⟩.

Bei verschiedenen H kann r für spezielle Anfangszustände ebenfalls
konstant sein. Deshalb wird der Überlappungsbetrag unten direkt geprüft.
Ein passiver Wechsel der Koordinaten dreht auch das Präparations- und
Auslesesystem mit. Der aktive Vergleich hier hält beides fest.

## Welche Vorzeichen heben sich auf?

B = J_B ist der HC-Tausch, L = B C₁₆ die duale Vierteldrehung.
K hat die Spalten e₀ und e₈. Im mitdrehenden Wandrahmen gilt mit
G = L(I−4KKᵀ)/2, h(n) = L L(n) G und g = dΘ/dρ

    M(n,g) = iωL + κh(n) − gG.

Die räumliche Tiefe ρ und die tangentiale Richtung n sind getrennte Größen.
Die beiden I9-Richtungen (e₁±e₂)/√2 stehen senkrecht aufeinander.
Konjugation ergibt in dieser Ebene die folgenden Vorzeichen.

| Operator | L | h(n) | G | D |
|---|---|---|---|---|
| B | − | − | − | − |
| L | + | − | + | − |

Damit gilt −B M(n,g) Bᵀ = M(n,g) bei umgekehrtem Durchlauf und
gleichem lokalen g. Außerdem gilt L M(−n,g) Lᵀ = M(n,g) bei Umkehr
der tangentialen Richtung. Die zweite Gleichung setzt einen zusätzlichen
Richtungswechsel voraus. In der Feldbasis ist mit S(Θ) = exp(ΘG)

    M_f(Θ) = S(Θ) M(n,0) S(Θ)ᵀ.

Für das gespiegelte Profil Θ(−ρ) = Δ−Θ(ρ) erhält man bei festem n
und umgekehrter Geschwindigkeit −B M_f(Δ−Θ) Bᵀ = M_f(Θ−Δ).
Mit B_Δ = S(Δ) B erhält man rechts exakt M_f(Θ). Diese Gleichheit
betrifft den räumlichen Transfer. M_f ist im Allgemeinen nicht
antihermitesch. Die Addition von ρ̇ M_f zum zeitlichen Generator
ist wie in i9_continuous_wall.md eine zusätzliche Testannahme.

## H512 auf dem Kern und in der Schale

Für reguläres t gilt H₅₁₂(t) = iT/√15 + D/(4t³). H512 startet
ursprünglich bei t = 1/2. Die Rechnung verwendet die einseitige
Fortsetzung mit ausgespaltener Phase exp(iD/(8t²)). Am Punkt selbst
gibt es keinen endlichen H₅₁₂(0). Wegen DK = 0 hat der betrachtete
Kernzustand wohldefinierte einseitige Anfangsdaten. B und L drehen
D um. Selbst wenn man dieses Vorzeichen durch eine weitere Umkehr
ausgleicht, bleibt die Kopplung des Kerns an die Schale zu prüfen.

Für P aus B, L und B_π/₂ sei N = (I−KKᵀ)(PTPᵀ−σT)K.
Beide Vorzeichen σ werden unabhängig geprüft, damit auch eine
zusätzliche Vorzeichenumkehr bei T erfasst wird. Die Tabelle gibt
NᵀN in Einheiten von I₂ vor dem Faktor 1/15 an.

| P | σ = +1 | σ = −1 |
|---|---:|---:|
| B | 28 | 28 |
| L | 48 | 8 |
| B_π/₂ | 52 | 4 |

Jeder dieser Unterschiede führt aus dem Kern heraus und kann daher
keine skalare Phase sein. Bei einem Paar liegen die beiden Beiträge
in Schale ⊗ Kern und Kern ⊗ Schale. Sie sind orthogonal. Dieser
Einwand gilt auch für die beiden konkreten Kontaktzustände.

## Nachträgliche Prüfung aller Winkelverschiebungen

Auch bei additiver Wandkopplung in der I9-Ebene gibt es zwei
unabhängige Prüfungen. Setze ℓ = KᵀLK, F = (I−KKᵀ)TK und wähle
Q als Projektion auf e₃…e₇ und e₁₁…e₁₅. Jeder Wandblock
W = (I−KKᵀ) h(n) K erfüllt QW = 0 und LW = −Wℓ. Das gilt weiter
nach Rahmendrehung und Konjugation durch B oder L. Die Terme L, G
und D haben keinen Kern-Schale-Block. Damit bleiben bei jeder
Wandstärke zwei von der Wand unbeeinflusste Anteile

    X = (F−LFℓ)/2,   LX = Xℓ,   XᵀX = 2 I₂,
    Y = QF,          LY = −Yℓ,  YᵀY = 10 I₂.

Schreibe R(a) = exp(aL). Wegen der verschiedenen Drehgeschwindigkeiten
auf Kern und Schale wirkt S(δ) durch Konjugation auf X als R(2δ)
und auf Y als R(−δ). B allein ergibt (LX, −LY), L allein (X, −Y).
Für Gleichheit bis zum Vorzeichen σ muss insbesondere Y auf σY
gehen. Daraus folgen die einzigen möglichen Winkel modulo 2π.

| Transformation | σ | δ aus Y | Quadrat des verbleibenden Unterschieds auf X in Einheiten I₂ |
|---|---:|---:|---:|
| S(δ)B | +1 | −π/2 | 4 |
| S(δ)B | −1 | π/2 | 4 |
| S(δ)L | +1 | π | 0 |
| S(δ)L | −1 | 0 | 8 |

Die einzige Übereinstimmung ist S(π)L = −I. Sie hat von vornherein
dieselbe Wirkung auf jeden Operator. Eine zeitabhängige Wahl von δ
erzeugt außerdem einen Term proportional zu G, der beide Prüfungen
unverändert lässt. Das Ergebnis gilt für diese Transformationen,
die I9-Wandebene und die genannten Generatoren.

## Überlappung am gegenüberliegenden Detektor

Für die bisherige bedingte Präparation am geordneten Wandkontakt sind
die normierten Koeffizientenmatrizen in der Kernbasis

    M₀ = σₓ/√2,   M₁ = (σₓ−√3 σ_z)/(2√2).

Es gilt tr(M₀† M₁) = 1/2. Nach dem Kontakt wird nur H512 verwendet.
Ein gemeinsamer Weiterflug erhält die Hälfte exakt. Als Gegenrechnung
erhält ausschließlich die zweite Alternative auf beiden Armen aktiv
P Uᵣ Pᵀ und P Uₗ Pᵀ. Präparation und Detektorrahmen bleiben fest.
Das ist eine zusätzliche Zuordnung, keine Vorhersage für das Experiment.
Für die vollständigen Zustände vor einer Auswahl einzelner Detektorports
ergibt sich am Ende bei |t| = 1

| P | Startabstand 0,00625 | Startabstand 0,003125 |
|---|---:|---:|
| I | 0,50000000 | 0,50000000 |
| B | 0,03933538 | 0,03933463 |
| L | 0,06170152 | 0,06170213 |
| B_π/₂ | 0,17527281 | 0,17527325 |

Die beiden Startabstände dienen der numerischen Kontrolle. Die
Messgesetzfrage lässt sich auch unabhängig von diesen Zahlen prüfen.
Im Zusatzmodell A sei H_int = g(t) Z_c ⊗ (Y₁+Y₂), der HC je Zeiger
in der Z-Basis dargestellt. Setzt man bei Normalenumkehr g → −g
und konjugiert beide Zeiger mit Z, heben sich beide Vorzeichen auf.
Der ursprüngliche bedingte Kopplungsterm bleibt wirksam. Seine
Eigenzweige zum Steuerbit haben weiterhin entgegengesetzte Vorzeichen.
Bei zwei gleich großen Pulshälften mit je π/8 im Exponenten je Sonde
hat man am Mittelpunkt r = 1/2. Qiskit ergibt zum Schluss r = 0 bei
doppeltem Vorzeichenwechsel, r = 1 bei bloßer Pulsumkehr und r = 1/2
bei abgeschalteter Kopplung oder gemeinsamer unbedingter Drehung.
Die Pulsfläche wurde hier zur Gegenprobe vorgegeben.

Die beiden Kontaktzustände sind maximal verschränkt. Beide Einsonden-
Reduktionen sind I₂/2. Aus der Überlappung allein folgt kein Winkel
je Sonde. Im unabhängigen symmetrischen Zeigermodell A liefert
r = cos²(2α) den kleinsten positiven Winkel α = π/8 für r = 1/2.
η = artanh(r) liefert dann ½ ln 3 unter der zusätzlichen Identifikation
von r mit der dimensionslosen Geschwindigkeit. Das Zählpostulat bleibt
unverändert.

## Reproduktion ab Projektwurzel

- `python -B notes/research/i9_sonden_hc/weiterflug/i9_normal_hc.py` prüft die Matrixidentitäten exakt in SymPy.
- `python -B notes/research/i9_sonden_hc/weiterflug/i9_normal_hc_check.py` prüft Modell A mit Qiskit und
  verwendet für den Paarflug die H512-Routine aus i9_full_detector.py.

Die gleichnamigen txt-Dateien enthalten die Ausgaben. Die lokale
Wolfram Engine meldete fehlende Aktivierung. Eine Wolfram-Gegenprobe
liegt daher nicht vor.
