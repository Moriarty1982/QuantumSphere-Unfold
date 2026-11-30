# v4.10.0-r86: Higgs-Feld als Ablesung, Abhängigkeitskarte des Registers, Exponent der Frame-Planck-Länge, Prüf-Qubit und Drei-Kopf-Maschine (H301–H310, k525–k527); Nachtrag zum Register v5.8.0

Runde ohne eigene Rechnung, Stand 30.11.2026. Sie nimmt die Tests und Erkundungen nach dem Register r85 auf, die nach Entscheidung des Autors mit in Version v5.8.0
kommen (noch nicht veröffentlicht, keine DOI reserviert). Jede Zahl stammt aus den Ergebnis-Notizen und Ausgabedateien der genannten Ordner. Alle Vorab-Notizen
lagen vor der Rechnung; was vorher auf Papier stand, heißt „nicht blind“. Bestehende Runden werden nicht umgeschrieben.
Das Register v5.8.0 (r85) bleibt unverändert: keine Zeile neu, geändert oder zurückgezogen, kein Wert verschoben.

| Teil | Inhalt | Urteil |
|---|---|---|
| r86.1 | H301 (k518): Higgs-Vakuum als Ablesung eines Fundamentalfelds; Modell K (rotierendes Kondensat), −μ² = m₀² − ω², (m_gap, √(2λ₀)v) = 2ω(cosh η, sinh η), Hopf-Wert skalenfrei | widerlegt als Quelle der Zahlen |
| r86.2 | H302 (k519): Urrelation λ⁰ = (g⁰² + g′⁰²)/8 ohne Grund; am Maßstab M_Z 119,58 GeV; Treffer 124,52 GeV hängt am Maßstab | widerlegt |
| r86.3 | H303 (k520): Hopf-Lücke als Drehung der Phase längs der Tiefe (κ² = m_h² − (2q)², Lorentz-Faktor 2j + 1); keine Zahl | trägt teilweise |
| r86.4 | k525: Abhängigkeitskarte, 25 Zahlenzeilen aus 13 Eingaben, vier Blöcke, K = 2/3 stärkster Hebel, Mischung bei festem φ unabhängig von K | Erkundung |
| r86.5 | k526: Karte als differenzierbares Netz; alle Setzungen innerhalb 1σ des Datenzugs; θ₂₃ strukturell fest | Erkundung |
| r86.6 | k527: β_sym aus den Messwerten gesucht; gemeinsam 0,549277 ± 0,000062, Zug zu ½ ln 3 allein aus H102 | Erkundung, kein Nachjustieren |
| r86.7 | H304 (k528): Exponent der Frame-Planck-Länge aus der Zählung ½, nicht 3/2; Vorzeichen Lesart L1/L2; Statusbemerkung zu thm:planck-photon (Ergänzung zu v4.9.0-r64/r65) | trägt |
| r86.8 | H305 (k529): Abhängigkeitskarte ohne Teichmüller-Geometrie, fast flach, von K getragen; längs β Dehnung | widerlegt |
| r86.9 | H306 (k530): SWAP-Test liest Überlappung von Hypothese und Messung; Register verträglich | H306a/b bestätigt |
| r86.10 | H307 (k531): χ² = −4 ln F mit Paketen in Messfehler-Einheiten; Vorzeichen von δ sichtbar | H307a bestätigt |
| r86.11 | H308 (k532): ganzes Register χ² = 9,14 bei 8 Größen (p = 0,33) | Erkundung, kein Test |
| r86.12 | H309 (k533): Drei-Kopf-Maschine; Lage der Generationen als weitere Umbenennung von SÂ; Paket V; zwei Fälle | trägt teilweise / trägt teilweise / trägt |
| r86.13 | H310 (k534): Übergabe durch die Drehung; Spirale braucht Länge je Zelle und Naht | trägt teilweise / trägt teilweise |
| r86.14 | Nachtrag zum Register v5.8.0 (Tabelle Zeile / in r85 / in r86 / Begründung) | keine Registeränderung |

## r86.14: Prüfung des Registers
- **H304 und H105 geprüft.** Keine Registerzeile enthält die Frame-Planck-Länge aus thm:planck-photon. H105 (ΔA = 4 ln 2 · ℓ_P²) rechnet mit γ_T = γ_min und dem
  gemeinsamen ℓ_P (r63, r64.1(b)); das ist die Prämisse der Lesart L2, in der derselbe Schritt 8πγ_BI√(3/4)·ℓ_T² heißt. Lesart L1 (ein gemeinsames γ von M im
  Flächenspektrum) wäre eine andere Setzung (T-Schritt γ_L-mal größer, 4γ_L ln 2 ≈ 5,17; Rechnung dieser Runde aus r63.1); H304 übernimmt L1 nicht. Die Zeile H105 bleibt.
  Die Korrektur betrifft nur thm:planck-photon außerhalb des Registers.
- **Festgehalten, nicht registriert:** m_H = √γ_L · m_Z = 124,52 GeV (H301/H302, nicht begründet, nicht geführt); Listentreffer γ_L = 1 + √3/2, m_W = 80,3742 GeV (H303);
  bevorzugte Werte der Setzungen (k526) und Rückwärtslösung von β (k527, gemeinsam 0,549277 ± 0,000062) als Erkundung, kein Nachjustieren nach r80.1; χ² = 9,14 des
  ganzen Registers (H308) als Erkundung, zählt nicht als Test; Frame-Planck-Längen 2,21·10⁻³⁵ m (L1) und 1,18·10⁻³⁵ m (L2) als Lesarten.
- Keine Messung nach dem 29.11.2026 benutzt; die Daten von k526, k527 und H306–H308 sind die des Bestands (k358, k370).

Rundentext: `rounds/v4100_r86_round.tex`, angehängt an `sources/research/parts/v4100-post-release-layers.tex` (Label `sec:v4100-r86-higgs-map-qubit`).
Quellen: `notes/research/hilbert_shift_felder_2026_11_24/` (higgs_ablesung_h301, higgs_urrelation_h302, hopf_luecke_massenterm_h303), `abhaengigkeiten_modellgroessen_k525/`,
`abhaengigkeitsnetz_k526/` (mit k527), `planck_laenge_zaehlung_h304/`, `abhaengigkeitsgeometrie_h305/`, `swap_test_h306/`, `drei_kopf_maschine_h309/`.
Werkzeuge der Quellen: Python mit Wolfram-Gegenprobe in jedem Teil, Qiskit für H306–H308; HDL/MMA-Vergleich nicht einschlägig. Keine Rechnung in dieser Runde.
Guards unverändert (R_chk = (1,1,0), R_glob = (0,1,1,1,1), Γ_guard = (1,1,1,1,1), β₄ = 1/256 ungenutzt); OP1–OP5, C5, C6/T2 offen.

**Zählung:** r86 ist die letzte Runde mit dem Namen v4.10.0-rNN. Ab der nächsten Runde heißen neue Runden `v5-rNN` (ab `v5-r01`), Schichtdatei `sources/research/parts/v5-research-layers.tex`, Ordner `notes/research/v5_rNN_<thema>/` (Entscheidung des Autors vom 30.11.2026).
