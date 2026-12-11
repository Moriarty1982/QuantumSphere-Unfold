# Vorab-Notiz H548: Ist die Ganzzahligkeit der Ringrate K entbehrlich?

**Stand:** 11.12.2026, vor der Rechnung festgelegt. **Teilweise nicht blind:** Teil a steht als Formel im Bestand (H280, k776/k777-Kopf),
Teil b ist vor der Rechnung überschlagen (Erwartung unten), Teil c ist offen. Anlass: Frage des Autors vom 11.12.2026 („dann lass uns 1. angehen“)
und seine Wahl „Alle drei: G1, M1, B1“ auf der Entscheidungskarte. Nummern: H548, k817 (gegen `origin/main` und offene Zweige geprüft).
Modell für Hypothese, Kriterium und Urteil: Claude Fable 5.2 (Cloud-Thread); Ausführung der Rechnung: kleines Modell und Wolfram.

## Frage
Die Wandkette (v5-r48 bis v5-r59) führt „K ∈ ℤ“ als Lesart (k793, k795: „H280/H283 folgen modulo Ganzzahligkeits-Lesart und k-Minimalität“).
Geprüft wird, ob diese Lesart eine eigene Annahme ist oder schon in einer anderen Voraussetzung der Kette steckt.

## Vorwissen geprüft
- **H280 (k497):** gleichmäßig gedrehter Spiegel, ψ(s) = e^{−Ksi/2}·exp(s·u_eff), u_eff = j + (K/2)i, u_eff² = 1 − K²/4; u_eff² = 0 genau bei K = 2.
  „Nichts im Bestand legt die Drehrate fest.“ H284 bis H287: kein Grund für K = 2, vier Umbenennungen von u² = 0.
- **k776/k777 (v5-r48):** die Wand u² = 0 ist die Rang-1-Entartung der Wand-Abbildung einer zweifachen Überlagerung; im k777-Kopf steht
  „K = 2 ist durch die Verzweigungslesart getragen (u_eff² = 1 − K²/4, K = 2 ⇔ Rang 1)“. Die Verzweigungs-Rolle ist selbst Lesart (README der Topologie-Spur).
- **k790, k793 (v5-r54, r57):** K_perp und dann K ganzzahlig freigegeben; k = 4 erzwingt K = 2 im m_W-Fenster; ohne Ganzzahligkeit bleibt ein
  dünnes stetiges Intervall [1,9987; 2,0013]. Rationale K_perp (z. B. 51/37) sind nur als „bestandsfremd“ ausgeschlossen.
- **k781/k782:** Blatt-Schließung 4πw/β ≡ τ₀ (mod π), hergeleitet aus der Basis-Bedingung 4πw/β = 2πk + τ₀; die 4π sind dort K·2π mit K = 2.
- **k795 (v5-r59) P1:** „w = K·r/2, Rate K·r = 2w hergeleitet“, gewonnen durch Gleichsetzen der K-allgemeinen Ringformel β = K·r/(k+c) mit der
  Blattformel β = 4w/(2k + τ₀/π).
- **H311 (HC-Zwei), H355 (Gewicht 2):** geben eine Zwei, koppeln aber nicht an die Rate der Wandkette.
- Kein Test im Bestand prüft, ob der K-Scan (K ≠ 2) mit der Voraussetzung „Wand = Verzweigung“ verträglich ist.

## Aufbau (Skript k817, Gegenprobe k817b in Wolfram)
Wandalgebra wie k776/k777: i = [[0,1],[−1,0]], j = diag(1,−1), k = j·i, d(θ) = exp(−θi/2), τ₀ = −2 arctan(3/√2), c = τ₀/2π, d_T = ½ ln 3.
- **a.** u_eff(K) = j + (K/2)i symbolisch: u_eff², Rang, Kern; Rang-Signatur nach k776 P1. Für welche reellen K ist der Rang 1?
- **b.** Die Blatt-Schließung K-allgemein neu herleiten (Basis: K·2π·r·w/β = 2πk + τ₀ für w = 1; Blatt: zweifacher Umlauf, mod 2π) und mit der
  Ringformel gleichsetzen. Bleibt dann eine Bedingung „K·r = 2w“ übrig, oder ist sie Folge des fest eingesetzten K = 2?
