# Vorab-Notiz H594 (k867): Sind die Moden negativer Energie im mitdrehenden Rahmen die T-Mode der Stelle?

**14.12.2026, vor der Rechnung festgeschrieben.** Auftrag des Autors („weiter“; der Koordinator nannte als nächsten Test den Folgetest aus H592).
Hypothese, Kriterien und Urteil: Claude Opus 5.5 (Claude-Code-Cloud-Thread); Rechnung und Einbau ebenfalls Claude Opus 5.5 (siehe `llm/Modell-Einsatz.md`).
Nummern H594, k867 und Runde v5-r102 gegen `origin/main` (1f23b71e) und alle Remote-Zweige geprüft: nur als „voraussichtlich“ in der H593-Notiz genannt, frei.
Folgetest zum Vermerk in `hc_potential_stelle_h592/Ergebnis_H592_HC_Potential_Stelle.md` („ob die Moden negativer Energie im mitdrehenden Rahmen (E − ωQ)
die T-Mode der Stelle sind, d. h. ob H77 Lesart B das mitdrehende Bild ist“).

## Frage
Die Stelle (H74, H559, H562) ist ein Paar aus einer M-Mode positiver und einer T-Mode negativer Energie. Das negative Vorzeichen der T-Mode stammt aus H77
Lesart B (X ↦ −X, Potential bleibt; L_T = −½(q̇² − ω_T²q²)) und ist in H559/H560/H592 als gesetzt geführt. In einem mitdrehenden Rahmen (Energie E − ωQ)
hat ein komplexes Feld Moden negativer Energie ohne jede Setzung. **Ist die T-Mode der Stelle die Mode negativer Energie im mitdrehenden Rahmen, so dass das
Vorzeichen und mit einer Rang-1-Kopplung gleicher Gewichte auch der Deckel u² = 0 ohne neue Wahl folgen?**

## Vorwissen geprüft
- H77 (k192): Lesart B, Dispersion der T-Mode ω² = k² − m² (tachyonisch), laufende Mode k > m mit Energie −A₀²(k² − m²)/2. H76: masselos stimmen A und B überein.
- H74 (k188): M–T-Paar, Resonanz, stabil für ε < |Δω²|/2. H562 (k831): gleiches k, gleiche Masse, Potential ½m²(a q_M + b q_T)², u² = m⁴(a² − b²)²/4;
  Deckel genau bei |a| = |b| **und** T negativ, Jordan-Block bei ω_w = k ≠ 0. H559/H560: es fehlt genau eine Zahl ε, H543 offen.
- H592 (k865): HC-Potential gibt Rang 1 mit Gewichten (1, −1), beide Kreisanteile kinetisch positiv; auf den zulässigen Hintergründen (masselose Welle ω = ±k₀)
  gibt es Moden negativer E_rot (4864 von 8000 Rasterpunkten), sie laufen nie in einen V₂-gekoppelten Jordan-Block; Jordan nur bei k = 0 (Ω = 0, semidefinit) und
  k = ±ω (V₂-freier Sektor). Die ruhende Drehung (k₀ = 0, ω ≠ 0) ist im HC-Potential ohne Massenterm keine Lösung.
- Rahmen: „mitbewegter Rahmen“ kommt im Bestand nur als konforme Zeit (r70/H70, Vorab H76) vor; `git grep` nach „mitdrehend“ trifft nur H592. Kein Vorbefund zur
  Gleichsetzung „T = mitdrehendes Bild“.
- Umbenennungen von u² = 0 (nicht wiederholen): H284, H285, H286, H287, H296, H311, H318, H562, H592.

## Modelle (festgelegt)
- **M1, reiner Rahmenwechsel:** freies komplexes Feld, L = |∂_tψ|² − |∂_xψ|² − m²|ψ|², ψ = e^{iωt}φ mit freier Rate ω ≥ 0 (kein Hintergrund nötig).
  Fluktuationen φ_k mit Lagrangefunktion im mitdrehenden Rahmen; Normalformen der Energie E_rot = E − ωQ.
- **M1g, mit Rang-1-Kopplung:** M1 plus eine im mitdrehenden Rahmen ruhende Kopplung g·(Re φ)² (Form von V₂ aus H592: Strafe auf einen Real-Anteil, gleiche
  Gewichte; g > 0 wie η > 0, g < 0 nur als Kontrolle).
- **M2, selbstkonsistent:** V = m²|ψ|² + λ|ψ|⁴ (λ > 0), homogener drehender Hintergrund ψ₀ = f·e^{iωt} mit ω² = m² + 2λf²; Fluktuationen (Bogoliubov) im
  mitdrehenden Rahmen. Hier ist die Kopplung des Real-Anteils nicht gesetzt, sondern folgt aus dem Potential.
- **M3:** HC am Lichtpunkt auf der masselosen Welle (H592), nur Bericht aus den H592-Daten und einem Nachtrag am Raster, keine neue Kopplung.
- Kontrolle: H562 (M positiv, T nach Lesart B negativ, gleiches k, Kopplung ½m²(q_M − q_T)²) muss mit demselben Rechenweg den Jordan-Block bei Ω = k geben.

