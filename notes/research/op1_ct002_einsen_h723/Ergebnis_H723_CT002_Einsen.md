---
test: H723
blind: partial
not_blind: [Zahlen und Richtung aus CT-001/I1-Brücke/H719/H722 bekannt (κ = 0,99964 ± 0,00016 rad = 2,3σ neben 1 rad; κ = 6φ/γ_Z = 0,9997098769, 2,25σ/6,89σ je nach σ; I1-Tabelle mit +2,2σ); neuer Anteil = Verknüpfungsprüfung der drei Einsen Q/R/C und die kleinste-Anregung-Prüfung T11/QAM-Shift, beide als Suchrichtung vorab festgelegt (Vorab 96717faf)]
---

# Ergebnis H723: Die drei Einsen der CT-002-Kopplung — Q und R nur unter dem I1-Guard κ = φ verknüpft, C unabhängig; keine primitive Eins; T11/QAM-Shift liefern keine kleinste Anregung

**31.12.2026. Vorab `Vorab_H723_CT002_Einsen.md` (Commit 96717faf, vor der Rechnung; Zuschnitt vom Autor freigegeben). Skript `k998_ct002_einsen.py` (`k998_out.txt`, `k998_daten.json`); Gegenprobe `k998b_gegenprobe.py` (mpmath 50, Fluss und Raumwinkel durch numerische Integration statt Formel) (`k998b_out.txt`, `k998b_daten.json`); `vergleich998.json` alle Checks OK; QAM-Spec `vergleich998_qam.json` (4 Vergleiche). Status: H723a trägt teilweise, H723b Negativbefund.**

**Urteil: trägt teilweise** — H723a: Q ⇒ R exakt, aber nur unter der I1-Guard-Annahme κ = φ (offener Guard, keine bewährte Prämisse); R ↔ Sektorformel ist CT-001-bekannt; C liefert die Dichte ½ nur mit zusätzlicher Verteilungsannahme; C, Q, R nicht auf eine primitive Eins zurückführbar. H723b: Negativbefund (T11 ohne Stufenleiter, QAM-Shift konservative Reindizierung). Gesamt: CT-002 bleibt placeholder, jetzt präzise verortet.

## Kontrollen

- **(i) Äquator-Holonomie = −1:** k998 float-Vorlauf |h−(−1)| = 5,7·10⁻¹⁶ (float-Schranke 1e-12); k998b (mpmath 50, Integration): Fluss(Halbkugel) = π, |h−(−1)| = **1,0107·10⁻⁵¹ < 1e-40** ✓ (vorab Schranke; derselbe Wert wie H722b).
- **(ii) γK-Umlauf = Boltzmann-Exponent:** 2πγ_M·a(j) für j = ½ und j = 1 exakt (sympy diff = 0; mpmath 50 bestätigt); numerisch 1,2925116131539394061 bzw. 2,1106626258991424195.
- **(iii) I1-Tabelle der vier Dauern reproduziert:** ΔΦ = γ_M·φ/2 gibt 0,1187665 / 0,05938325 / 0,237533 / 0,7462319 (I1: 0,118767 / 0,0594 / 0,2375 / 0,746); nur (a) nahe ΔΦ_CT = 0,118724; z = **+2,2365σ** (k998 und k998b übereinstimmend; I1: +2,2σ) mit σ(ΔΦ) = γ_M·σ(κ·s) = 1,9·10⁻⁵ aus dem CT-001-Band [0,49974; 0,49990].
- **(iv) Gegenprobe k998b:** Fluss und Raumwinkel durch unabhängige numerische Integration (mpmath.quad) statt Formel — max |Fluss/Ω_cap − ½| über 6 Winkel < 1e-40; alle Abgleich-Checks k998 vs k998b OK.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| H723a Drei-Einsen-Abgleich | Q⇒R: γ_M·½·1 − γ_M·A_ws/ℓ²(φ=1) = 0 exakt (beide Skripte); R↔Sektor: γ_M·½·1 − γ_M/2 = 0 exakt; C: mittlere Dichte 2π/4π = ½ exakt; C↛Q, Q↛C, R↛C ohne registrierte Abbildung | trägt, wenn eine Eins exakt aus einer anderen plus registrierten Prämissen folgt; Negativbefund, wenn alle unabhängig gesetzt bleiben; numerische Nähe zählt nicht | **trägt teilweise** — Q⇒R exakt, aber nur unter dem offenen I1-Guard κ = φ (keine bewährte Prämisse); R↔Sektor CT-001-bekannt (S2/S3); C⇒Dichte nur mit Verteilungsannahme (H722-Punkt); keine primitive Eins |
| H723b kleinste Anregung | T11 (thm:string-lqg-duality, Z. 580–595): zwei Sektoren H⁺⁺/H⁺⁻ (bosonisch/String, fermionisch/LQG), Stone–von Neumann — keine Stufenleiter; QAM-Shift (def:qam-hilbert-shift-plan): H_QAM(⟨i,x⟩) = ⟨i+1,x⟩ verschiebt nur den Constructor-Tag, prop: conservative shape = konservative Reindizierung ohne Inhaltsänderung | trägt, wenn eine kleinste nichttriviale Stufe exakt φ = 1 liefert; negativ sonst | **Negativbefund** — keine Stufe φ = 1; CT-001 S5 („inhaltsfreie Umbenennung“) bestätigt |

