# Vorab-Notiz H510 · Gibt der Bestand einen Grund, den Strom als festen Hintergrund zu nehmen, sodass nur „Symbol = Strom“ bleibt?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (Einzelheiten je Kriterium). Anlass: Der Autor wählte am 06.12.2026, 17:36 MEZ, nach H509
die Karte „Strom als Hintergrund (H510)“. Hypothese, Kriterien, Vorwissen und Urteil: Opus. Rechnung, Gegenprobe, Fundstellen: kleines Modell.
Skript `k741_strom_hintergrund_h510.py` (Python, numpy), Gegenprobe `k741b_gegenprobe.wl` (Wolfram). Nummern gegen main und offene PRs geprüft (keine offenen PRs;
H510/k741 nur als „nächste frei“ in `llm/Uebergabe.md`).

## Frage
H509: Die Linearisierung von g⟨J, J⟩ ist Teil 1 („Symbol = Strom“, nur S + Ũ) plus Teil 2 (2g Σ v v†, Variation des Stroms; bringt T und C). Teil 2 fällt weg, wenn
der Strom, der die Generationen a und b koppelt, nicht aus denselben Feldern stammt, die gekoppelt werden (fester Hintergrund). Gibt der Bestand eine solche Quelle?

## Kandidaten
- **(M1) Kern-Objekte als eigene Felder.** H295: Mit K₁ = Y₁₂, K₂ = Y₀₂, K₃ = Y₀₁ (Ströme als Kommutatoren, H264) gilt K_aK_b = ℓ·exp(6δ·2G)K_c; die Kern-Gerade (H242)
  ist in (N) die Gerade der Ströme. H242 hatte die Kerne den Sektoren zugeordnet. Lesart: Der Strom ist ein eigenes Feld (Kern eines Sektors), nicht aus U_a, U_b gebildet.
  Geprüft: (i) Liegt K_c in Richtung n_a × n_b beim Winkel θ_ab (bis auf Faktor)? (ii) Ist L(K_c) auf den Generationsfeldern gleich Teil 1 aus k740 (bis auf Faktor),
  also nur S + Ũ, äquivariant? (iii) Ist K_c als Feld unabhängig von den Amplituden c_a, c_b (Variation nach c̄ gibt dann keinen Teil 2)?
- **(M2) Dritte Generation als Quelle.** Gibt es eine Größe aus U_c allein (mit e₈, G, L, R, ψ, τ), die in Richtung n_a × n_b bei θ_ab zeigt? Dann koppelte die dritte Generation
  die anderen beiden, und die Variation nach c_a, c_b ließe Teil 2 weg. Abtastung aller Ein- und Zwei-Operator-Bilder von U_c aus diesem Katalog.
- **(M3) Summe über viele Zustände.** Der W1-Strom ist über 16 Zustände einer Generation summiert (H509 K4). Wenn J über N gleich gebaute Beiträge summiert ist, wie verhält
  sich ‖Teil 2‖/‖Teil 1‖ und der T/C-Anteil der Summe mit N (erwartet ∝ 1/N, nicht blind)? Unterdrückung, kein exaktes Verschwinden.
- **(M4) Fundstellen.** Nennt der Bestand eine Mittelfeld-, Kondensat- oder Hintergrundregel für Ströme, oder führt er die Kerne/Ströme als eigene Felder mit eigener
  Gleichung (H242, H295, r82 Torsion-Kondensat, H301 Kondensat, op1_op4_variationsansatz)? Wörtlich mit Datei:Zeile.

## Vorwissen geprüft
- H509 (k740): Zerlegung Teil 1 + Teil 2; J = 0 für reelle Amplituden; W1-4f-Term ohne Generationsindex (Strom über 16 Zustände einer Generation).
- H508 (k739): J_ab(θ) = −cos(θ − θ_ab)(n_a × n_b); Strom = Projektion auf U_aŪ_b.
- H295 (`lage_vertraeglich_h295`, k512): K_aK_b = ℓ·exp(6δ·2G)K_c, Kern-Gerade = Strom-Gerade (Zeilen 21–22, 38–39). H242: Kerne den Sektoren zugeordnet.
- H293: Ströme als Kommutatoren der Generationsfelder (H264).
- Fundstellen zu „Mittelfeld/Hintergrund“: `op1_op4_variationsansatz/Zwei_Zeitfelder.md`, `Winkelbindung.md`, OP5-J-Notizen (andere Fragen, zu prüfen).
- Gesamtbild: OP4, Mastermodell. Zurückgestellte Ideen: kein Auslöser.

## Aufbau
Wie k738–k740 (Sedenionen, U_k, Lagen (N), (G±), δ = π/12 und π/12 − φ, Kompression mit A ↦ iA, Zerlegung, Π zyklisch). Y_ab und K_c wie in k512.

## Hypothesen und Kriterien
- **K0 (Kontrolle, nicht blind):** k740 Teil 1 und Teil 2 reproduziert; K_aK_b = ℓ·exp(6δ·2G)K_c aus k512 reproduziert (Rest < 10⁻¹²).
- **K1 (M1, blind):** (i) Richtung und Winkel von K_c gegen n_a × n_b, θ_ab (Rest < 10⁻¹²); (ii) Kompression von L(K_c) bzw. L(u_θ(K_c-Richtung)): S, T, C, Ũ, Äquivarianz,
  Vergleich mit Teil 1 (Rest nach bestem Faktor < 10⁻¹²); (iii) Ableitung von K_c nach den Amplituden, wenn K_c aus U_a, U_b gebildet ist (dann kein Hintergrund).
- **K2 (M2, blind):** Für jeden Katalog-Operator: Überlapp des Bildes von U_c mit u(θ_ab, n_a × n_b); erfüllt bei Überlapp 1 (Rest < 10⁻¹²).
- **K3 (M3, nicht blind in der Form):** T/C-Anteil der vollen Hesse für N = 1, 2, 4, 8, 16 gleich gebaute Quellen; Exponent der Abnahme.
- **K4 (M4):** Wortlaut-Fundstellen.

## Urteil, vorab festgelegt
- **trägt:** M1 oder M2 liefert eine Quelle in Richtung n_a × n_b bei θ_ab, die nicht aus den gekoppelten Feldern gebildet ist (K1 (iii) bzw. K2), deren Kopplung genau
  Teil 1 ist, **und** K4 findet sie im Bestand als eigenes Feld oder als Hintergrundregel.
- **trägt teilweise:** M1 oder M2 gibt Richtung, Winkel und Teil 1 rechnerisch, aber der Bestand führt die Quelle nicht als eigenes Feld (K4 leer); oder nur M3 (Unterdrückung
  ∝ 1/N, kein exaktes Verschwinden).
- **widerlegt:** Weder M1 noch M2 gibt die Richtung bei θ_ab, und K4 ist leer.
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

Was nicht folgt: Lage (N) (S4), B4, Orientierung, Stärke. Das Register bleibt unverändert.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Lesart C1 und „nur Ströme“ haben keinen eigenen Eintrag; die Zahl der Einträge ändert der Test nicht.
