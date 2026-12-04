# Vorab H436 · Energie-Leck zwischen Materie-Frame und Dual-Frame

Datum 04.12.2026, vor der Rechnung. Anlass: Frage und Idee des Autors vom 04.12.2026 (21:49 MEZ): „mal angenommen die kopplung würde existieren,
müssten die frame dann nicht ein wenig ineinander leaken? … ein klein wenig energie aus dem masse frame in den tachyon frame … quasi selbst das
austauschteilchen oder das medium lokal erzeugt … im materieframe könnte das evtl. nicht sichtbar sein, weil … durch ein zurückleaken auf dem
anderen frame ausgeglichen wird, dann wäre das wahrscheinlich nur über den elektromagnetischen fluss sichtbar“.
Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H436, k666 (gegen `origin/main` und
offene Zweige geprüft; H435/k665 vergibt der Seed-Thread).

## Vorwissen geprüft
- **H296** (`frames_e_b_h296/`, A3, A4): Frames auf der Achse b_S. R reines E-Feld, M E ⊥ B mit |B|/|E| = β_sym, P Nullfeld, T |B|/|E| = 1/β_sym.
  Ein Schub lässt s = E² − B² + 2i E·B fest; **M → T ist ein Wechsel des Zustands, erreichbar nur über die Dualitätsdrehung** (s ↦ e^(−2iα) s).
  Fließender Anteil b_3 = 2β/(1 + β²) = 0,844041; γ_L = u/|L|.
- **H297/r83** (`achse_konvention_h297/`, Teil A und N): J_B (E ↔ B) tauscht M und T; J_B und D (z ↦ iz) wirken an den Frames gleich auf den Zustand,
  **unterscheiden sich aber in der Richtung von E × B** (J_B und T kehren sie um, D erhält sie). Port der Frames ½(1 + T) = Energieanteil von E;
  Kompensator ½(1 + J_B) = gemeinsamer Teil von M und T.
- **r07 / r02.4**: ob der Dualitätswinkel physikalisch oder Eichfreiheit ist, ist im Bestand offen. Ein Leck M ↔ T wäre ein zeitabhängiger Dualitätswinkel.
- **H319** (`beta_grenzfaelle_h319/`, Teil D): J-ungerade Flüsse halten ein J-Paar fest; M zieht an, T stößt ab (Rate 0,635372 je Tiefe, dimensionslos);
  Gewicht ist β umgeschrieben (Umbenennung).
- **H286/H287** (`stroemungslehre_h286/`, `nullteiler_haftung_h287/`): dort heißt „Leck“ der negative Assoziator (Leck-Scherung), ein anderes Objekt;
  hier nicht gemeint.
- **H301** (`higgs_ablesung_h301/`): rotierendes Kondensat mit Rate ω gibt nur Verhältnisse (m₀²/ω² = 2 − γ_L), keine Skala.
- **r56, H283, I7, I8/H350/H351**: Negativ-Schluss OP5 (Λ als Eingabe); der Bestand hat keine Länge; ein Vermittler bräuchte eigene Skala
  (I7 Auslöser 3); Casimir-Brücke braucht eine nicht gesetzte Zahl für ω·ε.
- **H344** (`zwei_arme_ablenkung_h344/`): Zwei-Sonden-Bild (M-Sonde β_sym, T-Sonde 1/β_sym, P Licht).
- **H434** (`chirale_kopplung_h434/`): chirale Kopplung W = ⟨V_Re, G V_Im⟩ koppelt Sektoren, nicht Frames; |W| = 3/2 fest, nur die Phase trägt.
  Kein direkter Anschluss, aber dieselbe Lehre: eine Kopplung, die nur in einer Phase sitzt, ist für Beträge unsichtbar.

## Hypothese H436
Zwischen M und T gibt es im Bestand einen Austauschweg. Ein kleines Leck von M nach T mit Rückleck ist im Mittel energieerhaltend, für M netto
unsichtbar und nur im Energiefluss E × B sichtbar. Das Leck erzeugt lokal einen Vermittler oder ein Medium mit eigener Skala, die OP5 (Λ) braucht.

## Modell der Rechnung
Homogene Felder E, B (3-Vektoren). Frames normiert auf u = E² + B² = 1: M: E = x̂/√(1+x), B = β ŷ/√(1+x), x = β², β = β_sym = 0,5494056; T = J_B(M).
Scheibe: (b_S, b_C, b_3) = (E² − B², 2E·B, 2|E × B|)/u, b_S² + b_C² + b_3² = 1. Wege: Dualitätsdrehung R_α (z ↦ e^(iα) z, z = E + iB),
J_B (E ↔ B), D = R_(π/2), T (B ↦ −B), Parität, Schübe, räumliche Drehungen.

## Tests
- **T1 Platz (K1):** Welche Wege des Bestands führen M in T? Schübe (s fest) ausschließen, R_α mit α = π/2 und J_B nachweisen. J_B R_α J_B berechnen
  (Erwartung R_(−α): das Rückleck T → M ist das J_B-Bild des Lecks, also S1). Wirkung von R_α auf der Scheibe (Erwartung: Drehung um die b_3-Achse um 2α).
