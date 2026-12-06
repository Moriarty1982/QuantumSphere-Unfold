# k722 Messstand (H491), Abrufdatum 2026-12-06

Zweck: Messunsicherheiten (heute) und veröffentlichte Zielgenauigkeiten (absehbar) für m_W, sin²θ₁₂, Ω_m, als Eingabe für `k722_trennung_h491.py`.
Abruf: Websuche und Seitenabruf am 2026-12-06 mit allgemeinen Suchbegriffen. Der Seitenabruf liefert teils zwischengespeicherte Kopien (Zeitstempel
der Kopien liegen zwischen 2026-10-07 und 2026-12-03) und eine kleine Zusammenfassung der Seite, nicht den Volltext; das ist bei jeder Zeile
vermerkt. Nichts davon ist gegen die Originaltabellen gegengelesen, soweit nicht „verifiziert“ dasteht. Keine Projektangaben in Anfragen.

Legende: **[Seite]** = Wert aus dem abgerufenen Text der Quelle (zusammengefasst vom Abruf-Werkzeug); **[Bestand]** = aus dem Repo, nicht neu geprüft;
**[nicht verifiziert]** = nicht gefunden oder nur indirekt.

## m_W

| Größe | Wert | Quelle | Status |
|---|---|---|---|
| PDG-2026-Mittel (ohne CDF 2022) | 80 362,5 ± 7,7 MeV | https://pdgweb.lbl.gov/2026/reviews/rpp2026-rev-w-mass.pdf | [Seite]; gleich dem Wert im Bestand (k358: „PDG 2026 80,3625 ± 0,0077“) |
| PDG-Text: Verträglichkeit | mit CDF nur 0,06 %, ohne CDF 96,9 % | ebenda | [Seite] |
| ATLAS (verfeinerte Analyse 2024) | 80,3665 ± 0,0159 GeV | ebenda (Abb. 54.1/Text) | [Seite] |
| CMS (erste CMS-Messung, 2024) | 80,3602 ± 0,0099 GeV | ebenda; zusätzlich https://home.cern/cms-experiment-cern-weighs-w-boson-mass/ (nur als Treffer gesehen, nicht gelesen) | [Seite] |
| LHCb | 80,354 ± 0,032 GeV | ebenda | [Seite] |
| CDF 2022 (nicht im Mittel) | 80,4335 ± 0,0094 GeV | ebenda | [Seite] |
| D0 | 80,383 ± 0,023 GeV | ebenda | [Seite] |
| LEP2 | 80,376 ± 0,033 GeV | ebenda | [Seite] |
| SM-Elektroschwach-Anpassung (ohne direkte m_W) | 80,357 ± 0,006 GeV | ebenda | [Seite] |
| LHC-Kombination (ATLAS+CMS+LHCb) | nicht gelesen | Treffer: https://arxiv.org/pdf/2308.09417 („Compatibility and combination of world W-boson mass measurements“) | [nicht verifiziert]; für die Rechnung wird das PDG-Mittel 7,7 MeV benutzt |
| Absehbar: LHC-Mittel „ultimate“ | 5 MeV (je Experiment 9 MeV; Aufteilung Statistik 1, PDF 2, QCD 4, EW 2, Kalibrierung 2) | https://indico.fnal.gov/event/49818/contributions/221381/attachments/146100/186332/snowmass_mW_prospects_vesterinen.pdf | [Seite]; Folie eines Vortrags („hypothetical/simplified“), keine Kollaborationsprojektion |
| Absehbar: HL-LHC (Yellow Report, Abschnitt 4.4.4) | nicht gelesen | https://arxiv.org/pdf/1902.04070 | [nicht verifiziert]: der Abschnitt lag außerhalb des abgerufenen Textteils |
| Absehbar: FCC-ee | Δm_W = 0,25 (stat) (0,3 syst) MeV; Δm_Z = 0,004 (0,1) MeV | https://arxiv.org/pdf/2209.03472 (Snowmass e⁺e⁻-Forum, Tab. 4) | [Seite] (Zusammenfassung des Abrufs, Tabelle nicht im Original gelesen) |
| Absehbar: FCC-ee Schwelle | 0,5 MeV statistisch bei 12 ab⁻¹ | https://arxiv.org/abs/2107.04444 (Abstract) | [Seite] |
| Absehbar: CEPC | Δm_W = 0,35 (0,3) MeV; Δm_Z = 0,005 (0,1) MeV | https://arxiv.org/pdf/2209.03472 Tab. 4 | [Seite] |
| Absehbar: ILC 250 GeV | Δm_W = 0,5 (2,4) MeV; Δm_Z = 0,7 (0,2) MeV | ebenda | [Seite] |

