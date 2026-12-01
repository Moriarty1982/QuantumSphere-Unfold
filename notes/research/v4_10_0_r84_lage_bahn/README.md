# v4.10.0-r84: Die Lage der Generationen ist nicht begründet; Paritäten, Ablesungen und die zwei Bilder der Generationen als eine Bahn (H298, H299, H300)

Runde ohne eigene Rechnung; sie hält die drei Tests H298, H299 und H300 fest. Der Autor hat den Strang „Grund für die Lage der
Generationen“ am 30.11.2026 angehalten. Das Register von v5.7.0 (r80 mit r81.8) ist veröffentlicht und bleibt unverändert: keine Zeile
und kein Wert bewegt sich. Rundentext: `rounds/v4100_r84_round.tex` (an `sources/research/parts/v4100-post-release-layers.tex`
angehängt, Label `sec:v4100-r84-position-orbit`). Nicht zu verwechseln mit dem Ordner `v4_10_0_r84/` der alten v4.9.0-Serie.

| Teil | Test | Inhalt | Status |
|---|---|---|---|
| r84.1 | H298 (k515) | Die Prüfgleichung erzwingt orthonormale Richtungen (600/600 Suchläufe) | numerisch, blind; kein Beweis |
| r84.2 | H298 (k515, k515c) | Paritäts-Satz: Lage „keine Gerade“ ⇔ Einzel-Paritäten der Generationen ⇔ kein ungerades Kernwort ⇔ Summenfeld · Summenstrom = 0; der Abschluss wählt die Gerade | hergeleitet, nicht blind; (d) nachträglich |
| r84.3 | H299 (k516) | Berichtigung der Lesart aus H298: Gerade Vorzeichenmuster sind in jeder orthonormalen Lage Automorphismen; die Lage „keine Gerade“ zeichnet nur die ungeraden Muster aus | Berichtigung, nicht blind |
| r84.4 | H299 (k516) | Die Paritäten sind keine Symmetrie der Ablesungen: Σa² = 3 + √2 S, gemeinsame Parität = Phase π/3 − δ, N̂ und volles Modell weit außerhalb der Fenster | Vorzeichenregeln nicht blind, Zahlen blind |
| r84.5 | H299 (k516) | Kernwörter bis Grad 6 (34 491 Wörter) legen in der Lage ohne Gerade kein Vorzeichen fest; Kopplung Feld mal Strom nur mit dem Re-Sektor auf der Strom-Geraden; x_ν = 2φ widerlegt | Ausgang blind |
| r84.6 | H300 (k517) | Die zwei Bilder (drei Felder auf drei Richtungen, H293; ein Feld mit drei Kopien, H247) sind eine Bahn U_k = Θ^k U₀ mit Θ = ψ∘g | hergeleitet, nicht blind |
| r84.7 | H300 (k517) | Massen als Spektrum eines Operators C(d) aus Θ; Elektron auf der g-festen Richtung; ein Vorzeichen bleibt gesetzt | Form nicht blind, Zahlen blind |
| r84.8 | H300 (k517) | Der umlaufende Strom erzeugt den Shift nicht; das vereinte Bild wählt keine Lage (σ = ±1 wie H293); Strom-Tripel auf einer Geraden erfüllt die Prüfgleichung nicht | blind |

Im Rundentext heißt die Abbildung Θ (in den Notizen zu H300 τ), weil τ in r82.13 schon die Händigkeit bezeichnet.

Urteile: H298 trägt teilweise, H299 trägt teilweise, H300 trägt teilweise. Bilanz: Die Lage „keine Gerade“ (gleichwertig zu SÂ)
bleibt die einzige Setzung dieses Strangs und ist nicht hergeleitet. Prüfung: Guard-Linter (`scripts/qsc_audit/guard_linter.py`)
meldet 0 Treffer. Der Bau läuft in der CI („paired-documents“).
Quellen: `notes/research/hilbert_shift_felder_2026_11_24/lage_grund_h298/`, `paritaet_massen_h299/` und `bilder_zusammen_h300/`.
Guards unverändert; OP1–OP5, C5, C6/T2 offen. Keine Veröffentlichung, kein Zenodo-Schritt.
