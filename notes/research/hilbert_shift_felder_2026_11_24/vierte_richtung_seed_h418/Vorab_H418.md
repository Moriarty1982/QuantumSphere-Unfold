# H418 · Trägt die vierte Richtung keine Teilchen, sondern den Seed? Vorab

04.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, 04.12.2026: „sagtest du nicht, unsere konfiguration würde quasi eine 4.
generation teilchen zulassen aber die symetrie würde brechen? … mal angenommen und dieser 4. generation würden keine teilchen stecken
sondern die seed für die drei anderen konfigurationen?“ Anschluss an H417 (Landschaft der diskreten Seeds) und H295 (vierte Richtung).
Hypothese, Kriterium und Urteil schreibt das starke Modell; Rechnung und Gegenprobe macht das kleine Modell. Nummern H418, k648 (vom
Koordinator zugeteilt; H416/k644 und H417/k647 vergeben).

## Ausgangslage
- **H293/H295:** Die drei Generationsfelder U_k = u(2πk/3 − δ, n_k) stehen in Lage (N) auf drei Richtungen, die keine Fano-Gerade bilden.
  Ihre Kommutatoren (Ströme) liegen auf einer Geraden; deren Komplement hat vier Richtungen: n₀, n₁, n₂ und **n₃ = (n₀n₁)n₂**.
  Ein viertes Feld auf n₃ stellt für keine Phase α₃ so(4) dar (Rest² = 17/18, unabhängig von α₃). Mit **gleichen** Phasen an allen vier
  ginge es (α = π/12 + nπ/6); der Kopien-Abstand 2π/3 verhindert die vierte Generation. In Lage (G) (Quaternion-Tripel) gilt σ = −1.
  σ = ℓ (SÂ ⇔ Lage „keine Gerade“, S4).
- **H298:** Lage (N) ⇔ Einzel-Paritäten ⇔ kein ungerades Kernwort ⇔ Summenfeld·Summenstrom = 0; der Bestand wählt nicht.
- **H417:** acht offene diskrete Wahlen, 85 verschiedene Welten, 4 im Datenfenster (unsere; Kante +1; Ebene aus mit (D6, D7) = (+,+)
  bzw. (−,−)). Von den acht Achsen ist im Oktonion-Bild nur D7 = Lage (s = SÂ) direkt dargestellt; die Versatzvorzeichen (D3, D4) sind
  Vorzeichen der Phase δ.

## Vorab-Analyse (auf Papier, nicht blind)
- In (N) ist n₃ = (n₀n₁)n₂ eine imaginäre Einheit senkrecht zu allen sechs übrigen (der Assoziator [n₀, n₁, n₂] ≠ 0).
  In (G) ist (n₀n₁)n₂ = ±1 reell: Es **gibt keine vierte Richtung**, sie fällt in den Kern. Die Lage-Wahl S4 ist also gleichbedeutend mit
  „die vierte Richtung existiert“. Das ist vermutlich H298 in neuer Gestalt (Umbenennung).
- n₃ ist durch die drei Generationen bestimmt (bis aufs Vorzeichen, das an der Reihenfolge hängt). Frei ist an ihr nur, was die drei nicht
  festlegen: ein Vorzeichen und die Phase α₃ eines Feldes auf n₃.
- L(n₃) bzw. R(n₃) schickt die drei Komplement-Richtungen n₀, n₁, n₂ auf die drei Richtungen der Strom-Geraden: Sie könnten Lage (N)
  in Lage (G) überführen, also das Bit S4 umlegen. Ob dabei die Phasen erhalten bleiben und σ das Vorzeichen wechselt, ist vor der Rechnung
  offen.

## Hypothese
Die vierte Richtung n₃ ist der Träger der diskreten Seed-Wahl: (a) Operationen, die nur aus n₃ gebaut sind, wirken auf den Feldern der
drei Generationen als reine Bit-Wechsel der Landschaft aus H417 (sie ändern ein Bit und lassen die übrigen Größen gleich), und (b) eine
datenfreie Eigenschaft der leeren vierten Richtung, die schon im Bestand steht, legt dabei unsere Seite fest.

## Tests (vor der Rechnung festgelegt)
Rahmen: Wandprodukt und Felder wie k512 (`lage_vertraeglich_h295/k512_test_h295.py`, Funktionen u, mul, com, resid, loes, fields, cases);
alle 1344 (N)- und 336 (G)-Fälle, δ = π/12 und δ = π/12 − φ.
- **T1 Bestimmtheit:** w = (n₀n₁)n₂ für alle Fälle: in (N) imaginär, Einheit, senkrecht zu n₀, n₁, n₂ und zur Strom-Geraden? in (G) = ±1?
  Vorzeichen von w gegen Reihenfolge und Vorzeichen der n_k.