In der Rechnung: FCC-ee σ_Mess = √(0,25² + 0,3²) = 0,3905 MeV, CEPC 0,4610 MeV, ILC-250 2,4515 MeV; Modellunsicherheit aus m_Z mit σ(m_Z) = 0,100 MeV
(FCC-ee, CEPC) bzw. 0,728 MeV (ILC 250) → 0,0881 bzw. 0,642 MeV.

## sin²θ₁₂

| Größe | Wert | Quelle | Status |
|---|---|---|---|
| JUNO erste Ergebnisse (59,1 Tage seit August 2025) | 0,3092 ± 0,0087; Δm²₂₁ = (7,50 ± 0,12)·10⁻⁵ eV² (NO) | https://arxiv.org/abs/2511.14593 (Abstract) | [Seite] |
| JUNO-Aufbereitung („erste Daten, unter 60 Tage“) | sin²θ₁₂ ≈ 0,309 ± 0,009 | https://arxiv.org/pdf/2609.18799 | [Seite]; Hinweis dort auf ein Neutrino-2026-Update „Richtung ~1 %“, ohne Zahl |
| JUNO 2026 im Bestand | 0,3036 ± 0,0064 | `k358_empfindlichkeit.py` (Messliste), `k525_modell.py` (INPUTS f12) | [Bestand], **nicht verifiziert** (kein Abruf fand dieses Ergebnis) |
| NuFIT 6.1 | Bestwert sin²θ₁₂ = 0,3088 (NO und IO); sin²θ₁₃ = 0,02248 (NO), 0,02262 (IO) | https://arxiv.org/pdf/2608.18812 (Tab. 1, als Ankerwerte zitiert) | [Seite] für die Bestwerte; der Fehler 0,0067 im Bestand ist **nicht verifiziert** (die Quelle nennt keine 1σ-Fehler) |
| NuFIT 6.0 | https://arxiv.org/abs/2410.05380 | nur als Treffer gesehen | [nicht verifiziert] |
| Absehbar: JUNO nach 6 Jahren | sin²θ₁₂ besser als 0,5 % (≈ 0,0015 bei 0,307) | https://arxiv.org/abs/2204.13249 (Abstract) | [Seite] |
| Absehbar: JUNO Entwurfsziel | „few-permille“ (Größenordnung 0,3 % → 0,0009) | https://arxiv.org/pdf/2609.18799 (zitiert Entwurfsziel) | [Seite]; Zahl „3 Promille“ ist meine Lesung von „few-permille“, nicht ein veröffentlichter Wert |

## Ω_m

| Größe | Wert | Quelle | Status |
|---|---|---|---|
| DESI DR2, BAO allein, flaches ΛCDM | 0,2975 ± 0,0086 | https://arxiv.org/pdf/2503.14738 (Gl. 17, Tab. V) | [Seite]; gleich dem Wert im Bestand (k358) |
| DESI DR2 + CMB | 0,3027 ± 0,0036 | ebenda (Gl. 21, Tab. V) | [Seite] |
| CMB (Planck-basierte Likelihoods, Zeile „CMB“ in Tab. V) | 0,3169 ± 0,0065 | ebenda | [Seite] |
| Planck 2018 | 0,315 ± 0,007 | `k358_empfindlichkeit.py` | [Bestand], nicht neu abgerufen |
| Absehbar: DESI final, Euclid | keine Zielgenauigkeit für Ω_m gefunden | Suche lieferte nur Arbeiten ohne abgerufene Zahl (u. a. https://arxiv.org/pdf/1910.09273, https://arxiv.org/pdf/2405.13491 nicht gelesen) | [nicht verifiziert] |

## Was nicht verifiziert werden konnte
- JUNO „2026“ 0,3036 ± 0,0064 (nur Bestand), NuFIT-6.1-Fehler 0,0067 (nur Bestand), Planck 2018 (nur Bestand).
- HL-LHC-Zielgenauigkeit der Experimente für m_W (Yellow Report nicht erreicht); der Wert 5 MeV stammt von einer Vortragsfolie.
- Zielgenauigkeit Ω_m für DESI final und Euclid.
- LHC-Kombination m_W (arXiv 2308.09417) nur als Treffer, nicht gelesen.
- Alle [Seite]-Werte beruhen auf der Zusammenfassung des Abruf-Werkzeugs; nicht gegen die Originaltabellen gegengelesen.
