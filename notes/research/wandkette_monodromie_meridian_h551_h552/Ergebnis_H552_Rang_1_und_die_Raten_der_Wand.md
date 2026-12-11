# Ergebnis H552 (k821): Rang 1 legt nur die Rate längs der Tiefe fest; Ring- und Meridianrate bleiben gesetzt

**Stand:** 11.12.2026. Vorab-Notiz `Vorab_H552_Rang_1_und_die_Raten_der_Wand.md` (Commit d99c1aad, vor der Rechnung, unverändert).
Rechnung `k821_test_h552.py` → `k821_out.txt` (Python/sympy exakt, 35 von 35 Kontrollen bestanden, Fundstellen als Textblock „Teil c“),
Gegenprobe `k820b_k821b_gegenprobe.wl` → `k820b_k821b_out.txt` (Wolfram, stimmt überein). Rechnung und Fundstellen-Suche Claude Sonnet
(Subagent); Hypothese, Kriterium, Gegenprobe und Urteil Claude Fable 5.2. Freier Arbeitsspeicher 15 GB. Nicht blind (Erwartung vorab notiert).

## Urteil: widerlegt
H552a erfüllt, H552b nicht erfüllt (Urteilsregel der Vorab-Notiz: trägt nur mit b).

## Ergebnis
**Teil a.** Mit θ = K_ρ·ρ + K·ℓ + K_perp·m löst ψ = d(θ)·exp(ρ·u_eff)·ψ₀, u_eff = j + (K_ρ/2)·i, die Wandgleichung ∂_ρψ = u(θ)ψ für
beliebige K und K_perp. u_eff² = (1 − K_ρ²/4)·1. Rang 1 genau bei K_ρ = ±2; K und K_perp kommen nicht vor.

**Teil b.** Transport längs Ring und Meridian: A_ℓ = −(K/2)·i, A_m = −(K_perp/2)·i. Alle drei Krümmungen sind null für beliebige Raten.
Erzeugerquadrat längs a∂_ρ + b∂_ℓ + c∂_m: im festen Rahmen (a² − (bK + cK_perp)²/4)·1, im mitgedrehten Rahmen a²(1 − K_ρ²/4)·1. Weder
Integrabilität noch Rang 1 binden K oder K_perp an K_ρ. Verlangt man zusätzlich die Wandgleichung auch längs ℓ und m (∂_ℓψ = λuψ,
∂_mψ = μuψ), gibt die Integrabilität K = λK_ρ und K_perp = μK_ρ; λ = μ = 1 ist dann die Annahme „eine Rate“, keine Folge.

**Teil c (Fundstellen, 20 geprüft).** Hergeleitet ist nur die Tiefenrate (H280: ψ(s) entlang der Tiefe). K = 2 längs des Rings ist überall
eingesetzt („mit K = 2 je Längeneinheit“, k784:15, k785:17; H354: „Gesetzt: … K = 2 längs des Weges“; k777:18). K_perp = K heißt in k790
„gesetzt … ohne Bestands-Eingang“; k793 und das README der Topologie-Spur führen „eine Rate gegen zwei“ als offene Lesart. Keine Stelle
leitet die Gleichheit der Raten her.

**Teil d.** K = K_ρ = 2 fest: K_perp = 1 und 2 geben beide r = 1, β = 0,549417509080936 (bekannt, k790). Eine Rate R in allen Richtungen:
R = 2 gibt Rang 1 und den Ausgang; R = 3 gibt mit z = 2, r = 2/3, w = 1 dasselbe β, aber Rang 2. Unter „eine Rate“ trennt also erst Rang 1
R = 2 von R = 3; Ganzzahligkeit und Fenster tun es nicht.

## Lesart
- **Hergeleitet (exakt):** Die Rang-1-Bedingung („Wand = Verzweigung“) ist eine Aussage über die Drehung längs der Tiefe.
- **Präzisierung zu H548 (k817):** H548a („K ∈ ℤ ist keine eigene Annahme, K = 2 folgt aus Rang 1“) gilt für die Ringrate nur unter der
  Lesart „eine Rate in allen Richtungen“. Diese Lesart ist gesetzt. Unter ihr folgt auch K_perp = 2 (das Bit H542 fiele auf z = 2); ohne
  sie sind Ringrate K = 2 und Meridianrate zwei eigene Setzungen. Der in H548 nachträglich notierte Schluss „Rang 1 am Meridian gäbe
  K_perp = 2“ ist in dieser Form nicht gedeckt: Rang 1 sagt über den Meridian nichts.
- **Gesetzt bleibt:** „eine Rate“ (oder gleichwertig K = 2 am Ring und K_perp ∈ {1, 2}), Tiefe ½ ln 3, k = 4, Drehsinn.
- **Nachträglich (kein Befund):** Im festen Rahmen sind die Richtungen a = ±(bK + cK_perp)/2 lichtartig (Erzeugerquadrat null). Ob eine
  solche Richtung im Bestand eine Rolle hat (Lichtlinie), ist nicht geprüft.

## Kontrollen und Grenzen
Frame und Versatz: rahmenfreie Wandalgebra, keine Frame-Abbildung; das Fenster ging in kein Kriterium ein. Modell: Winkel linear in den
drei Koordinaten, Transport als reine Drehung (so im Bestand, H280/k785). Fundstellen-Suche über die genannten Ordner, nicht über alle
Notizen; die Einordnung der Zitate ist meine.

## Folgen
- **Seed-Liste:** Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); nicht geändert. OP1 offen.
- Restannahmen der Wandkette nach H548 bis H552: Verzweigungs-Lesart (gibt Tiefenrate 2), „eine Rate“ bzw. Ringrate 2 und Meridianrate,
  Tiefe ½ ln 3 mit u² = 0, Auswahl k = 4 (Fenster), Drehsinn H540 (Fenster), η nicht gebaut (H543).
