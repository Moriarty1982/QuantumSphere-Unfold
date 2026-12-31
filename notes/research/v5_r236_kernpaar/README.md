# v5-r236: H722 — Möbiusband-Holonomie unter Θ diskret festgelegt; Kernpaar-Phase bleibt verteilungsabhängig

Runde v5-r236 des Quantum Sphaera Companion (31.12.2026). Test H722 (k997/k997b), Autor „ja“ (auf den Vorschlag Kernpaar-Phase/Möbiusband-Holonomie).
Vorab-Notiz vor der Rechnung committet und gepusht (07e6d0c4); keine Kriteriumsänderung, kein Nachtrag nötig.

## Befund

**H722a trägt (diskrete Festlegung), H722b ohne Befund (Erkundung).** An der natürlichen Verbindung des Hopf-Bündels (Chern 1, Gesamtfluss 2π):

- **H722a trägt — mit dokumentierter Korrektur der Vorab-Konvention:** die Antipodenabbildung bildet den Möbiusband-Erzeuger (Äquator) durch **Verschiebung** ab (−γ(t) = γ(t+π), orientierungserhaltend auf dem Kreis; die Vorab-Konvention 1 „Orientierungsumkehr“ erweist sich an der Parametrisierung als nicht zutreffend — die Umkehr betrifft die Flächenorientierung von S², nicht die Kurvenorientierung). Mit der Antilinearität (h ↦ conj(h)) lautet die Θ-Symmetriebedingung **conj(h) = h → h ∈ {+1, −1} diskret**; die Bündelbedingung (Chern 1, Fluss π durch die Halbkugel) wählt **h = −1 = exp(iπ)**, Phase π mod 2π. Unter der verworfenen Umkehr-Konvention wäre die Bedingung h = conj(h)⁻¹ ↔ |h|² = 1 für alle h ∈ U(1) erfüllbar gewesen — keine Festlegung; beide Konventionen sind im Rechenlog ausgewiesen. Der neue Gehalt ist die diskretisierende Wirkung der Θ-Bedingung (ohne sie ist die Holonomie jede Phase); der Phasenwert π selbst ist die bekannte Äquator-Holonomie, keine neue Zahl.
- **H722b ohne Befund (registrierte Erkundung):** bei Ω = γ_M liefert die konstante Dichte Phase 0,11876648, eine zum Kern konzentrierte (weiterhin Θ-symmetrische) Dichte 0,235288 — Differenz 0,117. Die Phase der Kernpaar-Konfiguration hängt an der **freien symmetrischen Verteilung**, nicht an Ω allein; aus Θ folgt keine Ω-Bedingung, die H721-Entartung wird von dieser Seite nicht gebrochen.

## Kontrollen

- **r28-Stichprobe reproduziert:** Bargmann-Phase des Antipodendreiecks = Negative der Dreiecksphase, exakt (0,0) über 300 Zufallsdreiecke (Van-Oosterom-Strackee); unabhängige Gegenprobe mit L'Huilier (100 Dreiecke): max. 1,1·10⁻⁵⁰.
- **Entwicklungslauf offengelegt:** erster Raumwinkel-Versuch mit Betrags-Tripelprodukt verlor die Orientierungsinformation (Kontrolle schlug mit Differenz π fehl); korrigiert auf vorzeichenbehaftetes Tripelprodukt, danach exakt. Kein Vorab-Kriterium geändert.
- **Flusssymmetrie F(−n) = F(n):** max. 1,1·10⁻⁵⁰ über 100 Winkel.
- **Holonomie am Äquator = −1:** in beiden Eichungen (A = (1−cos θ)/2 dφ und A′ = −(1+cos θ)/2 dφ, eichunabhängig) und segmentweise als Produkt über 720 Segmente (4,1·10⁻⁴⁹); Θ-Bild segmentweise konjugiert, Symmetriebedingung conj(h) = h erfüllt (7,9·10⁻⁵¹).
- **Gegenprobe k997b:** L'Huilier statt Van-Oosterom-Strackee, andere Eichung, segmentweise Holonomie; vergleich997.json alle Checks OK.
- **Frame:** kein Frame-Wechsel gerechnet (Wahl Frame M); Matrix-Zeile „Bargmann-/Berry-Phase der Kern-Konfiguration“ (Status offen) seit H721 vorhanden.

## Lesart

Die von r28 benannte offene Größe ist teilweise bearbeitet: die Möbiusband-Holonomie unter Θ ist diskret festgelegt (h ∈ {±1}, Bündel wählt −1) — ein topologischer Anker, der bisher fehlte; die Kernpaar-Phase bleibt verteilungsabhängig. Für die Angriffsfläche von #10/#131: der topologische Anker existiert in der Holonomie (diskret), liefert aber keine Ω-Auswahl; die H721-Entartung Ω ↔ λ bleibt ungebrochen. Brechen würde sie eine zusätzliche physikalische Bedingung an die Verteilung (nicht an die Symmetrie). Die Vorab-Konvention-Korrektur ist dokumentiert; das Vorab-Kriterium ist über den zweiten Ast erfüllt („die Rechnung identifiziert die physikalisch richtige Konvention eindeutig und diese legt diskret fest“).

## Ordner

- `notes/research/op1_kernpaar_h722/`: Vorab (07e6d0c4), Ergebnis (Blindheits-Kopf: partial), k997/k997b, k997_out.txt, k997_daten.json, k997b_out.txt, vergleich997.json.
- `rounds/v5_r236_round.tex`: die Tex-Runde (Label `sec:v5-r236-kernpaar`).
- QAM-Receipt für H722: **nachgereicht am 31.12.2026** (Status continue; QAM-Akte, MML-Anfrage und Quittung unter `../op1_kernpaar_h722/qam/`; compare-Spec `vergleich997_qam.json` im Testordner, 3 Vergleiche, alle agree).

## Guard

Seed-Liste 6/1/8 unverändert; Register v5.16.0 unverändert (Audit liest nur); OP1–OP5, C5, C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt; H102 bleibt eingefroren; CT-002 bleibt placeholder; Borsuk–Ulam-Verallgemeinerung weiter ungeprüftes Vorwissen; nichts veröffentlicht; keine neue Λ-Rechnung (OP5-Sperre).

Nächste freie Nummern: H723, k998, v5-r237.
