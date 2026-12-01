# v5-r02: Der Frame-Tausch auf dem farbigen Block; kopienfeste Größe der Quarks, Ladungsphase und zweiter Tausch (H335, H336, H337, H338)

Runde ohne eigene Rechnung; sie hält die vier Tests H335 bis H338 fest. Der Autor hat den Strang „Frame-Tausch bei den Quarks“ am
02.12.2026 angehalten und die Festschreibung beauftragt. Das Register von v5.8.0 (r85 mit Nachtrag r86) ist veröffentlicht und bleibt
unverändert: keine Zeile und kein Wert bewegt sich. Die Vermutung aus H333 wird nicht nachjustiert. Rundentext: `rounds/v5_r02_round.tex`
(an `sources/research/parts/v5-research-layers.tex` angehängt, Label `sec:v5-r02-frame-swap-quarks`).

| Teil | Test | Inhalt | Status |
|---|---|---|---|
| r02.1 | H335 (k562, k562c) | Die Tausche der Feldgleichung und J3 sind auf den Quark-Bildern exakte Spiegelungen; die Achse hängt an der Kopie (45°, 105°, 165°); das übertragene K ist auf den Bildern keine Größe; die Tausche vertauschen mit der Ladung | hergeleitet; Struktur blind, Abhängigkeit erwartet |
| r02.2 | H335 (k562) | Berichtigung der Begründung von H178: J = L(e₈)⁻¹R(e₈) hat J² = +1 auf ganz 𝕊 | Berichtigung |
| r02.3 | H336 (k563) | Kein ψ-fester Vektor im farbigen Block, 36 ψ-feste quadratische Formen; Produkt zweier Felder eines Bilds liegt im Leptonblock; K_q = ⅓ + tan²χ/6 mit freier Ladungsphase χ | hergeleitet unter der gesetzten Produkt-Ablesung; Zählung und Produkte blind |
| r02.4 | H337 (k564) | G = ½·σ·J_c auf jedem Bild; a·S(t)a ist reiner Kern, K_q = ⅓ längs des Flusses; 22 Abbildungen geben ⅓ oder keinen Wert | hergeleitet, überwiegend blind; Erwartung der Vorab-Notiz war falsch |
| r02.5 | H337 (k564c), k565 | K_q = ⅓ + tan²χ/(6cos²(t/2)); Fluss dreht Kern und Richtung des Produkts gegenläufig; Tausch spiegelt t/2 an 45° und lässt χ fest; χ = θ aus k376; berichtigt einen Satz der Notiz H337 | hergeleitet, nachträglich gerechnet; Berichtigung |
| r02.6 | H338 (k565) | Zweiter Tausch ρ ↦ 1/ρ: Multiplikation mit e₇, e₁₅ (zwölf Abbildungen); wirkt auf Leptonblock und Quark-Produkt gleich; auf Quarkfeldern nur Vierteldrehung (alles vertauscht mit J_c); keine Symmetrie von D_θ; feste Produkte ohne Treffer | hergeleitet; Liste und Verhalten blind |

Urteile: H335 trägt teilweise, H336 trägt teilweise, H337 trägt teilweise (in der Sache negativ), H338 widerlegt (nur Umbenennung, Regel
vorab festgeschrieben). Bilanz: zwei gemessene Zahlen (K_d, K_u) am Anfang, zwei freie Winkel am Ende; der Kreis zu k376 ist geschlossen.
Es bleibt: Der Tausch der Feldgleichung ist ein anderer als das J aus k376 und bei Quarks nicht gebrochen; der Tausch von Kern und Richtung
ist keine Symmetrie von D_θ; ρ = 1 der Leptonen ist gesetzt (H247). Prüfung: Guard-Linter (`scripts/qsc_audit/guard_linter.py`) meldet
0 Treffer. Der Bau läuft in der CI („paired-documents“).
Quellen: `notes/research/hilbert_shift_felder_2026_11_24/frame_tausch_quarks_h335/`, `kopienfeste_groesse_quarks_h336/`,
`ladungsphase_fluss_h337/` und `zweiter_tausch_h338/`.
Guards unverändert; OP1–OP5, C5, C6/T2 offen. Keine Veröffentlichung, kein Zenodo-Schritt.
