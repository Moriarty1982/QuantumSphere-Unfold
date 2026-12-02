# Ergebnis H349 (k576): Die gebogene Lichtlinie (x³-Bahn) als Band, an den äußeren Punkten verklebt

Stand 02.12.2026. Vorab-Notiz: `Vorab_H349_Spinorband_Kubisch.md` (Commit a045d99, vor der Rechnung). **Teilweise nicht blind** (K-1 und K-2
elementar; blind nur der Listenvergleich K-3).

## Urteil
**Trägt teilweise** (K-1 und K-2 wie erwartet, K-3 ohne Treffer). Klebt man die x³-Linie an den äußeren Punkten mit J als Dualitätsdrehung
(t ↦ −1/t), wird sie ein Spinorband: Das Feld (E, B) dreht sich je Umlauf um eine Vierteldrehung, nach zwei Umläufen steht −1, nach vier ist es
wieder gleich; gegen die Zustandskugel ist (E, B) ein Spinor. Eine Zahl folgt daraus nicht; K = 2 folgt nicht.

## Befund
**K-1 (Naht).** Tangentenwinkel an beiden Enden 71,565°, Gesamtdrehung der Tangente 0; Krümmung ∓3/(5√10) = ∓0,1897 an den Enden. Die verklebte
Kurve ist an der Naht C¹, nicht C² (Krümmungssprung 0,379). Die Naht ist also eine echte, sichtbare Stelle. Bogenlänge 3,0957 bei gleicher
Achsenskala, aber skalenabhängig (2,365 bei λ = ½, 4,843 bei λ = 2).

**K-2 (Holonomie).**
- Verschiebung längs der 45°-Sehne: Ring, kein Vorzeichen.
- Spiegelung E ↔ B (det −1, Lesart t ↦ 1/t): Ordnung 2, nicht orientierbar (Möbius). Auf den Bilinearen: E² − B² ↦ −(E² − B²), 2EB bleibt
  (Spiegelung der Kugel).
- Dualitätsdrehung J (E → B, B → −E; Lesart t ↦ −1/t): det 1, J² = −1, J⁴ = 1. Bilineare: (E² − B², 2EB) ↦ −(E² − B², 2EB), also Drehung der
  Kugel um 180° (M ↔ T). Allgemein dreht eine Drehung um α in der E/B-Ebene die Bilineare um 2α (Nullrest in beiden Werkzeugen). J bildet die
  Lichtrichtung 45° auf 135° ab.
- Damit ist entschieden, welche Lesart von J zum Spinorband gehört: t ↦ −1/t. Das 3D-Bild vom 02.12. (`sphaere_3d_bild.png`) schrieb t ↦ 1/t;
  das war für dieses Bild die Spiegelung und ist hier berichtigt.

**K-3 (gedrehte Spiegelwand längs der Schleife).** Mit J verträglich nur bei θ(S) ≡ π/2 mod π, also K·S = π/2 + nπ. Nächstes K an 2 je
Länge: ½ ln 3 → 2,860; 1 → 1,571; β_sym → 2,859; artanh β_sym → 2,544; ln 3 → 1,430; π (Ganghöhe H283) → 1,5; Bogenlänge → 1,522; Sehne → 1,666.
**Kein Treffer.** K = 2 bräuchte S = π/4, 3π/4, 5π/4.
- **Nachträglich:** S = π/4 ist der 45°-Winkel der Lichtachse in Bogenmaß. Eine Schleifenlänge gleich einem Winkel hat im Bestand keinen Grund
  (Länge und Winkel sind verschiedene Größen); gewertet wird das nicht.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** Naht C¹/nicht C², Holonomien der drei Klebungen, Doppelwinkel zur Kugel, Spinorverhalten von (E, B) gegen die Kugel,
  Bedingung K·S = π/2 + nπ.
- **Gesetzt:** das Bild selbst (Band über der x³-Linie, Faser = E/B-Ebene der Felder); die Wahl der Klebung (J als Dualitätsdrehung, gestützt
  durch H297, aber nicht erzwungen); die Längenliste in K-3.
- **Nachträglich:** S = π/4 für K = 2 (nicht gewertet).

## Folge
Register unverändert; OP1 offen (K = 2 bleibt Setzung, H284–H287). Anschluss an H309/H310: Die Klebestelle ist eine Naht im Sinn der Spirale;
eine Länge je Zelle liefert sie nicht. Offen und nicht gerechnet: ob die Spinor-Hülle von J (Phase e^{iπ/4}, Ordnung 8) etwas mit dem Kern bei
45° (H290) zu tun hat.

## Werkzeuge und Grenzen
Python (sympy/numpy/scipy; `k576_test_h349.py`, `k576_out.txt`), Wolfram Language unabhängig (`k576b_gegenprobe.wl`, `k576b_out.txt`; nur
Warnungen zu undefinierten Hilfssymbolen). Zeichnung `spinorband_bild.py`/`.png` (auch in `/mnt/project-files/zwei-sonden-bild/`). Qiskit und HDL
nicht einschlägig. Grenzen: ebene x³-Linie, Faser zweidimensional (E/B-Ebene); die volle Feldsprache (𝕆, ℂ⁷) ist nicht verwendet.