## Kriterien
- **H594a (exakt, nicht blind):** In M1 gilt je Impuls k: E_rot = (Ω − ω)N₊ + (Ω + ω)N₋ mit Ω = √(k² + m²); genau für Ω < ω ist der N₊-Oszillator negativ;
  seine Normalform ist ein Lesart-B-Oszillator L = −½(q̇² − ν²q²) mit ν = ω − Ω. Erfüllt, wenn exakt so (zwei Werkzeuge).
- **H594b (Dispersion, im Kern nicht blind):** Die negative Mode trägt die Dispersion der T-Mode aus H77: ν(k)² = k² − m_T² mit einer von k unabhängigen m_T,
  für alle k ihres Bandes, und ihr Band ist das der laufenden T-Moden (k > m_T).
  erfüllt: als Identität in k; teilweise: nur an isolierten k (dann Zahl angeben); nicht erfüllt: sonst.
- **H594c (Deckel, blind in M1g-Raster und M2):** Es gibt ein durch die Kopplung verbundenes Modenpaar entgegengesetzter Krein-Vorzeichen bei gleicher Frequenz
  ν ≠ 0 mit Jordan-Block (u² = 0, nilpotenter Teil ≠ 0), für g > 0 bzw. in M2.
  erfüllt: für alle k als Identität; teilweise: auf einer Teilmenge kleinerer Dimension, deren Bedingung ohne neue Wahl aus dem Bestand folgt;
  nicht erfüllt: Jordan-Blöcke nur bei ν = 0 oder nur für g < 0 oder gar nicht.
- **H594d (Wortlaut):** Führt der Bestand die T-Mode oder Lesart B als Bild in einem mitdrehenden (oder mitbewegten) Rahmen? Geprüft an H77, H74, r81 (Kinetik
  s_T = −1), Konvention F (z ↦ iz), H70/r70, H559, H560, H592. Erfüllt nur, wenn eine Stelle das ohne Wahl trägt. Belege als Tabelle.

## Urteil nach Regel
- **trägt:** a, b, c (als Identität) und d erfüllt. Dann wäre das negative Vorzeichen der T-Mode und der Deckel aus der Drehung hergeleitet.
- **trägt teilweise:** a erfüllt und b oder c mindestens teilweise.
- **widerlegt:** b und c nicht erfüllt. Dann ist die negative Mode im mitdrehenden Rahmen nicht die T-Mode der Stelle; das Vorzeichen bleibt gesetzt (H77 Lesart B).
- **nur umbenannt** wird dazugeschrieben, wenn ein Treffer nur gegen eine neue Setzung (z. B. Rate ω frei gewählt) getauscht wird.

**Erwartung (zur späteren Kontrolle):** a erfüllt; b nicht (ν = ω − √(k² + m²) fällt mit k, die T-Mode steigt; das negative Band ist k < √(ω² − m²), die laufenden
T-Moden haben k > m); c nicht (in M1g stehen die zwei Oszillatoren bei ν = ω − Ω und ω + Ω, gleich nur bei Ω = 0; Jordan erwartet nur bei ν = 0 an der Bandkante
Ω = ω; in M2 erwarte ich gar keine negative Mode, weil der Hintergrund E − ωQ minimiert); d nicht.

## Seed-Liste
Kein nummerierter Eintrag kann fallen. Betroffen sind die Restannahme u² = 0 der Wandkette (OP1, hinter Z1/S2) und das gesetzte Vorzeichen der T-Mode
(H77 Lesart B, keine Seed-Zeile). Erwartete Bilanz: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Frames und Werkzeuge (Frame-Werkzeug-Matrix)
- Rechen-Frame: Laborrahmen eines komplexen Feldes und sein mitdrehender Rahmen (Zeitabhängige Phasendrehung, kein Lorentz-Schub). Die Stelle lebt als
  Paar (M-Bild, T-Bild); die Abbildung „negative Mode ↦ T-Mode“ ist Gegenstand von b–d und wird nicht vorausgesetzt. Invariant: Jordan-Struktur, Krein-Signatur
  (bei festem Rahmen). Übersetzt: Energie-Vorzeichen (Labor gegen mitdrehend), Frequenzen (ν = Ω ∓ ω).
- Die Tachyon-Abbildung z ↦ iz (Konvention F) ist keine Drehung mit Rate ω; sie wird nicht mit dem mitdrehenden Rahmen gleichgesetzt (Teil d prüft nur den Wortlaut).
- Hauptrechnung Python/sympy exakt (`k867_test_h594.py`, Ausgabe `k867_out.txt`), numpy für Raster. Gegenprobe Wolfram Language (`k867b_gegenprobe.wl`),
  falls der Zugang läuft, sonst als offen vermerkt. Qiskit nicht geeignet (klassische Feldfluktuationen). Kein HDL/MMA-Vergleich. Kein Zahlentreffer, kein Zufallscheck.
- Rückwärtssuche: Ziel (gleiche Frequenz bei entgegengesetztem Krein-Vorzeichen) wird zuerst als notwendige Bedingung geprüft, dann erst gerastert.
