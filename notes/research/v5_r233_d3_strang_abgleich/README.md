# v5-r233: H719 — d3-Strang-Abgleich (die drei Dokumentations-Stränge zum fehlenden Stück „Zählgröße → Winkel")

Runde v5-r233 des Quantum Sphaera Companion (30.12.2026). Test H719 (k994/k994b), Autor „weiter“.
Vorab-Notiz vor der Rechnung committet und gepusht (a68f44c4); datierter Nachtrag vor dem finalen Lauf (8e26833c).

## Befund

**H719: trägt (d3-Strang-Abgleich).** Die drei nie abgeglichenen Stränge zur d3-Lücke sind vereint:

- **Berry-Geometrie (r28, exakt reproduziert):** Oktant-Raumwinkel π/2 (= sphärischer Exzess 3·π/2 − π);
  Berry-Phase Spin-½ ohne Kappe = π/4 (der H102-Baumwert); Fall-A-Form Phase_A(Ω) = π/4 − Ω/2 — **identisch zur
  H102-Form**; mit γ_Z trifft A den Zielwert 2/3 auf 3,498·10⁻⁵ (r28: 3,5·10⁻⁵), mit dem Kanalwert 6φ der gemessene
  Fluss 3δ_e exakt (Identität π/4 − 3φ = 3(π/12 − φ)).
- **Fall B hergeleitet und ausgeschlossen:** Phase_B(Ω) = (π/2 − Ω)/2 + Ω(π/2 − Ω)/2/(4π − Ω) = 0,6794753117
  (r28: 0,679475); B-Scheitel Ω_B = 0,2656492548 sr = 1,118368·γ_Z (r28: 1,118 γ_M); **z_B = 5474σ** gegen den
  gemessenen Fluss — B ist keine Option, A der Datenzweig; der Grund für A bleibt Umkehrwalze-Lesart (r28).
- **Wert zählnativ:** Öffnungswinkel-Wurzel θ\* = 0,237532957966 = γ_Z auf 3,4·10⁻¹¹ (Bilanz an der Wurzel
  5,4·10⁻⁵¹); Bilanz(6φ) = +5,70·10⁻⁴ > 0 — der Kanalwert ist nicht die Wurzel; die Umformung trägt „keine neue
  Information" (CT-001 S3(1)). κ = 6φ/γ_Z = 0,9997098769: 2,25σ (CT-001-σ) bzw. 6,89σ (H633-σ) neben 1 rad —
  die H102-Spannung in Kopplungs-Kleidung.
- **25/25 Fundstellen; Kette 14/14:** 1 Erkundung (Berry-Struktur r28, seit 15.11. im Bestand), 2 exakt,
  1 gemessen-vs-Zählwert, 1 Dokumentations-Korrektur (H711s „Berry … nicht vorhanden" präzisiert: die Struktur
  existiert, die hergeleitete Karte fehlt; H711s Scan bleibt richtig), 1 hergeleitet-plus-Daten, 1 Umformung,
  2 Lesart (γK-Winkel r10.1; I1-Brücke), 1 placeholder (CT-002), 2 hergeleitet (K→θ-Karte H171a — die einzige
  Zahl→Winkel-Karte, polar, Azimut frei; ln-Lesart H711), 1 offen-benannt (Reste), 1 gesetzt (H102 eingefroren).

## Lesart

Die Stränge ergänzen sich: FORM Berry-getragen (r28, Lesart), WERT zählnativ (Umformung) mit der bekannten
Zählwert-Kanalwert-Spannung, KOPPLUNG CT-002 (placeholder, I1-Lesart). Die d3-Angriffsfläche schrumpft auf drei
benannte Stücke: **Kappengröße** (warum Ω = γ_M — mit OP1 vereint per r28-Regel „Kern = Flächenquant des
Beobachter-Frames"; „keine eigene Lücke mehr, sondern dieselbe wie OP1"), **Fallwahl-Grund** (Umkehrwalze, Lesart),
**CT-002-Kopplung** (placeholder). Die azimutale Wertfrage bleibt die ρ-Festlegung (H167d1). H711s Winkel-Inventar
bleibt richtig — er stellte nur nicht die Karten-Frage.

## Kontrollen

- Gegenprobe k994b (mpmath 50, umgekehrte Traversale, Kappenhöhe statt Raumwinkel, Bisektion statt findroot,
  Substring-Zitate): `vergleich994.json` 47/47 in Toleranz.
- Entwicklungsläufe offengelegt: H719c-Schranke unter Eingabepräzision (Nachtrag 8e26833c vor dem finalen Lauf);
  Gleichheits-Prädikate als mpmath-Toleranz 1e-40; zwei Muster an Wortlaut angepasst; k994b-Bisektion initial
  invertiert, vor dem finalen Lauf korrigiert. Kein anderes Vorab-Kriterium geändert.
- Frame: Berry-Phase Spin-½ Lehrbuchgesetz, M-Bild wie r28; kein Urteil von H633/H711/r28 geändert; H102 bleibt
  eingefroren.
- QAM: Receipt 14d50e846acc28d6, Record 4566147C, Status continue.
- Build: `build_v5_documents` candidate-built, compile-log 0 Fehler; outline 231 Einträge; guards 0.

## Guard

Seed-Liste 6/1/8 unverändert; Register v5.16.0 unverändert (Audit liest nur); OP1–OP5, C5, C6/T2 bleiben offen;
kein OP wird als geschlossen dargestellt; H102 eingefroren; nichts veröffentlicht; keine neue Λ-Rechnung (OP5-Sperre).

Nächste freie Nummern: H720, k995, v5-r234.