- **T2 Wirkung:** Operationen O aus n₃ (bei (G) mit w = ±1 entsprechend aus der fehlenden Richtung, falls definierbar):
  L(n₃), R(n₃), Spiegelung r_{n₃} (x ↦ x − 2⟨x, n₃⟩n₃ auf Im 𝕆, auf beide Hälften von 𝕊 angewandt), Vorzeichenwechsel n₃ ↦ −n₃
  (als Wechsel der Reihenfolge), und das Hinzufügen eines Feldes ε·u(α₃, n₃) mit α₃ ∈ {0, π/12, π/6, π/4, …}.
  Gemessen: Lage der Bilder (Gerade / keine Gerade / gemischt), lösende σ (loes), Brannen-Phase der Bilder (δ, −δ oder anders), ob die drei
  Bilder wieder Felder der Form u(θ, n) sind.
  **Reiner Bit-Wechsel** heißt: Bilder sind wieder drei Generationsfelder u(2πk/3 − δ′, n′_k), genau ein Bit (σ bzw. Vorzeichen von δ)
  wechselt, |δ′| = |δ|.
- **T3 Auswahl ohne Daten:** Kandidaten für „leere vierte Richtung legt unsere Seite fest“:
  (i) „n₃ existiert als Richtung“ (Assoziator ≠ 0) ⇒ (N); (ii) „ein Feld auf n₃ entkoppelt“ (so(4)-Rest unabhängig von α₃, also die
  Richtung trägt nichts) ⇒ welche Lage?; (iii) „Bild unter O ist wieder lösbar mit λ > 0“ ⇒ welche Seite?
  Für (i) wird vor dem Urteil geprüft, ob „Assoziator ≠ 0“ im Bestand unabhängig von S4 gefordert ist (Suche nach Assoziator-Forderungen
  in den Runden r76–r86, v5-r01 ff.). Ist er es nicht, ist (i) eine Umbenennung von S4.
- **T4 Bericht (nicht urteilsrelevant):** Zahl der diskreten Zustände der vierten Richtung (Vorzeichen, L/R, Lage) gegen die 4 Klassen im
  Datenfenster aus H417; welche der acht H417-Achsen im Oktonion-Bild überhaupt darstellbar sind.

## Urteil (vor der Rechnung festgelegt)
- **trägt:** Mindestens eine Operation aus n₃ ist ein reiner Bit-Wechsel (T2), **und** ein Kandidat aus T3, der unabhängig von S4 im
  Bestand steht, legt unsere Seite fest. Dann fällt der betroffene Eintrag (S4, oder die Vorzeichen in S3/S11) aus der Seed-Liste.
- **trägt teilweise:** Mindestens ein reiner Bit-Wechsel aus n₃ (T2), aber die Auswahl gelingt nur mit einer Umbenennung (etwa (i) ohne
  unabhängige Forderung). Dann trägt die vierte Richtung den Seed als **Etikett**: Zahl gleich, die Wahl hat einen Ort.
- **widerlegt:** Keine Operation aus n₃ ist ein reiner Bit-Wechsel (sie mischen die Generationen, ändern |δ| oder führen aus den Feldern
  hinaus).

## Welcher Eintrag könnte sinken
S4 (Lage ⇔ SÂ); bei T2 mit δ ↦ −δ auch die Vorzeichen in S3/S11 (D3, D4) bzw. B2.

## Vorab-Erwartung
„trägt teilweise“: L(n₃) legt die Lage um, (i) ist H298 in neuer Gestalt. Erwartung, keine Rechnung.

## Vorwissen geprüft
- H295 (`lage_vertraeglich_h295/`, k512): vierte Richtung, Rest² 17/18, gleiche Phasen bei π/12 + nπ/6.
- H293 (`lage_generationen_h293/`, k510): σ = +1 (N), −1 (G).
- H298, H299, H300 (`lage_grund_h298/`, `bilder_zusammen_h300/`): Paritäten, kein Grund für die Lage, Bahn U_k = τ^k U₀; Strang
  „Grund für die Lage“ von Marc angehalten (r84). H418 nimmt ihn nur über Marcs neue Idee wieder auf.
- H277 Teil C, H287: Sedenion-Nullteiler, Assoziator als Leck; H291: Messbarkeit hängt an „nicht auf einer Geraden“.
- H417 (`seed_landschaft_h417/`, k647): Landschaft, 4 Klassen im Fenster.

## Werkzeuge
Python `k648_vierte_richtung_h418.py` → `k648_out.txt`; Gegenprobe Wolfram `k648b_gegenprobe.wl` → `k648b_out.txt` (exakt für T1 und für
L(n₃) an einem (N)- und einem (G)-Fall). Qiskit ungeeignet (keine Schaltung).
