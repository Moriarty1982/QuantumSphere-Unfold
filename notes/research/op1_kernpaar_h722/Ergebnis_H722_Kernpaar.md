---
test: H722
blind: partial
not_blind: [Konventionen der Θ-Wirkung vor der Rechnung festgelegt (Vorab-Notiz 07e6d0c4); Vorab-Konvention 1 (Orientierungsumkehr des Erzeugers) an der expliziten Parametrisierung korrigiert; H722b als registrierte Erkundung ohne Bestandsformel geführt]
---
# Ergebnis H722: Möbiusband-Holonomie unter Θ ist diskret festgelegt (h ∈ {+1, −1}, Bündel wählt h = −1); die Kernpaar-Phase hängt weiter an der freien Verteilung (kein Ω-Befund)

**31.12.2026. Vorab-Notiz `Vorab_H722_Kernpaar.md` (Commit 07e6d0c4, vor der Rechnung; keine Kriteriumsänderung). Skript `k997_kernpaar.py` (`k997_out.txt`, `k997_daten.json`); Gegenprobe `k997b_gegenprobe.py` (`k997b_out.txt`, `vergleich997.json`, alle Checks OK). Status: H722a trägt (diskrete Festlegung h ∈ {+1, −1}, Bündelbedingung wählt h = −1 = exp(iπ)); H722b ohne Befund (Phase hängt an der freien Verteilung, nicht an Ω allein).**

**Urteil: trägt teilweise** — H722a trägt (diskrete Festlegung h ∈ {+1, −1}, Bündelbedingung wählt h = −1); H722b ohne Befund (kein Ω-Befund aus Θ allein).

## Kontrollen

- **(i) r28-Stichprobe reproduziert:** Bargmann-Phase des Antipodendreiecks = Negative der Dreiecksphase, exakt (0,0) über 300 Zufallsdreiecke mit Van-Oosterom-Strackee; unabhängige Gegenprobe mit L'Huilier (100 Dreiecke): max. 1,1·10⁻⁵⁰. **Entwicklungslauf offengelegt:** der erste Implementierungsversuch nutzte den Betrag des Tripelprodukts und verlor damit die Orientierungsinformation (Kontrolle schlug mit Differenz π fehl); korrigiert auf das vorzeichenbehaftete Tripelprodukt, danach exakt. Kein Vorab-Kriterium geändert.
- **(ii) Flusssymmetrie:** Fluss durch Kappe um n equals Fluss durch Kappe um −n (gleicher Öffnungswinkel), max. 1,1·10⁻⁵⁰ über 100 Winkel.
- **(iii) Holonomie am Äquator = −1:** in monopole harmonic gauge (A = (1−cos θ)/2 dφ) und in der anderen Eichung (A′ = −(1+cos θ)/2 dφ) jeweils |h − (−1)| ≤ 10⁻⁵¹ — eichunabhängig; segmentweise als Produkt über 720 Segmente bestätigt (4,1·10⁻⁴⁹).
- **Frame:** kein Frame-Wechsel gerechnet (Wahl Frame M aus der Vorab-Notiz); Matrix-Zeile „Bargmann-/Berry-Phase der Kern-Konfiguration“ (Status offen) seit H721 vorhanden. Die Übersetzung ändert das Urteil nicht (not applicable).

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H722a: Θ-Wirkung auf den Möbiusband-Erzeuger (Äquator) | Antipode auf dem Äquator = Verschiebung t ↦ t+π (orientierungserhaltend, 1D); mit Antilinearität (h ↦ conj(h)) lautet die Symmetriebedingung conj(h) = h → **h ∈ {+1, −1} diskret**; Bündelbedingung (Chern 1, Fluss π durch die Halbkugel) wählt **h = −1 = exp(iπ)** | diskrete Festlegung durch die hergeleitete (physikalisch richtige) Konvention | **trägt** — mit dokumentierter Korrektur der Vorab-Konvention 1 (Orientierungsumkehr des Erzeugers erweist sich an der Parametrisierung als nicht zutreffend; unter jener Konvention folgte keine Festlegung, |h|² = 1 allein) |
| H722b: Kernpaar-Phase vs Ω (Erkundung) | bei Ω = γ_M: Phase bei konstanter Dichte 0,11876648 vs. bei zum Kern konzentrierter (weiterhin Θ-symmetrischer) Dichte 0,235288 — Differenz 0,117 | Ω-Bedingung aus Θ allein? | **ohne Befund** — die Phase hängt an der freien symmetrischen Verteilung, nicht an Ω allein; aus Θ folgt keine Ω-Bedingung |

