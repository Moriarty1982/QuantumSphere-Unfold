# v4.10.0-r81: Nachtrag vor der Veröffentlichung von v5.7.0 – Vorzeichenbit als Setzung SÂ, Eindeutigkeit von J, Sektordrift, Rapiditätslesart (H271–H280)

Runde ohne eigene Rechnung; sie fasst zehn am 29.11.2026 nach dem Register r80 gerechnete Tests zusammen und ergänzt das Register von
v5.7.0 (r81.8). v5.7.0 war beim Schreiben reserviert, nicht veröffentlicht; r80 bleibt unverändert, das Register von v5.7.0 ist r80 mit r81.8.
Rundentext: `rounds/v4100_r81_round.tex` (an `sources/research/parts/v4100-post-release-layers.tex` angehängt, Label `sec:v4100-r81-addendum`).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r81.1, r81.2 | H272 (k489) | Spektrum blind für das Bit, kein Spiegel der Feldgleichung, (X₀X₁)X₂ = −τκ(ψ), σ = Â; **Setzung SÂ** (Â = +1, Entscheidung des Autors 29.11.2026), gesetzt und nachträglich; messbare Form \|U_e1\|² = 0,68078 (0,64902), kein neuer Test | trägt teilweise |
| r81.3 | H274 (k491) | J = −G² − 5/4 einzige Involution aus G (bzw. g₂-invariant); Schur-Komplement: nur ±\|k\|, ±k₈-Moden der Kompression unphysikalisch; Versatz ½ für alle Definitionen | trägt teilweise (Erkundung) |
| r81.4 | H273 (k490) | freie Sektorwinkel: Minima π/12 (Im), π/6 (Re), Mittel π/8; heute höchstens Re-Drift (Atomuhren) | trägt (führende Ordnung) |
| r81.4a | H279 (k496) | HC-Schleife zieht π/6 an und vergisst φ; Messung bricht den Sektortausch nur mit positiven Gewichten (φ* zwischen π/12 und π/6, φ bräuchte w = −1,6058); Kohärenz verstärkt die Drift; mit Qiskit | widerlegt |
| r81.5 | H271 (k488) | Korridor β ∈ [0,549074; 0,549784] (2σ); ½ ln 3 bei −0,68σ, nicht blind, p 3,5–23 % | trägt teilweise |
| r81.6 | H275 (k492) | Wand = Schub, Rapidität additiv bei Phasenanschluss; Casimir nur Produkt; neue Setzung „innerer Feldwert = Lage in der äußeren Wand“ | trägt teilweise |
| r81.7 | H276 (k493) | Feldregel: Spiegel tanh, Verdrehung tan, u² = 0 ⇒ Verhältnis = Tiefe; Null-Einheit genau bei ≥ 2 Wänden mit ≥ 1 Spiegel; gesetzt bleibt u² = 0 an der Wand zu M und Spiegel-Lesart ½ | trägt teilweise |
| r81.7a | H277 (k494) | u = A n₊ + B n₋, u² = −AB: u² = 0 ⇔ Wand ohne Rückweg; Stabilität gibt nur AB ≥ 0, Seitentausch und Intensität verlangen \|A\| = \|B\|; kein Grund im Bestand | widerlegt |
| r81.7b | H278 (k495) | Kopienwechsel-Erzeuger G unterscheidet die Seiten nur an einer Spiegelwand; dort sind Hin- und Rückweg seine Eigenrichtungen (Eigenwerte ∓½, Seiten ∓3/2), aber G erhält u² und erzwingt die Wand ohne Rückweg nicht | trägt teilweise |
| r81.7c | H280 (k497) | gleichmäßig gedrehter Spiegel = Verdrehung der Stärke K/2, u² = 1 − K²/4, u² = 0 bei K = 2; Kräuselung ohne Drehsinn schwächt den Spiegel nur; nichts legt K fest | trägt teilweise |
| r81.8 | Register | Vorzeichenbit: offen → Setzung SÂ (Modellfortschritt); m_W unverändert 80,3615 GeV (Zählpostulat), ½ ln 3 = 80,3572 GeV nur als Alternativlesart festgehalten | – |

Maschinenform: `qam/recipes/data/register_v5_7_0.json` (Register-Hash neu, `round` = „v4.10.0-r80 with addendum v4.10.0-r81“),
Korrektur `C-r81-sign-bit` in `register_corrections.json`, neuer Kern `qam/boot/kernel_v5.json` (Eintrag `sign-bit-SAhat` statt `sign-bit-open`).
Quellen: Ordner `beta_lorentz_h271/`, `bit_spiegel_h272/`, `sektor_drift_h273/`, `j_eindeutig_h274/`, `rapiditaet_wand_h275/`, `null_fluss_h276/`, `einbahn_h277/`, `einbahn_g_h278/`, `hc_schleife_phi_h279/`, `kraeuselwand_h280/`
unter `notes/research/hilbert_shift_felder_2026_11_24/`. Guards unverändert; OP1–OP5, C5, C6/T2 offen.
