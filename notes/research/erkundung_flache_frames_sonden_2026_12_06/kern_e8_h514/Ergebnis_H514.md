# Ergebnis H514: Mit e₈ als übernehmender Kern-Sonde läuft J stabil länger als im Original; das Vorzeichenmuster der e₈-Zeile erklärt es nicht

**06.12.2026. Vorab-Notiz `Vorab_H514.md` (Commit a6bb783). Skript `k745_kern_e8_h514.py`, Ausgabe `k745_out.txt`; Gegenprobe `k745b_gegenprobe.wl`, Ausgabe `k745b_out.txt`.
Status: K1 erfüllt, K2 erfüllt, K3 nicht erfüllt ⇒ trägt teilweise (nach Vorab-Regel).**

## Kontrollen
- t₀(Orig) = 1,9470. Kern-Zeilen von T bestätigt (Python und Wolfram): Zeile e₀ gleichförmig −1, Zeile e₈ = τ auf den 14 Sonden, T[e₀, e₈] = −1.
- Gegenprobe (Wolfram) für den ersten e₈-Treffer (Ziehung 30): J, J', J'' und t₀ = 2,37851 wie in Python.
- T_S (Muster getauscht) ist antisymmetrisch, aber keine Vierteldrehung mehr (max |T_S² + 1| = 0,13).

## Ergebnis (neue Ziehungen, Saat 514, Klasse B)
| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K1 Stabilität | e₈: 122/19600 = 0,62 %, Median t₀ = 2,40 (10/90 %: 2,35/2,49); e₀: 66, Median 1,91; Verhältnis 1,26 | ≥ 0,5 %, ≥ 2,2, ≥ 1,1 | erfüllt |
| K2 Kopplung nötig | (T₀): 0 Treffer für e₀ und e₈ | ≤ 0,1·122 | erfüllt |
| K3 Grund = Muster der Kern-Zeile | (T_S): e₀ Median 2,01 (165 Treffer), e₈ Median 3,81 (52 Treffer) | e₀ ≥ 2,2 und e₈ < 2,0 | nicht erfüllt |

Nebenbefunde (nicht im Urteil):
- Kern-Besetzung im Lauf (Mittel der Treffer) bei t = ½, 1, 2, 4: e₀ 0,011 / 0,072 / 0,268 / 0,055; e₈ 0,019 / 0,081 / 0,250 / 0,064. Beide Kern-Sonden ziehen bis t ≈ 2 rund ein Viertel
  der Besetzung an und geben sie wieder ab; darin unterscheiden sie sich kaum.
- L(e₈) bildet e₀ auf e₈ ab, aber L₈ T L₈⁻¹ ≠ ±T: Der Takt aus Punkt 40 bildet die e₀-Läufe nicht auf die e₈-Läufe ab.
- Nachträglich: Unter T_S läuft e₈ (jetzt mit gleichförmigem Muster) noch länger (3,81), e₀ (jetzt mit τ-Muster) kaum länger (2,01). Der Unterschied hängt also nicht am eigenen
  Muster der Kern-Zeile allein, sondern an der Lage der Kern-Sonde im ganzen Netz (Kopplung e₀–e₈ und die übrigen Einträge). T_S ist dabei keine Vierteldrehung, also nicht mehr
  dieselbe Art Kopplung.

## Lesart
- Hergeleitet (im Rahmen der gesetzten Zuordnung und Skala): Übernimmt die Zeit-Sonde e₈ den Anteil einer τ = −1-Sonde, bleibt J im Median bis t = 2,40 positiv, gegenüber 1,95 im Original
  und 1,91 mit e₀. Der Effekt ist mit neuen Ziehungen stabil und braucht die Kopplung des Kerns an die Sonden. Für den Fall „Kern übernimmt Anteil einer Sonde“ ist e₈ also die
  günstige Kern-Sonde.
- Nicht getragen: die vorab vermutete Erklärung über das τ-Muster der e₈-Zeile. Warum e₈ günstiger ist, bleibt offen.
- Expansion bis t → ∞ bleibt ausgeschlossen. Register v5.11.0 unverändert; Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen); OP5 offen.