## Warum es trägt / warum es scheitert

**H722a trägt mit einer Korrektur der eigenen Vorab-Annahme.** Die vorab festgelegte Konvention 1 (Antipodenabbildung kehrt die Orientierung des Erzeugers um) erweist sich an der expliziten Parametrisierung γ(t) = (cos t, sin t, 0) als nicht zutreffend für den Äquator: −γ(t) = γ(t+π) ist eine Verschiebung, also orientierungserhaltend auf dem Kreis (die Orientierungsumkehr der Antipodenabbildung betrifft die Flächenorientierung von S², nicht die Kurvenorientierung). Mit der hergeleiteten Wirkung (Verschiebung + Antilinearität) lautet die Θ-Symmetriebedingung conj(h) = h, also h reell: **h ∈ {+1, −1}** — eine diskrete Festlegung, die ohne Θ nicht bestünde (ohne Symmetriebedingung ist die Holonomie eines Breitkreises jede Phase). Die Bündelbedingung (Chern-Zahl 1, Gesamtfluss 2π) wählt aus der diskreten Menge **h = −1 = exp(iπ)**, Phase π mod 2π. Der Phasenwert selbst ist keine neue Zahl (er ist die bekannte Äquator-Holonomie); der neue Gehalt ist die **diskretisierende Wirkung der Θ-Bedingung** und die saubere Herleitung ihrer Vorzeichen. Unter der verworfenen Alternativkonvention (Orientierungsumkehr) wäre die Bedingung h = conj(h)⁻¹ ↔ |h|² = 1 für alle h ∈ U(1) erfüllbar gewesen — keine Festlegung; beide Konventionen sind in `k997_out.txt` ausgewiesen.

**H722b bleibt ohne Befund — mit benannter Ursache.** Die Phase der Θ-symmetrischen Kernpaar-Konfiguration (zwei flussfreie Kerne bei ±z_c, verdrängter Fluss symmetrisch verteilt) ist das Integral der Flussdichte über die umschlossene Kappe; die Dichte ist eine freie symmetrische Funktion, die Θ nicht festlegt. Zwei verschiedene symmetrische Verteilungen bei gleichem Ω liefern verschiedene Phasen (Differenz 0,117 im gerechneten Beispiel). Aus Θ allein folgt damit **keine Ω-Bedingung** — die H721-Entartung wird von dieser Seite nicht gebrochen. Was bliebe, um sie zu brechen, ist eine zusätzliche physikalische Bedingung an die Verteilung (nicht an die Symmetrie).

## Lesart

Die von r28 benannte offene Größe ist jetzt teilweise bearbeitet: die Möbiusband-Holonomie unter Θ ist diskret festgelegt (h ∈ {±1}, Bündel wählt −1), die Kernpaar-Phase bleibt verteilungsabhängig. Für die Angriffsfläche von #10/#131 heißt das: der topologische Anker, den H721 als mögliche exterior Bedingung named, existiert in der Holonomie (diskret), liefert aber keine Ω-Auswahl; die Entartung Ω ↔ λ bleibt ungebrochen. Die Vorab-Konvention-Korrektur ist dokumentiert und ändert kein Urteil rückwirkend — das Kriterium der Vorab-Notiz („trägt nur, wenn … die Rechnung die physikalisch richtige Konvention eindeutig identifiziert und diese diskret festlegt“) ist über den zweiten Ast erfüllt. Guard: Seed-Liste 6/1/8 unverändert; Register v5.16.0 unverändert; OP1–OP5, C5, C6/T2 bleiben offen; H102 eingefroren; CT-002 placeholder; Borsuk–Ulam-Verallgemeinerung weiter ungeprüftes Vorwissen; nichts veröffentlicht.

Nächste freie Nummern: H723, k998, v5-r237.
