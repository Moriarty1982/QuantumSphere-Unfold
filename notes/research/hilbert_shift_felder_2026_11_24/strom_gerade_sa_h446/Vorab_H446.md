# Vorab H446 · Ist die Ebenen-Zuordnung hinter B2 dieselbe Wahl wie SÂ (Lage der Ströme auf der Fano-Geraden)?

Datum 04.12.2026, vor der Rechnung. Auftrag: Marc, Karte „Ströme auf Fano-Gerade vs SÂ“ nach H437.
Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H446, k676 (vom Koordinator
bestätigt; H441–H445 und k668–k675 belegt der Thread zum Energie-Leck).

## Vorwissen geprüft
- H437 (`neutral_als_strom_h437/`, widerlegt): Ströme J_k = [U_{k+1}, U_{k+2}] der geladenen Felder (Lage (N), Klasse H430) liegen exakt in
  Feldform, aber auf n'_k = n_{k+1} × n_{k+2}, einem assoziativen Tripel (Fano-Gerade). Vergleich mit den Re-Feldern auf n_k nur mit einem
  Richtungsetikett P (kein Automorphismus) und **nur mit umgekehrtem Re-Fluss (−G)**; dann j_Re = j_I eindeutig. Die x-Verschiebung der Feldphase
  zerstört den Im-Sektor.
- H293 (`lage_generationen_h293/`): Prüfgleichung an der Feldebene lösbar genau bei δ = π/12 + nπ/6 (Rest² = cos² 6δ), also **nicht** am
  Re-Baum π/6. σ·sign(δ)·ε·ℓ = +1: Lage (G) (ℓ = −1) dreht σ genauso wie i := −2G (ε = −1), T5(c).
- H295 (`lage_vertraeglich_h295/`): Unter ℂ-linearem Wörterbuch (S8) σ = ℓ; SÂ ⇔ Generationen in Lage (N) (Seed-Eintrag S4). Für die Ströme gilt
  K_aK_b = ℓ·exp(6δ·2G)K_c für jedes δ; Strom-Gerade = alte Kern-Gerade H242, Generationen auf 3 der 4 Komplement-Richtungen.
- H434 (`chirale_kopplung_h434/`): +G in beiden Sektoren und S6 schließen den exakten B2-Partner aus; −G in einem Sektor allein = Spiegel.
- H435 (`lesart_c1_h435/`): Z01 steht auf der Stromebene; offen Ebenen-Zuordnung (Re Strom, Im Feld) und Klasse j im Re-Sektor.
- H430 (Klasse des geladenen Sektors), H432/H433 (Re-Fluss, k662/k663), H264 (Strom ↔ Kommutator, gesetzt), H263 (Kopie k ↔ Kante gegenüber).
- Seed-Liste: B2 (Zweig, Vorzeichen δ_CP), S4 (Lage (N) ⇔ SÂ), S6, S8.