- **T2 Energie (K2):** Symbolisch für beliebige E, B (nicht nur ⊥): u, S = E × B und der Maxwell-Spannungstensor T^(ij) unter R_α; s unter R_α.
  Für α(t) = α₀ sin ωt: Zeitmittel von u, S und vom Energieanteil von E, den M liest (Port ½(1 + T)); Formel und Zahl für α₀ = 0,1.
  Für den Sprung J_B: u, S, s.
- **T3 Sichtbarkeit (K3):** Welche Wege ändern S bei festem u? Duality allein, J_B, Zusammensetzungen von R_α mit räumlichen Drehungen.
  Impulsübertrag beim vollen Leck über J_B (ΔS). Kraft auf eine ruhende Probeladung in M (F = qE): erste und zweite Ordnung in α, Zeitmittel.
  Qiskit: Scheibe als Qubit (b_S → Z, b_C → X, b_3 → Y), Leck als Gatter, Port-Anteil über die Zeit; dazu H = (Δ/2)Z + gY (J-ungerade Lücke)
  als virtuelles Leck: maximale und mittlere Übergangswahrscheinlichkeit gegen g/Δ.
- **T4 Skala (K4):** (a) Jede J_B-gerade Energie auf der Scheibe (Funktion von u, |S|, |s|, invariant unter b_S ↦ −b_S) gibt E_M = E_T: Leck resonant,
  keine Lücke, keine Reichweite. (b) J_B-ungerade Energie (b_S, die Lagrange-Dichte): Lücke Δ/u = 2/γ_L; Zeitskala, Amplitude g/Δ, Verschiebung g²/Δ
  in Einheiten von u. (c) Trägt der Spannungstensor das Leck? (Wenn T^(μν) unter R_α invariant ist, sieht die Gravitation das Leck nicht.)
  (d) Dimensionszählung: Welche Größe des Lecks trägt eine Einheit, die nicht von u oder einer gesetzten Rate kommt?
- **T5 Medium:** Dichte des geleckten Anteils (Zeitmittel des T-Anteils) als Funktion von u; Zustandsgleichung (skaliert mit u oder konstant?).

## Kriterien
- **K1 Platz:** Es gibt einen Weg des Bestands von M nach T ohne neues Feld, mit dem Rückleck als Bild unter S1.
- **K2 Energie:** u (und T^(μν)) bleibt längs des Lecks erhalten, exakt oder im Mittel über einen Zyklus.
- **K3 Sichtbarkeit:** Der Leckweg ändert E × B (Richtung oder Betrag), während u und die von M gelesenen Größen (Port-Anteil, Kraft auf ruhende
  Ladung) im Zyklusmittel netto null bleiben.
- **K4 Skala:** Das Leck liefert eine dimensionsbehaftete Größe (Rate, Lücke, Reichweite oder Dichte) ohne neue Zahl, also aus den Einträgen der
  Seed-Liste und den Messzahlen Z6, Z7, und diese Größe kann als Λ-Dichte wirken (konstant, w = −1).
- Zahlenvergleiche mit ρ_Λ (etwa ρ_Λ^(1/4) ≈ 2,3 meV gegen Neutrinomassen) zählen nicht als Treffer (Lehre aus H315).

## Urteil (Regel vor der Rechnung)
- **trägt:** K1, K2, K3 und K4 erfüllt.
- **trägt teilweise:** K1 und K2 erfüllt und genau eines von K3, K4 (oder eines nur mit einer neuen, benannten Setzung).
- **widerlegt:** K1 oder K2 verfehlt, oder K3 und K4 beide verfehlt (dann ist das Leck nur der zeitabhängige Dualitätswinkel aus r07, ohne Vermittler).

## Erwartung vor der Rechnung (nicht blind für K1, K2)
K1 und K2 stehen analytisch fast fest (H296 A4; Dualitätsinvarianz von Energie und Poynting-Vektor ist Lehrbuchwissen, Deser–Teitelboim). Erwartet:
Duality-Leck lässt E × B unverändert (K3 nur über J_B mit räumlicher Drehung), und J_B-gerade Energien geben keine Lücke (K4 nein).
Erwartetes Urteil: widerlegt oder trägt teilweise. Blind sind: T3 (welche Wege S ändern, Kraft auf Probeladung, Mittelwerte), T4(b)–(d), T5.

## Seed-Liste
Kein Eintrag kann sinken: Das Ziel (Skala für Λ) steht nicht auf der Liste (sie gilt für Leptonen, Bosonmassen und Ω_m). Würde das Leck eine eigene
Rate oder Kopplung brauchen, stiege die Liste um eine Zahl. Bezug: S1 (Frame-Gleichberechtigung), falls das Rückleck ihr Bild ist; Z1 (β_sym) geht
nur als Eingabe ein.