## Warum es so kommt / Lesart

- **Q und R sind zwei Sprachen derselben I1-Annahme.** Die exakte Identität γ_M·½·κ = γ_M·A_ws/ℓ² bei κ = φ = 1 ist I1-Notiz Punkt 4 wörtlich; sie gilt nur, weil I1 den euklidischen Winkel mit der Rapidität identifiziert (η = φ). Das ist einer der vier I1-Guards — die Verknüpfung ist also genau so stark wie dieser Guard, nicht stärker. Wer den Guard fallen lässt, hat Q und R wieder getrennt.
- **R ↔ Sektorformel ist keine neue Verknüpfung.** γ_M·½·1 rad = γ_M/2 = A/r² bei θ = γ_M ist CT-001 Schritt 2/3 („dieselbe Aussage in zwei Sprachen“) — k998 reproduziert das exakt, mehr nicht.
- **C allein legt nichts fest.** Aus Chern 1 folgt nur der Gesamtfluss 2π über S²; die konstante Dichte ½ folgt erst mit der rotationssymmetrischen (natürlichen) Verbindung — genau die von H722 benannte „zusätzliche physikalische Bedingung an die Verteilung“. C ist damit mit der Dichte verknüpft, aber nicht mit Q oder R (keine registrierte Abbildung Windungszahl ↔ Querungszahl).
- **Konsequenz:** Die drei Einsen gehen nicht auf eine primitive zurück. Mindestens zwei unabhängige Setzungen bleiben: die Verteilungsannahme (bzw. C plus Verbindung) und die κ = φ-Identifikation (bzw. Q). CT-002 ist damit nicht „eine“ offene Zahl, sondern ein Bündel aus (mindestens) zwei freien Setzungen plus den I1-Neben-Guards (Frame-Wahl, Stringdynamik).
- **H723b schließt die von der I1-Notiz gestellte nächste Frage negativ ab:** T11 ist eine Zwei-Sektoren-Zerlegung unter dem Heisenberg-Kompensator ohne Anregungsleiter; der QAM-Shift ist per prop:qam-hilbert-shift-conservative-shape eine konservative Reindizierung, die jeden mathematischen Inhalt der Payload unverändert lässt — beides kann per Konstruktion keine Stufe φ = 1 liefern. Der Autorhinweis „Shift um eine Stufe“ (5.11.) trägt als Grund für die Eins nicht.

## Entwicklungsläufe (offengelegt)

- (i) Kontrolle (i) zunächst in k998 mit float gerechnet und fälschlich mit „OK (Schranke 1e-40)“ ausgegeben (|h−(−1)| = 5,7·10⁻¹⁶ > 1e-40) — vor dem Commit korrigiert: k998 weist jetzt einen float-Vorlauf mit Schranke 1e-12 aus, die 1e-40-Prüfung liegt in k998b (mpmath 50, 1,0107·10⁻⁵¹). Kein Vorab-Kriterium geändert.
- (ii) k998b-Abgleich z_a zunächst gegen den gerundeten Ausgabestring (6 Stellen) statt gegen den vollen mpmath-Wert → scheinbarer FEHLER (Rundungsartefakt, Werte identisch); vor dem finalen Lauf auf den vollen Wert umgestellt, danach OK. Kein Vorab-Kriterium geändert.
- (iii) Importfehler `arccos` (mpmath heißt `acos`) vor dem ersten erfolgreichen Lauf behoben; unbenutzter Import entfernt.

## Frame und Versatz (Pflicht)

Werkzeug „Bargmann-/Berry-Phase der Kern-Konfiguration“ (Frame-Werkzeug-Matrix Zeile 61, Status offen): Wahl wie in der Vorab-Notiz bestätigt — **Frame M**, alle Vergleiche in M; Q, R, C sind geometrische Größen der Generationskugel bzw. Auslesegrößen in M; kein Frame-Wechsel gerechnet (not applicable), die Übersetzung ändert das Urteil nicht. Zusätzlich Matrix-Abschnitt 4 (Holonomie) für die Umrechnungsfaktoren herangezogen.

## Guard

Seed-Liste 6/1/8 unverändert; Register v5.16.0 unverändert (Audit liest nur); CT-001/CT-002-Register unverändert; H102 bleibt widerlegt/eingefroren (H694); OP1–OP5, C5, C6/T2 bleiben offen; kein Guard aufgehoben; nichts veröffentlicht; menschliches Gegenlesen steht aus. Nächste freie Nummern: H724, k999, v5-r238.
