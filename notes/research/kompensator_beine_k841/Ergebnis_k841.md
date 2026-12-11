# Ergebnis k841 (Erkundung, 11.12.2026): zwei Kreise, zusätzliches Bein am Kompensator

Status: **Erkundung**, kein Urteil, keine H-Nummer. Vorab festgehalten in `Erkundung_k841_vorab.md` (Commit 52f71071, vor der Rechnung).
Anschluss: H570 (k840, k840c). Werkzeuge: Python (`k841_beine.py` → `k841_out.txt`), Wolfram exakt (`k841b_gegenprobe.wl` → `k841b_out.txt`).
Seed-Liste: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Register v5.13.0 unverändert. Z2 und OP3 offen.

## Bauarten (alle aus J_B,t = e^{tG} J_B e^{−tG}; die Lesart „das fehlende Bein sitzt beim Kompensator“ ist gesetzt)

| Bauart | Strahlen im Kern | Defekt im Kern (exakt) |
|---|---|---|
| A: eine Spiegelung, beidseitig [J, P_ψ] = 0 (H570) | 2, Abstand 90° | cos²(2θ + 3t) |
| B: drei Stellungen im Abstand 20°, beidseitig | 6, Abstand 30° | Produkt = cos²(6θ + 9t)/16 |
| C: drei Spiegelungen im Abstand 40°, einseitig Jψ = ψ („drittes Bein“) | 3, Abstand 60° | Produkt = 4 sin²(3θ − 3π/4 + 9t/2) |
| D: eine Spiegelung, einseitig | 1 | 4 sin²(θ − π/4 + 3t/2) |

## Befunde

1. **Hergeleitet (exakt):** Kernblock von J_B,t ist {{sin 3t, cos 3t}, {cos 3t, −sin 3t}}, vom Rest entkoppelt, Periode 120° in t.
   Der Kopienschritt 120° ändert den Kernblock nicht (auf den 14 Richtungen schon). **Die drei Stellungen sind nicht die Kopien-ℤ₃**
   (Erwartung 1 bestätigt). Die Schritte 20° (B) und 40° (C) stehen im Bestand nicht.
2. **Das dritte Bein schließt alle Kernwörter der Lage (N):** Bauart C bei t₀ = 30° (mod 40°): 414 von 414, am Baum und am gemessenen δ
   (Erwartung 2 bestätigt). Bauart A höchstens 366. Bauart B schließt ebenfalls 414 (t₀ = 10° mod 20°), braucht dafür aber sechs Strahlen.
   Das dritte Bein ist die Dreifachwinkel-Form 4 sin² 3θ, dieselbe Form wie Rest² = cos² 6δ in H293 und H570 Teil B.
3. **Felder und Kernwörter schließen in keiner Bauart zugleich** (Frage 3). Die drei Generationsfelder (N) schließen je bei einem eigenen t:
   am Baum 120°, 60°, 180° (mod 180°), am gemessenen δ 115,5°, 55,5°, 175,5° (Verschiebung 2φ). Die Wörter schließen bei t₀ ≡ 30° (mod 40°) bzw. 10° (mod 20°).
   Kleinster Feld-Defekt in einer Stellung, die alle Wörter schließt: 0,030 (Baum), 0,009 (B, gemessen) bzw. 0,064 (C, gemessen). Abstand in t: 10° am Baum, 5,5° gemessen.
   Bauart B schließt am Baum bei t₀ = 80° und 100° alle drei Felder kopienweise, dort aber kein Kernwort (N).
4. **Die Beinzahl trennt (N) nicht von (G)** (Erwartung 4 bestätigt). Die Lage (G) hat 414 gerade Kernwörter bei 0° und 132 ungerade bei 45°/135° (Baum)
   bzw. 38,197°/141,803° (gemessen, −3δ). In jeder Stellung, die (N) schließt, schließen die geraden (G)-Wörter mit. Die ungeraden (G)-Wörter schließen am gemessenen δ in keiner Bauart
   und keiner Rasterstellung, am Baum nur dort, wo (N) offen ist (t₀ ≡ 0° mod 20°).

## Einordnung
- Hergeleitet: die Formeln der Tabelle, Befund 1.
- Gesetzt: Lesart des „fehlenden Beins“, Bauarten B und C (Schritte 20°/40°, einseitiger Abschluss), die Stellung t₀.
- Nachträglich: Zählungen der Befunde 2 bis 4 (Raster 0,5°, Schwelle 1e-9).
- Kein Seed-Eintrag berührt. Das dritte Bein macht den Wort-Kreis deckungsgleich, legt aber weder die Stellung noch die Lage fest,
  und der Abstand zwischen Feld- und Wort-Stellung bleibt (am Baum 10° in t = 15° im Kern).

## Mögliche Folgefragen (Entscheidung des Autors)
- Abstand Feld-Stellung zu Wort-Stellung am gemessenen δ ist 5,5° = 10° − 2φ: prüfen, ob eine Stellung des Bestands (z. B. Viertelphase, H379) genau diesen Abstand trägt.
- Die Dreifachwinkel-Form als eigenes Objekt: Abschluss „z³ reell“ im Kern ℂ (H290) statt dreier Spiegelungen.
