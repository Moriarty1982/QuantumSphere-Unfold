# v5-r62: H543-Kandidaten-Inventur — kein Bestands-Posten trifft (Punkt 116)

Runde mit einer Rechnung (k798, zeilenbasierte Inventur, **nicht blind** —
Vorab-Protokoll V1–V7 im Skriptkopf vor der Auswertung fixiert; RAM-Check vor
dem Lauf: 11,6/31,1 GB frei), am 10.12.2026 (Commit fe4423a3). Auftrag (H543,
v5-r61): systematische Suche im Bestand nach Posten, die die zwei
Anforderungswerte der Stelle treffen — **(C)** geerdeter Koeffizient des
einzigen fallenden Terms C·sech(2η): C_req = 0,06504/0,33483 ω_T² (Variante b,
k771-konform) bzw. 0,0379/0,1814 ω_T² (Variante a); **(T_U)** Umlauf-/
Perioden-Posten an der Wand mit γ_L·T_U ≡ τ₀ (mod 2π), T_U,req(m = 1) =
2,1572 ω_T⁻¹. Prüfgleichungen: k797 W4/W5. Register v5.9.0, v5.10.0, v5.11.0
und v5.12.0 (v5-r43) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit,
8 strukturelle Setzungen** (gleich).

Ordner: `notes/research/op_stelle_aufbau_2026_12_09/` (k798 mit `run/`-Ausgabe).

| Teil | Inhalt | Urteil |
|---|---|---|
| V1/V2/V3 (Korpus, Kandidaten) | Korpus **6854 Dateien, 652 114 Zeilen** (notes/research, wiki, project_state, sources/research, qam); aus Zirkularität ausgeschlossen: der Stellen-Ordner, v5_r61, llm/, alle run/-Ordner; **einbezogen** dagegen die Skript-Ausgaben (`*_out.txt`) und Arbeitsnotizen (das Negativergebnis gilt erst recht). Klasse C (Koeffizient/Stärke, ω_T²): 13 745 Keyword-Zeilen → **3589 distinkte Werte**, plus Vorab-Listen (k771-ε-Liste 15, k797-W5-Wandkonstanten 12, Register v5.12.0 mit Einheiten-Gate). Klasse T_U (Umlauf/Periode, 1/ω_T): 6437 Zeilen → **2504 distinkte Werte**, plus W4-Liste (8); Frequenz-Posten zählen nicht (T_U ist eine Länge) | erfüllt |
| V4 (Tore) | dokumentierte Unsicherheit σ der Zeile (d ≤ 3σ) bzw. lokales Nullmodell nach dem k797-W3-Muster (Dichte ρ im Fenster Ziel ± 0,5, E[d] = 1/(2ρ), HIT bei p ≤ 0,05) | fixiert vor der Auswertung |
| Ergebnis (C) | Fensterdichten ρ = 1112–1397 je Ziel. Nächstgelegene Kandidaten: 0,06463 (κ(φ)-Ergebnis H469, Abstand 0,63 %, p = 0,615 — abgeleitetes Erkundungsergebnis, kein Posten); 0,3347 (k742-Ausgabe „\|Xfix\|“, 0,04 %, p = 0,305 — Rechenlauf, kein Posten); 0,038 (k515 „Zufallsgewichte min“, 0,26 %, p = 0,199 — Rechenlauf, kein Posten); 0,181447 (QAM-Zweiring-Kalibrierkoeffizient, 0,026 %, p = 0,117 — QAM-Diagnostik, kein Modell-Posten). Drei der vier Abstände typisch (p = 0,20–0,62); der QAM-Wert ist achtmal näher als erwartet, bleibt mit p = 0,117 aber über der Tor-Schwelle | **0 p-Tor-Treffer** |
| Ergebnis (T_U) | kleinster Phasenabstand δ = 0,0066 rad bei „T = 29,11“ — eine **Datumsangabe**, kein Posten; kleinster δ eines echten Längen-/Perioden-Kandidaten 2,16396 (reduzierte Compton-Wellenlänge, fm — fremde Dimension), δ = 0,0125, p = 0,998; **bester dokumentierter Perioden-Posten bleibt \|τ₀\|** (δ = 0,1927 rad — W4-Stand unverändert) | kein Treffer |
| Tor-Bilanz | p-Tor: **0 Treffer**. σ-Tor: **24 Voröffnungen, sämtlich Artefakte** — Fremd-Unsicherheiten in der Zeile (Higgs ± 0,11 GeV, Σm_ν ± 0,24 meV, Yb⁺ ± 3,0·10⁻⁹), das Datum 29.11, der QAM-Kalibrierwert; Lektion: eine per Zeile extrahierte „±“-Zahl lässt sich der Kandidatenzahl nicht zuverlässig zuordnen — das σ-Tor ist in dieser Form unbrauchbar und wird als solches vermerkt; die Urteile ruhen allein auf dem Nullmodell-Tor | dokumentiert |
| V5 (Look-elsewhere) | Prüfung C: 3589 × 4 Ziele = **14 356 Vergleiche** (davon 2 registrierte Var-b-Ziele); Prüfung T_U: 2504 × 1 Bedingung = 2504 (konservativ ×4 für m = 1…4: **10 016**) | gezählt |

Kern:
- **Urteil: KEIN dokumentierter Bestands-Posten trifft (C) oder (T_U)** — H543
  bleibt offen; die k796/k797-Lücke ist nach der erweiterten Inventur unbesetzt.
  Die Stelle braucht weiter den I4-Kanal (einen Modell-Grund für C aus
  Kondensat/Registerbreite) oder einen **neuen** Wörterbuch-Posten T_U an der
  Wand — nichts davon ist im Bestand.
- **Grenzen (V7):** zeilenbasierte Extraktion (eine Zahl in der Folgerzeile wird
  nicht zugeordnet); abgeleitete Ausdrücke sind keine Posten — Beispiel:
  c²/2 = 0,0647 läge 0,5 % an Ziel 1, ist aber nicht als Posten dokumentiert und
  zählt nicht; das Keyword-Netz ist im Skriptkopf dokumentiert und vor der
  Wertebetrachtung fixiert; die Klassengrenze „Frequenz ≠ Periode“ ist gesetzt.
- Vierstellige Dezimalübereinstimmungen sind genau das, was ein 652 000-Zeilen-
  Korpus an Koinzidenzen produziert (QAM-Koeffizient 0,181447).

Guards unverändert; OP1–OP5, C5, C6/T2 offen (OP1 bleibt offen — Guards stehen).
Register v5.12.0 unverändert, Seed-Liste gleich.
Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: v5-r63; nächste freie Nummern ab H544, k799, Punkt 117 (gegen
main und offene Zweige prüfen).
