# Vorab-Notiz H552: Welche Rate legt die Rang-1-Bedingung fest (Tiefe, Ring, Meridian)?

**Stand:** 11.12.2026, vor der Rechnung festgelegt. **Überwiegend nicht blind:** Teil a ist vor der Rechnung überschlagen (Erwartung unten);
offen sind Teil b (Integrabilität) und die Fundstellen in Teil c. Anlass und Modelle wie H551. Nummern: H552, k821.

## Frage
H548 fand: u_eff² = 1 − K²/4, Rang 1 genau bei K = ±2; die Meridianrate K_perp blieb gesetzt. Die Formel aus H280 gilt für die Drehung der
Spiegelrichtung längs der **Tiefe** der Wand. Die Kette benutzt K als Rate längs des **Rings** und K_perp längs des **Meridians**. Geprüft wird,
welche dieser drei Raten die Rang-1-Bedingung festlegt und ob der Bestand die anderen daran bindet. Davon hängt ab, ob H548a („K ∈ ℤ ist keine eigene
Annahme“) ohne Zusatz gilt.

## Vorwissen geprüft
- **H280:** ψ(s) = e^{−Ksi/2}·exp(s·u_eff) längs der Tiefe s; „dreht sich die Spiegelrichtung über die Wandtiefe ½ ln 3 um ln 3 rad“.
- **H283, k790 (SB):** die Wand hat nur eine Länge (1/m); Ganghöhe π in Wandeinheiten.
- **H354 (ii), k789, k787 P1:** „Kräuselung längs des Rings“; Kräuselung und Monodromie sind eine Operator-Familie Ad_d.
- **k784, k785:** „K = 2 je Längeneinheit“; Θ = K·2πr + π am Meridian (dort K statt K_perp). **k790:** K_perp = K „gesetzt … ohne Bestands-Eingang“;
  K_perp ∈ {1, 2} ausgangsinvariant. **k794/H542:** K_perp als verstecktes Bit, messbar über V10.
- **H348/H352:** Schlauch = Wandregion, Linie = Wandtiefe (Tiefe = radiale Richtung des Schlauchs).
- **H548:** Rang 1 ⇔ K = ±2 im H280-Modell; Fundstelle für Rang 1 am Meridian fehlt.
- Kein Test im Bestand trennt die drei Raten in einer gemeinsamen Lösung.

## Aufbau (Skript k821, Gegenprobe k821b in Wolfram)
Koordinaten am Schlauch: Tiefe ρ, Ringlänge ℓ, Meridianbogen m = r·φ. Winkel der Spiegelrichtung θ = K_ρ·ρ + K·ℓ + K_perp·m (linear),
u(θ) = d(θ)·j·d(θ)⁻¹, Wandgleichung ∂_ρ ψ = u(θ)·ψ.
- **a.** Prüfe ψ = d(θ)·exp(ρ·u_eff)·ψ₀ mit u_eff = j + (K_ρ/2)·i: löst die Wandgleichung für beliebige K, K_perp; Rang von u_eff in Abhängigkeit von
  (K_ρ, K, K_perp).
- **b.** Transport längs ℓ und m: A_ℓ = (∂_ℓψ)ψ⁻¹, A_m = (∂_mψ)ψ⁻¹; Integrabilität (Krümmungen F_ρℓ, F_ρm, F_ℓm); Quadrat des Erzeugers längs einer
  Richtung a·∂_ρ + b·∂_ℓ + c·∂_m. Gibt eine Bedingung des Bestands (Rang 1, Eindeutigkeit am Meridian Θ ≡ π, Ring-Schließung, Integrabilität) eine
  Gleichung zwischen K_ρ, K und K_perp?
- **c.** Fundstellen: Sagt der Bestand, dass die Ringrate die Tiefenrate ist (H354, k777, k784, k787, k789, README der Topologie-Spur)? Wörtlich mit
  Datei und Zeile.
- **d.** Folgen einer einzigen Annahme „eine Rate in allen Richtungen“ (K_ρ = K = K_perp): z = ⌈K_perp·d_T⌉, r, β; Vergleich mit K_perp = 1.

## Frame und Versatz
Rahmenfreie Wandalgebra; keine Übersetzung. Das m_W-Fenster geht in kein Kriterium ein.

## Hypothesen und Kriterien
- **H552a:** Die Rang-1-Bedingung legt nur die Tiefenrate fest (K_ρ = ±2), für beliebige K und K_perp. Erwartung: erfüllt.
- **H552b:** Eine Bedingung des Bestands bindet K und K_perp an K_ρ (dann K = K_perp = 2 hergeleitet, r = 1 ohne Ganzzahligkeit, H542 entschieden).
  Erfüllt nur, wenn Teil b eine solche Gleichung liefert oder Teil c einen Satz des Bestands mit Herleitung. Erwartung: nicht erfüllt.
- **Kontrolle V0:** für K_ρ = 2: u_eff² = 0; Lösung erfüllt die Wandgleichung symbolisch (Rest 0); β(K=2, r=1, k=4) = 0,549417509080936.
- **Urteil:** trägt = b erfüllt; widerlegt = b nicht erfüllt. Ist a erfüllt und sagt Teil c nur „je Längeneinheit“ ohne Herleitung, dann gilt H548a
  nur unter der Lesart „eine Rate in allen Richtungen“; das wird als **Präzisierung zu H548** ausgewiesen.

## Folge, vorab festgelegt
- Trägt: K_perp = 2 und r = 1 folgen; Vorschlag an den Autor zu H542.
- Widerlegt mit Präzisierung: Die Restannahme heißt dann „eine Rate in allen Richtungen der Wand (Isotropie in Wandeinheiten)“; sie ersetzt
  „K ∈ ℤ“, „K_perp ∈ {1, 2}“ und die z-Minimalität durch eine Annahme, ist aber nicht hergeleitet.
- **Seed-Liste:** kein Eintrag kann fallen. OP1 bleibt offen.
