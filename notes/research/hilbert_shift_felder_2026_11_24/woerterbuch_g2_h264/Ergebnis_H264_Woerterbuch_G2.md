# Ergebnis H264 (k481): Kopie↔Kante-Wörterbuch aus der Produktregel der G₂-Kopien; Orientierung

**Datum:** 2026-11-29. **Vorab:** `Vorab_H264_Woerterbuch_G2.md` (Commit 879fff5). **Einstufung: Erkundung, nicht blind.**
**Befund: (a) trägt unter der Setzung „Kopie = Generation“, (b) bleibt offen.** Python (k481) und Wolfram (k481b) stimmen.

## (a) Das Wörterbuch folgt aus der Produktregel
- Exakt (Python 1,8·10⁻¹⁴ über 1200 Stichproben, Wolfram exakte Null in 30 ganzzahligen Fällen):
  **[u_a(p), u_b(q)] = 2·u_c(p × q) − 2(p·q)·sin(θ_b − θ_a)·e₈**, c die dritte Kopie (a ≠ b).
- Der antisymmetrische Teil des Produkts zweier Kopien (die Kantengröße, wie j_ab antisymmetrisch in a, b) liegt also in der **dritten** Kopie, dazu ein
  Kernteil in e₈. Mit „Kopie k = Ort k“ ist das genau „Kopie k ↔ Kante gegenüber Ort k“ aus H263. Das gilt für beide Zuordnungen Generation → Kopie
  (direkt und Halbwinkel aus H247), weil „die dritte“ unter k ↦ −k die dritte bleibt.
- **Relative Vorzeichen hergeleitet:** j_ab = −j_ba und [u_a, u_b] = −[u_b, u_a]. Die Zuordnung j_ab ↔ [u_a, u_b] ist daher für alle drei Kanten dieselbe
  Regel, und der Kopien-Koeffizient ist für jedes geordnete Paar +2. In der Konvention j_ab (a < b) gibt das die gleichförmigen Vorzeichen (+,+,+), also
  genau die umlauffreie Klasse aus H263 und damit Z01 (−30° − x/2). Was in H263 noch über die Umlauffreiheit gewählt wurde, folgt jetzt aus der Algebra.
- Der symmetrische Teil −(p·q) (cos + sin·e₈) landet im Kern span{1, e₈}: Massen-artige Größen im Kern, Ströme in den Kopien.

## (b) Orientierung: bleibt offen
- Vertauschen der Multiplikationsrichtung (L ↔ R, u_a u_b ↔ u_b u_a) kehrt alle drei Kopien-Ströme um. **Das Vorzeichenbit ist genau die Wahl
  j_ab ↔ +[u_a, u_b] oder −[u_a, u_b].**
- Um sie festzulegen, braucht man eine Abbildung zwischen der Flavor-Einheit i (in j_ab = i(E_ab − E_ba)) und ±e₈ des Kerns. Die gibt es im Modell nicht.
  Die Rechnung legt das Bit daher nicht fest. H251/H255/H259 zeigen weiter: Die Daten laufen im Gegensinn zur L(e₈)-Kernphase.
- **Nachträglich, nur beobachtet:** Das Muster des e₈-Kernteils über die Kanten (01, 12, 02) hängt von der Zuordnung Generation → Kopie ab: direkt (+,+,−),
  Halbwinkel (−,−,+), bei Ordnung „links“. Der Kopien-Anteil hängt nicht davon ab. Ob daraus mit i ↔ e₈ ein Prinzip wird, ist ungeprüft.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:** Kommutator-Formel; Kante → dritte Kopie; gleichförmige relative Vorzeichen; unabhängig von der Halbwinkel-Zuordnung.
- **Gesetzt:** „Kopie k = Generation (Ort) k“ (H242/H247, ungezeigt); Identifikation „Kantenstrom j_ab ↔ Kommutator [u_a, u_b]“ (bis aufs Vorzeichen).
- **Offen (für Fable):** (1) warum Kopien Generationen sind; (2) die Abbildung Flavor-i ↔ ±e₈, die das Vorzeichenbit (L/R) festlegt.
- **Nicht blind:** Alles folgt analytisch aus H241; deshalb als Erkundung geführt.

## Werkzeuge und Grenzen
Python (eigene Cayley-Dickson-Sedenionen), Wolfram exakt mit eigener Implementierung. Qiskit und HDL nicht einschlägig. Grenze: Die Identifikation der
Kantenströme mit Kommutatoren ist eine Lesart; ihre Herleitung aus der Feldgleichung fehlt.