- **c.** Meridianrate: Dieselbe Rang-Bedingung für eine Kräuselung der Rate K_perp längs des Meridians. Folgt K_perp = 2 (und damit z = ⌈2·d_T⌉ = 2,
  r = 1), oder verlangt der Bestand Rang 1 nur längs einer Richtung? Dazu die Stellen k785 (Θ-Formel), k787 P1 (eine Operator-Familie),
  k790 (SC), k794 (H542) im Wortlaut prüfen und zitieren.
- **d.** Liste: Welche ganzen Zahlen bleiben nach a bis c in β = K·r·w/(k + c) und was ist jede (Windungszahl einer geschlossenen Kurve,
  Periodenzahl, Lesart)?

## Frame und Versatz
Gerechnet wird in der rahmenfreien 2×2-Wandalgebra und mit Schließgleichungen auf dem Ring; kein Lehrbuch-Werkzeug mit Frame-Bezug, keine
Übersetzung nach M. β wird nur als Schließzahl benutzt; das m_W-Fenster geht in kein Kriterium ein.

## Hypothesen und Kriterien
- **H548a:** Im Modell der Kette ist der Rang der Wand-Abbildung genau für K = ±2 gleich 1 (exakt, reelles K, keine Ganzzahligkeit nötig), und jeder
  Schritt der Kette, der Blattwechsel oder Monodromie benutzt (k781, k785, k786), setzt Rang 1 voraus. Erfüllt, wenn beides exakt bzw. am Wortlaut
  belegt ist. Dann ist „K ∈ ℤ“ keine eigene Annahme, sondern in „Wand = Verzweigung“ enthalten.
- **H548b:** Die K-allgemeine Blattformel trägt K; die Identität w = K·r/2 aus k795 P1 entsteht nur durch das eingesetzte K = 2. Erfüllt, wenn die
  K-allgemeine Gleichsetzung keine Bedingung an K·r liefert. Folge: Berichtigung zu k795 („Rate K·r = 2w hergeleitet“ entfällt).
  Erwartung: erfüllt (Überschlag vor der Rechnung).
- **H548c:** Ein Satz des Bestands verlangt Rang 1 auch für die Meridianrate, sodass K_perp = 2 und r = 1 ohne Ganzzahligkeit und ohne
  z-Minimalität folgen. Erfüllt nur mit Fundstelle. Erwartung: nicht erfüllt (k790 nennt die Isotropie „gesetzt“).
- **Kontrolle V0:** β(K=2, r=1, w=1, k=4) = 0,549417509080936 (15 Stellen); u_eff(2)² = 0 exakt; Rest ≤ 1e-25 bei dps 30.
- **Urteil:** trägt = a und c erfüllt; trägt teilweise = a erfüllt, c nicht; widerlegt = a nicht erfüllt. b wird eigens ausgewiesen.

## Folge, vorab festgelegt
- Trägt (teilweise): Die Liste der Restannahmen der Kette wird umgeschrieben: statt „Ganzzahligkeit“ steht „Wand = Verzweigung (Rang 1)“, das schon
  als Lesart geführt wird; offen bleibt dann die Meridianrate (bei „teilweise“). Der K-Scan aus k793 wird als nicht mit der eigenen Voraussetzung
  verträglich vermerkt (neue Runde, append-only).
- Widerlegt: „K ∈ ℤ“ bleibt eigene Lesart.
- **Seed-Liste:** kein Eintrag kann unmittelbar fallen (die Wandkette steht nicht im Register; Z1/S2 bleiben). Der Test kann nur die Zahl der
  Restannahmen der Kette senken. OP1 bleibt offen (η nicht gebaut, H543).
