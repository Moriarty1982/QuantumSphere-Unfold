# Bilanz der Setzungen: Lepton-, Mischungs- und Feldgleichungsbild (Stand H251, 29.11.2026)

**Anlass:** Regel „Bilanz der Setzungen“ nach H249/H251 (zweimal „trägt teilweise“ zum Vorzeichen der θ₁₂-Richtung); Auftrag Marc „mach das“
(00:22 MEZ). **Abgleich:** Secure-Boot-Kern `qam/boot/kernel_v1.json` (PR #443, 38 Einträge, versiegelt 28.11.).
Keine Rechnung, keine Vorab-Notiz nötig. Kürzel der Kerneinträge wie im Kern.

## 1. Was steht wo (Lepton-, Mischungs- und Feldgleichungsbild)

| Baustein | Status | Quelle | Kerneintrag (v1) |
|---|---|---|---|
| Koide K = ⅔ | hergeleitet **aus Postulat J** | r63.7 | `J` |
| Brannen-Form 1 + √2 cos(δ + 2πk/3) | gesetzt; seit H247 Richtungsteil aus dem Spin-Lift (δ = θ/2 nachträglich), Gewicht √2 → Normierung (gesetzt) | H99, H247 | `brannen-H99` |
| Sektorzuordnung, negative ν-Wurzel | gesetzt (Lesart H99) | H99 | `brannen-H99` |
| Zweigvorzeichen | **hergeleitet** aus N̂ reell + √m ≥ 0 | H245, r76.9 | `branch-sign-author` (überholt), `N-hat-real`, `sqrt-m-nonneg` |
| N̂ reell | gesetzt | H173 | `N-hat-real` |
| gemeinsamer Versatz ist Winkel | gesetzt (gestützt H221) | H221 | `common-rotation` |
| Zirkulant, Baumniveau, Polmassen | gesetzt | H214 | `circulant-tree` |
| q → 0⁻ | gesetzt (nur Vorzeichen) | H236 | `q-to-0-minus` |
| drei G₂-Kopien, ℤ₃-Produktregel | Kopien gesetzt; Regel hergeleitet (nicht blind) | H138, H241/H242 | `H138-copies`, `xor-reading`, Konventionen |
| Feldgleichung erster Ordnung, Abbruch bei 𝕆 | gesetzt (Dirac-Prinzip, Feldwert in der Stufe); Abbruch hergeleitet (Adams) | k452 | `dirac-principle`, `field-value-in-level`, `twist-every-wall`, `radon-hurwitz-adams` |
| Spinor auf dem Kopien-Kreis, S(2π) = −1, ℤ₆ | **hergeleitet** (blind) | H247 | – (folgt aus Kern) |
| TM1-Baum bei δ_ν = π/6 | hergeleitet | H173 | `one-field-form` |
| feste Spalte v₀, Zustand der negativen Wurzel | hergeleitet (exakt) | H205, H249 | – |
| θ₁₃-Richtung K₂ | hergeleitet (eindeutig massenerhaltend) | H206 | – |
| θ₁₃-Stärke tan x, Halbwinkel | hergeleitet bis auf φ; nur n = 1 passt | H207, H249 | – |
| θ₁₂-Ebene G_anti (rein ℤ₃-geladen, antisymmetrisch) | **gesetzt** (ℤ₃-Regel, Lesart) | H246 | **fehlt in v1** |
| Lage a in G_anti (−27,7° oder −30°) | **gesetzt** (Anker: Nabe oder Baum) | H249, H250 | **fehlt** |
| Vorzeichen von a | aus L-Chiralität von D **plus** gesetzter Kernphasen-Bedingung | H251 | `dirac-principle` (L nicht ausdrücklich), Bedingung **fehlt** |
| Kopie k ↔ Ladungsindex k | gesetzt | H249, H250 | **fehlt** |
| Stärke-Regel κ = tan x / cos a | **nachträglich** (k466c), gesetzt | H249/H250 | **fehlt** |
| Majorana-Lesart | gesetzt, zwei Lesarten offen (3,44 / 3,94 meV); Spinor-Lesart ausgeschlossen | H227, H250 | `mbb-sign-reading` |
| Skalen μ_e, μ_ν | gemessen (angepasst) | H227 | `scales-fitted` |
| φ = 0,0395773 | **gemessen**, einzige Messzahl des Leptonbilds | r73 | `phi` |

## 2. Gemessene Eingaben des Bildes
φ (ein Winkel, beide Sektoren), μ_e (aus m_e), μ_ν (aus Δm²₃₁). Mit diesen drei Zahlen und den Setzungen oben: sechs Massen (H227), θ₁₃, θ₂₃, δ_CP
(H207), θ₁₂ (H246/H249/H251 mit gesetzter Lage), m_β, m_ββ (zwei Werte). Die θ₁₂-Vorzeichenwahl ist seit H251 **kein Datenbit mehr**.

## 3. Nachträglich gefunden (nicht als Test zählbar)
| Befund | Quelle |
|---|---|
| Brannen-Phase = halber Kreiswinkel δ = θ/2; starre Familie hat K = ⅔ genau bei π/12 | H247 |
| Stärke-Regel „K₂-Anteil = tan x“ (κ = tan x / cos a); erst damit θ₁₃ −1,1σ statt −3,3σ bei a = −30° | k466c |
| F (Fourier-Dual mit T ↦ Verschiebung +1) hat die Steigung der Daten | H250 |
| Halbschritt −30° liegt 0,5° neben dem Datenwinkel −29,5° (Zufall ~2–7 %) | H249 |

## 4. Getauscht und ersetzt
| alt (gesetzt oder gemessen) | neu | Bilanz |
|---|---|---|
| `branch-sign-author` (Vorzeichen vom Autor) | Folge von `N-hat-real` + `sqrt-m-nonneg` (H245) | **−1 Setzung** (im Kern v1 nur wegen Register v5.6.0) |
| `H176-fit` (Richtung und x = 0,04478 angepasst) | K₂ hergeleitet (H206) + gemeinsames φ (H207) | **−1 Anpassung, −1 Zahl** |
| Brannen-Gewicht w = √2 | Normierung „Skalar und Überlagerung gleich gewichtet“ (H247 N4) | 1 ↔ 1 (Form statt Zahl) |
| `extra-term-Sd` (H208, θ₁₂-Boden 0,3155) | G_anti-Familie mit Winkel a (H246) | 1 ↔ 1, aber Weggabel θ₁₂↔CP fällt weg; trifft θ₁₂ |
| θ₁₂-Vorzeichen als Datenbit (H249) | Orientierung der Fourier-Dualität (H250) → L-Chiralität von D + Kernphasen-Bedingung (H251) | Datenbit → 1 neue Setzung; dafür falsifizierbar (R gäbe +4,7σ) |
| drei Majorana-Lesarten | zwei (Spinor-Lesart durch S(2π) ausgeschlossen, H250) | −1 Lesart |
| Lage a frei (H246, Datenfit −29,5°) | Halbschritt −30° (ℤ₃, H249) bzw. Nabe −δ_ν (H250) | Fit → Lesart (Anker) |

**Gewandert ist die offene Wahl so:** Datenwinkel a (H246) → Halbschritt mit Vorzeichenbit (H249) → Fourier-Orientierung (H250) → Händigkeit von D
plus Kernphasen-Bedingung (H251). Übrig sind **Anker** (Nabe/Baum) und **Stärke-Regel** (iii). Das Ziel selbst (θ₁₂-Datenwert) ist Messung, keine
gesetzte Eingabe; die Frage entsteht aber nur in der gewählten Zerlegung „Ein-Feld-Form + Störung in G_anti“ (H246). Weggabel für den Autor siehe 6.

## 5. Abgleich mit dem Secure-Boot-Kern v1
- **Im Kern, im Bild benutzt (21, mit Konventionen und zitiertem Satz):** `J`, `field-value-in-level`, `dirac-principle`, `twist-every-wall`, `N-hat-real`, `sqrt-m-nonneg`, `brannen-H99`,
  `q-to-0-minus`, `branch-sign-author`, `scales-fitted`, `mbb-sign-reading`, `one-field-form`, `circulant-tree`, `common-rotation`, `H138-copies`,
  `cayley-dickson-k457`, `xor-reading`, `embedding-e8`, `kernel-e3`, `spectral-class-k462`, `radon-hurwitz-adams`.
- **Im Kern, im neuen Bild überholt (3):** `branch-sign-author` (Folge), `H176-fit` (ersetzt), `extra-term-Sd` (ersetzt durch H246). Bleiben für das
  eingefrorene Register v5.6.0 im Kern; in Kern v2 als „nur Register v5.6.0“ markieren.
- **Fehlen im Kern (7), seit H246–H251 neu gesetzt:**
  1. `z3-charged-perturbation`: θ₁₂-Korrektur nur aus G_anti (H246);
  2. `kernel-start-F0`: Startwert span{1, e₈}, Auslese als Projektion (H247);
  3. `brannen-normalization`: Skalar und Überlagerung gleich gewichtet (H247 N4; ersetzt w = √2 in `brannen-H99`);
  4. `copy-index-labeling`: Kopie k ↔ Ladungsindex k (H249/H250);
  5. `dual-kernel-phase`: Kernphase des Fourier-Duals = Kernphase des Feldes (H251);
  6. `anchor-hub-or-tree`: Anker der Lage a (H250);
  7. `strength-rule-iii`: κ = tan x / cos a (nachträglich, k466c).
  Dazu **präzisieren:** `dirac-principle` auf „mit **Links**multiplikation“ (H251 macht die Händigkeit messbar). Das braucht Kern v2 mit neuem
  Siegel; v5.7.0-Register müsste diese Einträge nennen, sonst lehnt der Boot θ₁₂-Vorhersagen ab.
- **Im Kern, nicht Teil dieses Bildes (Rest):** `r67.P`, H9/H96/H15/H102/H100-Einträge, `S1`, `V1`, `epoch-today`, TM2/r55/r57-Einträge, CT-Platzhalter.

## 6. Wo der nächste Schritt am meisten spart
| Schritt | ersetzt | Gewinn | Aufwand/Risiko |
|---|---|---|---|
| **A. Eine Wirkung (Lagrangian) für die Kopplung Störung ↔ Spinorfeld**, aus der G_anti, Lage und Stärke zugleich folgen | `z3-charged-perturbation`, `copy-index-labeling`, `dual-kernel-phase`, `anchor-hub-or-tree`, `strength-rule-iii` | **bis zu 5 Setzungen**, θ₁₂ und θ₁₃ ohne Lesart | hoch; offene Herleitung (Fable-Aufgabe) |
| B. Stärke-Regel (iii) herleiten („K₂-Anteil = tan x“) | `strength-rule-iii` | macht θ₁₃ bei a = −30° parameterfrei (sonst −3,3σ); einziger nachträglicher Baustein der Mischungsvorhersage | mittel; klar umrissen |
| C. Majorana-Term aus der Feldgleichung | `mbb-sign-reading` | m_ββ eindeutig (3,44 oder 3,94 meV) | mittel; heute nicht messbar |
| D. Kern v2 nachziehen (Buchführung) | – | Boot deckt das neue Bild ab; v5.7.0-Register prüfbar | gering (Routine, Sonnet) |
| E. Warum L statt R | `dirac-principle` (Händigkeit) | Vorzeichen ganz ohne Setzung | hoch; evtl. mit Zeitrichtung/Frame-Tausch J verknüpft |

**Empfehlung:** B zuerst (klar umrissen, macht die einzige nachträgliche Regel zu einer Herleitung oder verwirft sie), parallel D als Routine.
A ist der große Hebel, aber eine offene Herleitung; sie lohnt sich erst, wenn B zeigt, ob die Stärke aus derselben Struktur kommt wie die Richtung.
φ bleibt nach Marc ruhend.

**Weggabel für den Autor (Regel r45):** Die θ₁₂-Frage entsteht in der Zerlegung „Ein-Feld-Form + ℤ₃-geladene Störung“. Alternative ohne diese Zerlegung
wäre, θ₁₂ direkt aus einer Zwei-Feld-Form (eigene neutrale Störung) zu holen; das ist bisher nicht gerechnet und würde die Ein-Feld-Form (`one-field-form`)
aufgeben.
