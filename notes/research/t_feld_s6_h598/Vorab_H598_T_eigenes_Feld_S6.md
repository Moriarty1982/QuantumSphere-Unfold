# Vorab H598 (k871): Ist T in der Zeit des Bestands (S6) ein eigenes Feld?

Stand 14.12.2026, vor der Rechnung festgeschrieben. Auftrag des Autors nach H597: „dann schau mal ob es ein feld ist“ (über den
Koordinator). Modell: Claude Opus 5.5 (Claude-Code-Cloud-Thread). Nummern H598, k871 vor dem Commit gegen `origin/main` und offene PRs geprüft.

## Gegenstand

H597 ließ offen, ob der negative Frequenzzweig von D_θ ein eigener Freiheitsgrad mit negativer Energie ist. Offen blieben die Energieform
(E₁ oder E₂) und ob das Feld komplex ist (äußeres ℂ) oder reell mit Bedingung. H598 nimmt dafür nicht ein äußeres ℂ, sondern die Struktur,
die der Bestand selbst setzt. Nach S6 (H343, H404, H410) ist die Zeitentwicklung der Fluss von c·G, G = −½L(e₈) − R(e₈). Die Einheit der
positiven Frequenz ist I = sign(c)·R(e₈), die Energie H_S = ⟨F, I·cG F⟩ = |c|·⟨F, |G| F⟩. Das Feld F ist reell (16 Komponenten). Mit I ist
es ein Feld in ℂ⁸: Ein-Teilchen-Raum E₊, 8 komplexe Dimensionen (H410).

**„Eigenes Feld“ heißt hier:** Es gibt eine I-lineare Zerlegung des Feldraums in einen M-Teil und einen T-Teil. J_B bildet den M-Teil auf den
T-Teil ab, und die Energie des Bestands hat auf dem T-Teil das entgegengesetzte Vorzeichen (Variante 1, H78). **„Dasselbe Feld“ heißt:** Das
J_B-Bild ist ein Zustand im selben ℂ⁸ mit gleicher Energie (Variante 2, H78/H79).

## Erwartung von Hand (weitgehend nicht blind)

Aus der Klein-Gruppe (k840) folgt R8 = L8·J_L. Aus {J_B, L8} = 0 (H597) und [J_B, J_L] = 0 folgt {J_B, R8} = 0. Also antikommutiert J_B mit I,
ist bezüglich I antilinear (Ladungskonjugation, wie H597 b) und antikommutiert mit G. Damit gilt J_B·(I·G)·J_B = I·G: **H_S ist J_B-gerade.**
H404 A sagt zudem, dass H_S auf ganz 𝕊 positiv definit ist (Eigenwerte |c|·3/2 und |c|·½). Ich erwarte also, dass T dasselbe Feld mit
positiver Energie ist (Antiteilchen-Lesart wie H444 C). Damit wäre die Hypothese widerlegt.

Offen ist für mich, ob D_θ mit dieser inneren Einheit verträglich ist, ob also R8 mit den acht Einheiten L_j(θ) vertauscht. Davon hängt ab, ob
die Minkowski-Lesart x₀ = it aus H318 mit i = I ohne äußeres ℂ geht.

## Hypothese H598 (zu prüfen, Idee des Autors)

T ist in der Zeit des Bestands ein eigenes Feld: J_B ist I-linear und kehrt das Vorzeichen von H_S um.

## Teile und Kriterien

- **a (D_θ mit innerer Einheit):** Gilt [R8, L_j(θ)] = 0 für alle acht Einheiten und θ ∈ {0, π/12, π/6, π/4, π/3, 0,7, 2π/3} und auf einem Gitter von 721
  Punkten in [0, 2π])? Wenn ja: Hat H_I(k) = I·Σ k_j L_j (reell 16 × 16) im Komplexen (𝕊, I) Eigenwerte ±|k|, und wie viele komplexe Dimensionen je
  Zweig? Bericht, wo die Vertauschung gilt. Gilt sie nicht, braucht D_θ in Minkowski-Form ein äußeres ℂ (wie H318, H270).
- **b (Parität der Bestandsenergie, exakt):** {J_B, R8} = 0, {J_B, G} = 0, also J_B (IG) J_B = IG. Dasselbe für X, J_L, C16 (Bericht).
  H_S positiv definit (Eigenwerte).
- **c (Zerlegung):** Gibt es einen I-linearen Unterraum V ⊂ 𝕊 (V ≠ 0) mit J_B V ⊥ V, der I-invariant ist, und auf dem H_S auf J_B V das
  entgegengesetzte Vorzeichen hat wie auf V? Wegen b und H404 ist das ausgeschlossen, falls H_S positiv definit ist. Geprüft durch
  Zufallssuche (2000 V der Dimension 1–4) und exakt über die Signatur.
- **d (D_θ-Zweig gegen Bestandszeit):** Falls a gilt: Bildet J_B den Zweig +|k| von H_I(k) auf −|k| ab, und ist dieser Zweig I-linear unabhängig?
  Wie verhält sich die D_θ-Energie ⟨F, I⁻¹ H_I F⟩ unter J_B im Vergleich zu H_S? Bericht.

## Urteilsregel

- **trägt:** c findet eine Zerlegung (T eigenes Feld mit entgegengesetzter Bestandsenergie).
- **widerlegt:** b erfüllt (H_S J_B-gerade) und H_S positiv definit, keine Zerlegung in c. Dann ist T unter S6 ein Zustand desselben Felds mit
  positiver Energie (Variante 2).
- **trägt teilweise:** H_S J_B-gerade und keine Zerlegung, aber a und d zeigen in D_θ einen I-linear unabhängigen negativen Zweig, den J_B
  trifft. Dann hätte das Feld T als eigenen Zweig in der Impulsenergie, nicht in der Bestandsenergie.
- **nur umbenannt:** keiner der Fälle eindeutig.

## Seed-Liste

Das T-Vorzeichen hat keine eigene Seed-Zeile. Die Zahl kann nicht sinken. Bei „widerlegt“ wird die Lesart „T als eigenes Feld mit negativer
Energie“ unter S6 ausgeschlossen. Dann stünde die Setzung H77 Lesart B gegen S6, und das wäre zu vermerken.

## Werkzeuge

- Python (numpy, 𝕊 wie k840): `k871_test_h598.py` → `k871_out.txt`.
- Wolfram (exakt): `k871b_gegenprobe.wl` → `k871b_out.txt`.
- Frame: Rechen-Frame der Feldgleichung und der Bestandszeit (S6). J_B als Operator auf 𝕊, keine Abbildung zwischen Frames.
