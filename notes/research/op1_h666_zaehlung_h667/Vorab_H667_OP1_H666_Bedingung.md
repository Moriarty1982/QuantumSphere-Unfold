# Vorab-Notiz H667: H666-Abschlussbedingung auf die OP1-Ring-Zählgleichung anwenden

**Stand:** 26.12.2026, vor der Rechnung festgelegt. **Teilweise blind** (partial): die Ring-Zählgleichung, ihre 36 Gleichungen je Drehsinn und die nächsten Wurzeln (k = 3,3077 / 3,4984) stammen aus H629 (v5-r146) und liegen im Repo vor (nicht blind); blind sind die Abstandsstatistik |k* − n| über alle 72 Gleichungen, der Störungs-Monte-Carlo (Saat 667) und die Frage, ob unter der H666-Bedingung ein k selektiert wird. Autorzitat: „dann gehen wir op1 an“, Kandidat 3 (26.12.2026).

## Vorwissen geprüft

- **H629 / v5-r146** (`notes/research/globale_zaehlung_k4_h629/`, Vorab 13709c3, k904): 36 Ring-Zählgleichungen je Drehsinn (A1/A2/A3 × g ∈ {1,2} × rng ∈ {Z, N0} × γ ∈ {γ_T, γ_M, γ_P}); kein ganzzahliger Treffer, nächste Wurzeln k = 3,3077 (s=+1) und 3,4984 (s=−1); „keine Zählung trifft“ gilt nur für diese gesetzte endliche Familie.
- **H666 / v5-r181** (`notes/research/v5_r181_c5_h666/`, Vorab 31c056c2, k941): C5-Schwellenfrage im Sondenmodell beantwortet — exaktes Nullwerden von J nur auf Maß-null-Familien; Abschlussbedingung für OP1/C6: „kein exaktes Nullwerden fast überall“.
- **H660 / v5-r176** (`notes/research/zaehlregel_turm_gewichte_h660/`): Turmgewichte liefern keinen strengen Treffer für β_sym; S2 bleibt gesetzt, β_sym Zählpostulat.
- **Wurzelkarte (Forschungsstand, 18.11.2026, Notiz `op_cross_map_2026_11_23`):** seit r31/r52 hängt OP1 allein an den Zählregeln; jede Zahl von OP2–OP5 ist eine Funktion von β_sym aus OP1.
- Frame-Werkzeug-Matrix, Zeile „Zählregeln“ (notes/anleitungen/frame-werkzeug-matrix.md): jeweils eine Zählung, kein Frame; Zustandszahlen.

## Aufbau

Skript `k942_op1_h666.py` (k942), Ausgabe `k942_out.txt` + `k942_daten.json`; Wolfram-Gegenprobe `k942b_gegenprobe.wl` → `k942b_out.txt`. Die 36×2 Ring-Gleichungen werden aus k904 übernommen (Funktion `F_mp(k, s, cc, area, g, rng, gamma)`, γ_T/M/P wie in H629, Arbeitspräzision mpmath 40 Stellen, Wurzeln mit Residuen < 1e-30). Zusätzlich: Störungs-Monte-Carlo über die drei γ-Werte.

## Frame und Versatz

Rechen-Frame: keiner — rahmenfreie Algebra und Zahlen (wie H629/H660). Invariant: β < 1 und die Holonomien; übersetzt wird nichts. Die Zählungen tragen die Frames (γ_M zu M, γ_T zu T, γ_P zu P), behauptet wird keine Frame-Wahl des Rings. Das m_W-Fenster geht in kein Kriterium ein. Matrix-Zeile: „Zählregeln (DL, ABCK, Casimir/glatt) | kein Frame | Zustandszahlen“. Offene Wahl: keine (β_sym wird nicht variiert; die γ-Störung in H667c ist eine Modellstörung der Zählwerte, keine Frame-Wahl).

## Hypothesen und Kriterien

- **H667a (kein exaktes Nullwerden auf der gesetzten Familie):** Für alle 36 Gleichungen × 2 Drehsinne (72 Wurzeln k* ∈ (0,5, 12]) gilt: min over integers n of |k* − n| > 1e-8. Arbeitspräzision 1e-25, Residuen < 1e-30. Schranke nicht unter 1e-8 (numerischer Boden ~1e-25, aber Abstandsentscheidung erst ab 1e-8).
- **H667b (Kontrolle, Sensitivität):** dieselbe Familie nähert sich ganzen Zahlen an: min |k* − n| ∈ (1e-3, 1e-1) (erwartet nahe 3,3077/3,4984). Sonst ist der Scan blind und H667a wertlos.
- **H667c (H666-Bedingung, Störungs-Monte-Carlo):** γ_T, γ_M, γ_P werden um δ ∈ [−1e-3, 1e-3] gestört (gleichverteilt, Saat 667, N = 64 Familien à 72 Gleichungen); Anteil der gestörten Gleichungen mit |k* − n| < 1e-8 für ein n ist 0/4608. Kriterium: Anteil = 0 (exaktes Nullwerden nur auf Maß-null-Familien, konsistent mit H666).
- **H667d (Folge für OP1, vorab festgelegt):** Die Ring-Zählgleichung selektiert unter der H666-Abschlussbedingung kein k (insbesondere nicht k = 4) und leitet β_sym nicht her. Bei erfülltem a+c: Urteil „trägt teilweise“ — die Abschlussbedingung ist mit der Zählfamilie verträglich, selektiert aber nichts; OP1 bleibt offen, Zählregel S2 bleibt gesetzt, Seed-Liste und Register unverändert. Bei Verletzung von a (ein |k*−n| < 1e-8): „widerlegt“ im Sinne von „exaktes Nullwerden auf der gesetzten Familie vorhanden“ — dann wäre die H666-Bedingung für diese Familie verletzt und OP1/C6-Abschlussbedingung neu zu prüfen.

## Folge, vorab festgelegt

Bestätigt H667 die Verträglichkeit (a+c erfüllt), ist OP1 weiterhin auf die Zählregeln verwiesen, aber die H666-Bedingung schließt keinen Zählwert aus; die Herleitung von β_sym aus der Kaskadendynamik bleibt offen. Keine Aussage über OP2–OP5 (die hängen an β_sym, nicht an dieser Rechnung). Kein OP wird geschlossen.
