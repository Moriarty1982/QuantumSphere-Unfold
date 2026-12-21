# I9 – Endet die Messkopplung durch räumliche Trennung am Mittelpunkt?

Lokale Erkundung auf 32a6bf22, nicht blind. Der Mittelpunkt bleibt bei
t = 0. Die drei Fragen sind die Reichweite der Wechselwirkung, der
Zeitpunkt des Austritts und die bis dahin aufgebaute Überlappung.

**Ergebnis.** Die direkte lokale W1-Wechselwirkung zwischen Kern und
Sonden endet bei disjunkten Stromträgern. Der gemeinsame Messzeitpunkt
legt diesen Austritt nicht fest. Für eine symmetrische Durchquerung
mit endlicher Ausdehnung kann bei t = 0 die halbe Wirkung erreicht
sein, während die Kontaktstärke gerade maximal ist. Der Kontaktverlust
allein bestimmt weder die Pulsfläche noch die bedingten Messzustände.

## Einordnung im Projekt

- Die [Idee I9](../../v4_10_0_w1/Zurueckgestellte_Ideen.md#L144)
  setzt den gemeinsamen Mittelpunkt bei t = 0. Die [Bahnvariante mit
  Ablenkung](../../erkundung_flache_frames_sonden_2026_12_06/Aufbau_Erkundung.md#L33)
  lässt die Schale den Vorbeiflug umlenken. Die räumliche Lesart des
  Halos ist dort eine Hypothese. [H349](../../gedankenexperiment_proben_2026_11_26/spinorband_kubisch_h349/Ergebnis_H349_Spinorband_Kubisch.md)
  verklebt die äußeren Enden der Lichtlinie.
- Ein [Austrittskandidat im OP5-Halo](../../../../sources/research/parts/v470/32_atlas_and_op_promotion.tex#L543)
  benötigt eine Randlage in mindestens einem der beiden Kriterien
  ρᵣ ≤ εᵣ und ρₕ ≤ εₕ und einen nach außen gerichteten Schritt.
  Sind bei t = 0 beide Ungleichungen strikt und die Größen stetig,
  bleibt ein offenes Intervall im Halo. Ein Randtreffer allein
  spezifiziert auch noch keine bedingte Zeigerdynamik.
- Die [H561-Rampe P2](../../wandprofil_feldgleichung_h561/Vorab_H561_Wandprofil_in_der_Feldgleichung.md#L26)
  hat konstante Winkelrate auf [0,d]. Man kann ρ(0) = d als Austritt
  in positiver Richtung setzen. Dann wurde die ganze Rampe durchlaufen.
  Bei ρ(0) = d/2 verbleibt die Hälfte. P3 und P4 haben Ausläufer.
  H561 verfolgt einen räumlichen Transfer. Die Kopplung an einen
  bedingten Messzeiger bedarf einer zusätzlichen Vorschrift.

## Direkter Kontakt in W1

Im Materieframe M mit Signatur (+,−,−,−) folgt aus der
[torsionsbereinigten W1-Wirkung](../../v4_10_0_w1/Wirkung_W1_Dixon_U1.md#L28)
bei additiven Strömen j = j_K + j₁ + j₂ der Kreuzterm

    ℒ = −(3κ/8) j_K · (j₁+j₂).

Wenn j_K mit keiner Sonde einen gemeinsamen Raumzeitbereich besitzt,
verschwindet dieser Term lokal. W1 enthält weitere Wechselwirkungen.
Die Trennung beseitigt auch kein bereits ausgesandtes Feld. Der
[statische OP5-Vergleich](../../op5_bifocal_response_2026_11_18/OP5_J_Signierter_Profilantrieb.md#L9)
illustriert mögliche Ausläufer selbst bei kompakter Quelle.

W1 verwendet den Gesamtstrom der Weyl-Felder. Ein Vertauschen der
Sonden bei gleichem Gesamtstrom ändert den Kreuzterm nicht. Die
Zuordnung des Lichtpulses zu j_K, die Wahl seines Profils und die
Abbildung auf bedingte bosonische Zeiger sind Testannahmen. Ein für
beide Alternativen identischer Skalar allein erzeugt keine Messung.
Der OP5-Vergleichskeim aus r80 und die kosmologische Lesart I3 werden
hier nicht verwendet.

## Endliche Pakete und gerichteter Lichtpuls

Lokales Beispiel bei c = 1 im selben M-Koordinatensystem. Die
Koordinatenzeit τ ist in der Mitte null. Eine Umrechnung in die
dimensionslose H512-Zeit wird nicht vorausgesetzt. Für j_K = n_K(1,k)
mit |k| = 1 und j₁,₂ = n₁,₂(1,±v u) mit |u| = 1 sind die Faktoren
im Stromprodukt 1 ∓ v k·u. Beim Querdurchgang sind beide eins.
Die örtliche Überlappung muss separat integriert werden.

Die drei Dichten seien kugelförmig, räumlich konstant im Innern,
jeweils auf Integral eins normiert, mit gleichem Radius a in M.
Dies ist eine kinematische Prüfung lokal erhaltener Modellströme.
Eine selbstkonsistente W1-Lösung ist damit nicht behauptet.
Für die gerade Bahn ist der Mittenabstand d = v_rel |τ| mit
v_rel = |k ∓ v u|, der Änderungsrate des Abstands in M. Für 0 ≤ d ≤ 2a
liefern die beiden Kugelkappen

    V(d) = π(4a+d)(2a−d)²/12,      V₀ = 4πa³/3.

Für d ≥ 2a verschwindet V. Der Austritt ist bei τₑ = 2a/v_rel > 0.
Bei seitlichem Mindestabstand b < 2a erhält man entsprechend
τₑ = √(4a²−b²)/v_rel. Bei b = 2a berühren sich nur die Ränder.
Ein beschränkter Volumenterm liefert dabei keine endliche Pulsfläche.

Das Zeitintegral von V(d)/V₀² ist 9/(8π a² v_rel). Der bis τ ≥ 0
erreichte Anteil für z = τ/τₑ in [0,1] lautet

    F(z) = 1/2 + 4z/3 − z² + z⁴/6.

Insbesondere F(0) = 1/2, F(1/2) = 89/96 und F(1) = 1. Für negative
Zeiten gilt F(−z) = 1−F(z). Auch bei anderen geraden Pulsprofilen
folgt aus der Symmetrie dieselbe Halbierung am Mittelpunkt.

**Gegenprobe auf der gebogenen Bahn.** Setzt man die H349-Kurve als
räumliche Bahn ein, wähle x₁,₂ = ±(x,x³) mit konstanter Bahngeschwindigkeit
v und τ(x) = ∫₀ˣ √(1+9s⁴) ds/v. Das Zentrum des Lichtpulses sei (0,−τ).
Dann gilt d₁,₂² = x² + (τ ± x³)². Die Gewichte im Integral über x sind
τ′(x) ± 3x². Beide Profile sind einzeln gerade. Sie können aber
verschieden breit sein. Bei a = 0,35 und v = 0,6 ergeben sich die
Austrittszeiten 0,572847 und 0,642978 sowie integrierte Stromprodukte
2,523606 und 2,489715. Das Beispiel prüft Gleichzeitigkeit und Symmetrie.
Bahnmaßstab, Radius und Geschwindigkeit sind frei gewählt.

## Was der Punktgrenzfall leistet

Ein beschränkter Puls mit verschwindender zeitlicher Breite hat
verschwindende Fläche. Bei fest normierten räumlichen Kugeln wächst
die Fläche hier wie 1/a². Ein endlicher Punktimpuls kann separat
durch g_ε(τ) = A f(τ/ε)/ε mit ∫f = 1 angesetzt werden. Für gerades f
und einen festen bedingten Generator gilt

    ∫ von −∞ bis 0 g_ε = A/2,
    lim_{τ↓0} lim_{ε↓0} ∫ von −∞ bis τ g_ε = A.

Für den auslaufenden Zustand ist also der gesamte Impuls maßgeblich.
Die Wahl eines Halbwerts am Sprung rechtfertigt keine Halbierung des
Streuwerts. Der Grenzfall unendlicher Lichtenergie in I9 legt weder
die räumliche Normierung des Stroms noch die Zeitfläche A fest.

## Kontrollrechnung in Modell A

Nur für die Schaltungsprobe wird der zeitliche Verlauf des direkten
Stromprodukts als Rate einer bedingten Y-Drehung angesetzt. Die Normierung
ist beim geraden Querdurchgang auf insgesamt A = π/4 je Sonde gesetzt.
Die beiden unabhängigen Zeiger haben r = |cos(2α₁) cos(2α₂)|.

| Ort im Puls | α je Sonde | r vor und nach gemeinsamem Weiterflug |
|---|---:|---:|
| Eintritt | 0° | 1 |
| Mittelpunkt | 22,5° | 1/2 |
| Halbe Zeit vom Mittelpunkt bis zum Austritt | 41,71875° | 0,0130615 |
| Austritt und danach | 45° | 0 |

Ein zusätzlicher Faktor, der ausschließlich den einlaufenden Teil
mit unveränderter Stärke zulässt, liefert 1/2 bis zum Detektor. Wird
der verbleibende Puls auf die ursprüngliche Fläche normiert oder der
volle Durchgang so verschoben, dass der Austritt bei null liegt,
erhält man wieder 0. Der W1-Kreuzterm enthält keinen solchen
Richtungsfilter. Bei unveränderter Umrechnung und verschiedenen Radien
a = √2, 1, 1/√2 ergeben sich nach vollständiger Trennung die Werte
1/2, 0, 1. Das sind Beispiele für die Abhängigkeit von der Stärke.

## H512 und der geordnete Wandkontakt

Der [H512-Lauf](../../erkundung_flache_frames_sonden_2026_12_06/kern_dritte_mode_h512/Vorab_H512.md#L26)
startet bei t = 1/2. Wie in [i9_hc_switch.md](i9_hc_switch.md) wird
die einseitige Fortsetzung mit abgespaltener Phase exp(iD/(8t²))
und Kerndaten bei null geprüft. Der Projektor P = KKᵀ mit K = [e₀,e₈]
misst interne Moden. Für H = iT/√15 + D/(4t³) und t ≠ 0 gilt

    DK = 0,   ((I−P)HK)† ((I−P)HK) = (14/15) I₂.

Die Stärke bleibt auf beiden Seiten gleich. Für p = ‖Pψ‖² erhält man
aus dem Querblock |p′| ≤ 2√(14/15)√(p(1−p)). Integration von
arccos √p ab p(0) = 1 ergibt für |t| ≤ 1 die Schranke
p ≥ cos²(√(14/15)|t|) ≥ 0,32321. Sie gilt durch Mischung auch für
die hier verwendeten Einsondenzustände. Am Gegenende beträgt der
interne Kernanteil numerisch 0,67671. Das ist keine Ortswahrscheinlichkeit.
Der [Kontakt aus v5-r136](../../../../sources/research/parts/v5-research-layers.tex#L16990)
liefert auf der jeweils anfangs unsichtbaren W-Spalte ebenfalls
eine positive quadrierte Kontaktableitung 1/30 + 1/(64t⁶).

Beide bedingten Kontaktzustände aus i9_hc_switch haben schon am
Start r = 1/2. Derselbe unitäre Paartransport erhält diesen Wert
bis zu den Detektoren vor jeder Portauswahl, auch bei weiterlaufender
interner Mischung. Die beiden Startabstände 0,00625 und 0,003125
geben übereinstimmend 1/2. Diese Paarzustände sind verschränkt.
Die Zerlegung in zwei unabhängige Winkel folgt daraus nicht.
Für unabhängige symmetrische Zeiger mit r = 1/2 ergibt sich auf
dem kleinsten positiven Zweig α = π/8. Die zusätzliche Zuordnung
η = artanh(r) gibt dann η = (ln 3)/2. OP5 und Zählpostulat bleiben offen.

## Lokale Reproduktion

- `python -B notes/research/i9_sonden_hc/weiterflug/i9_contact_loss.py` prüft Kugelkappen, H512 und den
  Kontakt in SymPy und verwendet die vorhandene H512-Integration.
- `python -B notes/research/i9_sonden_hc/weiterflug/i9_contact_loss_check.py` integriert die geraden
  Durchgänge unabhängig über Zylinderschalen, prüft die gekrümmte
  Bahn mit der Kappenformel und simuliert die Zeiger in Qiskit.

Die gleichnamigen txt-Dateien enthalten die Ausgaben. Die lokale
Wolfram Engine meldete fehlende Aktivierung.
