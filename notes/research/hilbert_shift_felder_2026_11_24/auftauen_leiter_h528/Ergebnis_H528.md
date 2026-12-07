# Ergebnis H528: Taut die S2-Leiter seit dem Urknall auf? γ_L als Zuwachs an Information je Fläche

**07.12.2026.** Vorab-Notiz `Vorab_H528.md` (Commit c5451769, vor der Rechnung). Hauptrechnung `k760_auftauen.py` (Python, mpmath,
numpy), Ausgabe `k760_out.txt`; Gegenprobe `k760b_gegenprobe.wl` (Wolfram-Kernel), Ausgabe `k760b_out.txt`. Beide stimmen in allen
verglichenen Stellen überein (x_M, γ_L, D1-Leiter, C, D3); die exakte Zählung N(A) in Wolfram (A ≤ 8, algebraische Flächen mit 40 Stellen)
bestätigt die Rasterzählung in Python (A ≤ 5: N = 3, 5, 11, 43, 843). Wolfram meldete nur Unterläufe in vernachlässigbaren Summanden.

## Urteil: trägt teilweise
K1 und K2 sind erfüllt, K3 liefert keine Spur, kein Seed-Eintrag fällt. Das Zeitbild ist eine verträgliche Lesart; im Kern ist es eine
Umbenennung des Nenners von Z1 als „Anfangszustand“. Seed-Liste: **Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).** Register unverändert,
OP1 offen.

## Befund
| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K1 Antrieb | D1 (Chern–Simons-Abschnitt j ≤ A, Leiter H321): monoton von R = 1 (eine Punktierung) zu R → γ_L. D2 (endliche Fläche): R(A) → γ_L mit Potenzgesetz, bei A ≲ 40 nicht monoton (Sägezahn der eingefrorenen Zählung, z. B. R = 1,465 bei A = 1,5, 1,232 bei A = 2). D3 (Temperatur): Abkühlen friert ein (R von γ_L nach 1), Gegenrichtung | D1 oder D2 monoton, ohne neue Zahl | **erfüllt** (über D1; D2 im Mittel) |
| K2 H323 | Rest \|1 − R/γ_L\| bei t = 1 s: D1 0, D2 ≤ 4,6·10⁻⁸⁸; heute D2 ≤ 8,7·10⁻¹²³, Laufrate ~10⁻¹²² (Grenze 6,7·10⁻⁸) | < 7·10⁻⁸ | **erfüllt** |
| K3 Spuren | Am Ende einer Inflation (H_inf = 6·10¹³ GeV) Rest ≤ 1,5·10⁻¹¹; danach kleiner. Keine Epoche nach 10⁻³² s mit Rest > 10⁻⁸ | Spur benennen | **keine Spur** |
| K4 Abgrenzung | Horizontentropie A/4: 12,6 bei t_P, 4,3·10⁸⁷ bei 1 s, 2,3·10¹²² heute (Faktor ~10¹²¹) gegen γ_L = 1,8647 je Fläche | festhalten | Zuwachs je Fläche ≠ Gesamtzuwachs |

**Zeitskala.** Mit dem Hubble-Horizont des Strahlungszeitalters (A = 16π(ct)², Flächeneinheit 8πγ_M ℓ_P²) gilt j_max = A~ = 2(t/t_P)²/γ_M.
- D1: eingefroren bei t = 0,24 t_P; Rest < 10⁻² ab j_max = 3 (0,60 t_P), < 7·10⁻⁸ ab j_max = 10,5 (1,12 t_P), < 10⁻¹⁶ ab 1,7 t_P.
- D2: Hülle c/A mit c = 1,318 (aus ln C/s = −0,4522 und dem Sägezahn a_½); Rest < 10⁻² ab 4 t_P, < 7·10⁻⁸ ab 1,5·10³ t_P (8·10⁻⁴¹ s),
  < 10⁻¹⁶ ab 4·10⁷ t_P (2·10⁻³⁶ s).
„Seit dem Urknall“ heißt damit: in den ersten Planck-Zeiten. Danach ist γ_L fest, wie das Register es verlangt.

**Zwischenstufen (D1, nicht beobachtbar):**
| j_max | t/t_P | β | sin²θ_W | m_W [GeV] | Ω_m = β² |
|---|---|---|---|---|---|
| ½ | 0,24 | 0 | 0,500 | 64,48 | 0 |
| 1 | 0,35 | 0,4754 | 0,2850 | 77,11 | 0,226 |
| 2 | 0,49 | 0,5385 | 0,2325 | 79,89 | 0,290 |
| 5 | 0,77 | 0,54930 | 0,22345 | 80,357 | 0,3017 |
| ≥ 11 | ≥ 1,14 | 0,5494056 | 0,22336 | 80,3615 | 0,30185 |

## Was hergeleitet, gesetzt, umbenannt, nachträglich ist
- **Hergeleitet (zwei unabhängige Rechnungen):** Unter S2 mit endlicher Horizontfläche taut die Leiter von selbst auf, weil ein
  kleiner Horizont nur die kleinste Stufe aufnehmen kann (das ist H519 KB2, jetzt mit Zeitachse); die Konvergenz ist exponentiell im
  Abschnitt (D1) bzw. ~1/A in der Fläche (D2); C = 1/(s Σ 2a_j e^{−s a_j}) = 0,50920; Abkühlen wirkt umgekehrt (D3).
- **Gesetzt:** S2 gilt am Hubble-Horizont schon in der Planck-Zeit; Chern–Simons-Niveau k ∝ A (Literatur, nicht Bestand); Flächeneinheit
  mit γ_M; Zeitbild Strahlungszeitalter. Unterhalb weniger Planck-Zeiten ist das semiklassische Bild nicht gesichert, die Zeitpunkte sind
  Größenordnungen.
- **Umbenannt:** Der Nenner von Z1 (eingefrorener Zustand) wird „Anfangszustand beim kleinsten Horizont“. Das legt β_sym nicht fest:
  Die Zahl kommt weiter aus der Zählung S2, und dass das Verhältnis heute als Lorentz-Faktor zwischen Frames wirkt, bleibt Setzung (Z1).
- **Nachträglich:** Die Zwischenstufen liegen auf der Höhenlinie zwischen R und M (H321 L4). Das Auftauen liest sich damit als Schub von
  R (eingefroren, β = 0) nach M; das passt zu H519 K2 (a), wo R der eingefrorene Frame des Registers ist, und nicht T.

## Einordnung
Marcs Idee hat einen natürlichen Antrieb im Bestand, aber nicht die Abkühlung, sondern das Wachsen des Horizonts: Ein Horizont, der nur
eine Punktierung fasst, kennt nur j = ½; sobald er ein paar Planck-Flächen groß ist, sind die höheren Spins zugänglich. γ_L ist dann der
Zuwachs an Information je Fläche zwischen diesem kleinsten Horizont und jedem späteren. Das Auftauen ist aber nach etwa einer Planck-Zeit
(D1) bzw. spätestens nach 10⁻³⁶ s (D2, 16 Stellen) abgeschlossen, also lange vor Inflationsende und Nukleosynthese. Es ist mit H323
verträglich, hinterlässt aber keine beobachtbare Spur und sagt nichts Neues über heute. Auch der Gesamtzuwachs (Faktor ~10¹²¹) ist eine
andere Größe als γ_L.
Offen und nicht geprüft: ob die Lesart „Auftauen = Schub R → M“ sich mit der Zeitrichtung aus S6 oder dem ersten Stoß (H317, H324)
verbinden lässt.
