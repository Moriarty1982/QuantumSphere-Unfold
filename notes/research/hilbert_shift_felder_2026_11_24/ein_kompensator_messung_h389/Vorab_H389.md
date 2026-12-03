# H389 · Ist der Kompensator ein einziges Objekt, das sich erst beim Messen als J_B oder als L8⁻¹R8 zeigt? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc nach H388: „prüfe erst ob das wirklich verschiedene Sachen sind? Es könnte der gleiche
Kompensator sein, der sich nur unterscheidet in dem Moment, wo man misst.“ Hypothese, Kriterium und Urteil: starkes Modell. Rechnung und Gegenprobe:
kleines Modell.

## Ausgangslage (H388)
Im Bestand trennen sich zwei Gruppen von Kompensator-Stellen: Frame-Tausch J_B = L8·C (antilinear, auf 𝕊 8 gegen 8, auf dem Kern σ_x) und
Kern-Projektion J_L = L8⁻¹R8 (linear, auf 𝕊 2 gegen 14, auf dem Kern die Identität). 𝓗_C der Feldwirkung hängt nur an einem abstrakten J² = 1.

## Hypothese (Marcs Lesart, präzisiert)
Es gibt nur einen Kompensator. J_B und J_L sind zwei Ablesungen desselben Objekts; sie unterscheiden sich nur durch den Messschritt des Bestands
(Ablese-Zeitumkehr C, Tachyon-Abbildung i = L8, Port-Projektor ½(1 + T), Kern-Projektor, Ablesung im 45°-Zustand). Konkret:
- **M1 (Faktor):** Das Produkt X = J_B·J_L ist selbst eine Mess- oder Ableseoperation des Bestands, also J_B = X·J_L („J_L, dann messen“).
- **M2 (gleich am Messpunkt):** Auf allen Zuständen, die der Bestand tatsächlich abliest, geben beide Kompensatoren dasselbe Ergebnis
  (Wirkung C ψ und Gewicht ⟨ψ, C ψ⟩); sie unterscheiden sich nur außerhalb der abgelesenen Zustände.
- **M3 (Kompression):** Für einen Projektor P des Bestands (Messung) gilt P·C_B·P = P·C_L·P.

## Nicht blind, vorab festgehalten
- J_B und J_L sind nicht durch eine invertierbare (unitäre oder antiunitäre) Frame-Abbildung ineinander überführbar und nicht durch einen stetigen Weg
  von Involutionen verbunden: die Eigenwertzahlen (8/8 gegen 2/14) und linear/antilinear sind Invarianten. Wenn es „derselbe“ Kompensator ist, dann nur
  über einen **nicht umkehrbaren** Schritt, also eine Messung. Das passt zu Marcs Lesart und ist der Grund, warum M1–M3 Messschritte prüfen.
- Auf dem Kern ist der J_B-feste Strahl der 45°-Zustand (1, 1)/√2; dort ist J_L ebenfalls +1. Am Koide-Punkt stimmen beide also mindestens im
  Eigenwert überein. Die Rechnung prüft, ob das darüber hinaus gilt (Gewichte, Nachbarzustände, andere Ableseorte).

## Vorwissen geprüft
H388 (`kompensator_j_lesart_h388/`, Katalog k616, Gruppen und Kennzeichen); H387 (Kanaltabelle: J_B-Kanal Minimum 45°, J_L flach); H386 (A1: r63-J = L8·K
gegen J_B = L8·C; J_B G J_B⁻¹ = −G); H380 (`kern_hc_halb_h380/`: Kern 45° ⇔ fair unter Zeitumkehr); H297/r83 (Achse E/B ist Konvention, Port ½(1 + T));
r16.1 (T und J_B gleiche Eigenstrahlen bis auf Phase); r51/r81 (Tachyon-Abbildung z ↦ iz und Zeitumkehr z ↦ z̄ nicht verwechseln); r79.1(c).

## Test
- **A (nicht blind):** Invarianten bestätigen: Eigenwertzahlen, linear/antilinear; keine invertierbare Abbildung U mit U J_L U⁻¹ = J_B.
- **B1 (blind):** [J_B, J_L], X = J_B·J_L: Involution? linear/antilinear? Eigenwertzahlen? Gleich einer Bestandsoperation (C, T, L8, R8, L8·R8, G-Funktion,
  Tachyon-Abbildung)? Welche Gruppe erzeugen J_B und J_L (Klein-Gruppe, Dieder)?
- **B2 (blind):** Liste der Ablesezustände des Bestands: Kern-45°-Zustand (Koide), Kern-Eigenzustände von G, Kern-Basiszustände 0°/90°, Frame-Zustände
  R, M, T, P auf dem Doublet (soweit J_L dort definiert, sonst ausweisen), reelle Zustände (T-fest), zufällige Zustände auf 𝕊 als Kontrolle. Je Zustand:
  ‖C_B ψ − C_L ψ‖ und ⟨ψ, C_B ψ⟩ − ⟨ψ, C_L ψ⟩.
- **B3 (blind):** Für die Projektoren P ∈ {Kern-Projektor, Port ½(1 ± T), C_B, C_L, Projektor auf den 45°-Strahl, HC-Projektor ½(1 + j)}: P C_B P = P C_L P?
- **C:** Folge für 𝓗_C und H387: Wenn beide am Messpunkt gleich sind, worin unterscheiden sich die induzierten Quartiken (Wert, Steigung, Krümmung am
  45°-Punkt)? Welche Frage bleibt dann für die Feldwirkung („wirkt 𝓗_C vor oder nach dem Messschritt“)?

## Kriterium
- **trägt:** Ein Messschritt des Bestands verbindet beide (M1 mit X als Bestandsoperation, oder M3 mit einem Bestandsprojektor), und auf allen
  Ablesezuständen des Bestands (B2, ohne Zufallskontrollen) stimmen Wirkung und Gewicht überein. Dann sind es zwei Ablesungen eines Kompensators; die
  Weggabel wird zu „vor oder nach der Messung“.
- **trägt teilweise:** Übereinstimmung nur an einem Teil der Ablesezustände (z. B. nur am 45°-Punkt), oder die Verbindung gelingt nur über eine
  Operation, die nicht im Bestand steht.
- **widerlegt:** Kein Messschritt des Bestands verbindet sie (X keine Bestandsoperation, keine Kompression gleich) und sie unterscheiden sich schon an
  Ablesezuständen des Bestands.

## Seed-Liste
Könnte Z2 senken: Wenn beide Ablesungen eines Objekts sind und die Feldwirkung eindeutig vor oder nach der Messung steht, entfällt die Wörterbuch-Wahl.
Sonst Zahl gleich.

## Werkzeuge
Python `k617_test_h389.py` → `k617_out.txt` (Konstruktion wie `../kompensator_j_lesart_h388/k616_test_h388.py`); Wolfram-Gegenprobe exakt
`k617b_gegenprobe.wl` → `k617b_out.txt`.