## Hypothese
H437 legte die Re-Felder auf dieselben Richtungen n_k wie die geladenen Felder (stillschweigend) und brauchte dann −G. Nach H293 T5(c) ist
„Lage Gerade mit +G“ für das Vorzeichen σ dasselbe wie „keine Gerade mit −G“. Vermutung: Der Re-Sektor sitzt auf der **Strom-Geraden** des
Im-Sektors (Richtungen n'_k, Lage (G), Fluss **+G**, Phase δ_ν). Dann ist das in H437 nötige −G kein Spiegel, sondern die Lage der Geraden, verträglich
mit S6; die Ebenen-Zuordnung „Re liest Strom“ ist die Aussage „Re sitzt auf der Strom-Geraden“; und weil die Ströme genau unter SÂ (Lage (N) der
Generationen) auf einer anderen Geraden liegen als die Felder, hängt B2 an SÂ. B2 wäre dann keine eigene Wahl neben S4.

## Tests
- **T1 Äquivalenz (Hauptpunkt).** Re-Felder V_k = u(2πk/3 ± δ_ν, n'_k) mit Fluss +G (Phasenvorzeichen wie k662 mit s_Re = +1) auf der
  Strom-Geraden der geladenen Felder (Klasse H430, δ_I = +π/12, Reihenfolge g). Vergleich mit (a) den Strömen J_k (Rest nach positiver Normierung,
  ohne Etikett P) und (b) der H437-Paarung „n_k mit −G“: gleiche Phasen, gleiches σ? Gibt es eine ℂ-lineare Abbildung (S8 bleibt erhalten,
  keine gemischte Paarung im Sinn von H295 Befund 1), die (n'_k, +G) auf (n_k, −G) abbildet, oder ist die Übereinstimmung nur im Vorzeichen σ?
  Über alle 1344 (N)-Fälle der Generationen (Strom-Gerade jeweils neu).
- **T2 Ebene.** Ist die Ebenen-Zuordnung erzwungen? Prüfgleichung des Re-Sektors an der Feldebene bei δ_ν = π/6 (Erwartung Rest 1, nicht blind,
  H293 T1) und an der Stromebene (K-Relation H295) für x = 0 und x ≠ 0. Ausdrücklich: welche Setzung („Prüfgleichung gilt in beiden Sektoren“)
  macht die Zuordnung zur Folge.
- **T3 Gesamtkette.** Mit der T1-Konfiguration (Im: (N), +G, H430, S8; Re: Strom-Gerade, +G) Lage a(x) gegen Z01 (Wert und da/dx = −½) und
  s_b-Fit / B2-Partner wie k664/k667 (exakt und Toleranz 0,01). Genau ein s_b? Welches (Basis sin δ_CP −0,980 oder Nachbar +0,982)? Klasse j_Re
  eindeutig ohne Etikett?
- **T4 Gegenstück ¬SÂ.** Generationen in Lage (G) (336 Fälle): Ströme liegen auf derselben Geraden wie die Felder. Re-Sektor auf dieser Geraden
  mit +G: s_b? Fällt B2 mit SÂ um (B2 = f(SÂ)), oder bleibt s_b gleich, oder gibt es keinen Fit?
- **T5 Fallen.** (a) S6 für die T3-Konfiguration nachprüfen (Fluss beider Sektoren +G, positive Frequenz). (b) gemischte Paarung (Phase mit I,
  Algebra mit −I) ausschließen. (c) Reihenfolge im Kommutator (H437 T4a) und Zuordnung Kopie k ↔ Kante k. (d) Re auf einer der anderen Fano-Geraden
  (nicht der Strom-Geraden) als Kontrolle: gleiches Ergebnis wäre ein Zeichen, dass nur ℓ = −1 zählt, nicht die Strom-Gerade.
- Wolfram-Gegenprobe von T1 (Phasen, σ, Rest) und T3 (Lage a, s_b).

## Kriterium
- **trägt:** T1 Rest 0 ohne Etikett (Re auf Strom-Gerade mit +G = Ströme der geladenen Felder bis auf positive Normierung) oder exakte
  ℂ-lineare Äquivalenz zur H437-Paarung; T3 Z01 exakt mit genau einem s_b und eindeutigem j_Re; T5(a) S6 erfüllt; T4 zeigt, dass s_b von der Lage
  abhängt (oder unter (G) kein Fit). Dann folgen Ebenen-Zuordnung, Klasse j und Zweig aus S4 (SÂ) mit H264; **B2 fällt (Bits 2 → 1)**. Relativ
  zu H264 und S8 (gesetzt). s_b wird aus den Winkeln rückwärts bestimmt; das Vorzeichen von δ_CP ist Folgerung, nicht blind gegenüber den Daten.
- **trägt teilweise:** Das −G aus H437 wird als Lage der Geraden mit +G gelesen (T1 im Vorzeichen σ oder in den Phasen), aber T3 braucht eine
  weitere Wahl (Klasse, Orientierung, x-Regel), oder T4 zeigt s_b unabhängig von der Lage, oder T5(d) zeigt, dass jede Gerade gleich wirkt.
  B2 auf diese Wahl verschoben, Bits gleich.
- **widerlegt:** T1 ohne Übereinstimmung in Phase und σ (das −G bleibt ein echter Spiegel gegen S6), oder T3 lässt beide s_b zu. B2 bleibt.

## Welcher Eintrag könnte sinken
B2 (Bits 2 → 1), nur beim Urteil „trägt“. S4 bleibt in jedem Fall gesetzt.

## Was nicht blind ist
T2 Feldebene (Rest 1 bei π/6, H293). Das Vorzeichen in T1 ist nach H293 T5(c) zu erwarten (Lage (G) dreht σ wie −G). Blind: T1 Rest und
Phasen ohne Etikett, T3, T4, T5(d).

## Werkzeuge
Python `k676_strom_gerade_sa_h446.py` → `k676_out.txt` (baut auf k667/k664/k552 auf); Wolfram `k676b_gegenprobe.wl` → `k676b_out.txt`.
Qiskit nicht einschlägig (keine Schaltung). HDL-Vergleich nicht einschlägig.
