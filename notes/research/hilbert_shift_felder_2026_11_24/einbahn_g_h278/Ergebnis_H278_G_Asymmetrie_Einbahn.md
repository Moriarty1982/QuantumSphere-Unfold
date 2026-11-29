# Ergebnis H278 (k495): Unterscheidet die Links-Asymmetrie von G die Seiten der Wand, und erzwingt sie B = 0?

Stand 29.11.2026. Vorab-Notiz: `Vorab_H278_G_Asymmetrie_Einbahn.md` (Commit ef9f1f8, Nachtrag 400f244, beide vor der Rechnung). Überwiegend
**nicht blind**: Die assoziativen Fälle (Teile B, C) standen vor der Rechnung auf Papier fest; blind waren Teil D und die Zahlen in Teil E.

## Urteil
**Trägt teilweise** (K1 und K2 erfüllt, K3 nicht).

G unterscheidet die beiden Seiten nur, wenn die äußere Einheit der Wand ein Spiegel ist. Dann sind die beiden Einbahn-Richtungen genau die
Eigenrichtungen von G. G erzwingt B = 0 aber nicht: Es erhält u² und kann aus einem Erzeuger mit Rückweg keinen ohne Rückweg machen.

## Befund
**1. Äußere Einheit als Verdrehung (der Fall von H267, e₈² = −1): keine Unterscheidung.**
- In 𝕊 ist G antisymmetrisch, Spektrum ±3i/2 (je 1) und ±i/2 (je 7), (G² + 9/4)(G² + 1/4) = 0. Kein Jordan-Block, kein nilpotentes Element in ℝ[G].
- Der Kommutant von G (Dimension 100) hat keinen Anteil, der Kern und Richtungen verbindet (Rang 0).
- Hinweg-Block und Rückweg-Block haben unter ad_G dieselben Frequenzen (1 und 2); ad_G vertauscht mit der Transposition, die beide tauscht.
- Zwei-Wand-Algebra mit X = i: dieselbe Struktur −3 : 1 (Kern span{1, i}, Richtungen span{j, k}). Der Seitentausch Ad(i) lässt G_i fest. Der
  Fluss von e₊ gibt tan(t/2) und tan(t), also die Verdrehungs-Lesart, nicht die lineare.

**2. Äußere Einheit als Spiegel (Lesart der Wand zu M aus H276, X² = +1): G unterscheidet die Seiten.**
- G_j e₊ = −(3/2) e₊, G_j e₋ = +(3/2) e₋, G_j n₊ = −½ n₊, G_j n₋ = +½ n₋. Aus „Kern −3/2, Richtungen +½“ wird „Seiten ∓3/2, Einbahn-Richtungen ∓½“.
- Jeder Seitentausch schickt G_j auf −G_j. Die Seiten sind also bis auf die Flussrichtung unterschieden.
- Drei Wände mit äußerem Spiegel (alle vier Muster, nicht assoziativ, blind): Spektrum −3/2, +3/2, −½ (dreifach), +½ (dreifach). Die beiden
  dreidimensionalen Eigenräume bestehen ganz aus Null-Elementen (v² = 0). Die Einbahn-Richtungen sind also auch dort genau die Eigenrichtungen von G.

**3. Kein Zwang zu B = 0.**
- exp(tG_j)(A n₊ + B n₋) = A e^{−t/2} n₊ + B e^{t/2} n₋, und u² = −AB bleibt erhalten (auch bei drei Wänden: d/dt u² = 0).
- In Einheiten des Hinwegs skaliert der Rückweg wie B/A → e^{t} B/A. Invariant sind nur die beiden Einbahn-Strahlen. Für t → −∞ bleibt n₊, für
  t → +∞ bleibt n₋. Welcher Strahl bleibt, hängt an der Flussrichtung; exakt null wird der andere nie.
- Mit dem Vorzeichen von G wie in H267 (beide Gewichte negativ) und t > 0 wächst n₋, also der Weg **zurück** zur Seite e₊ (in H277 der Ruheframe),
  und der Hinweg stirbt ab. Für den Hinweg bräuchte man t < 0. Die Flussrichtung steht nicht im Bestand.

## Zahlen (Teil E, Tiefe ½ ln 3, A = 1)
- Wörtliche Lesart „Hinweg : Rückweg = −3 : 1“: B/A = −1/3 gibt β = 0,5316, B/A = −3 gibt 0,4275. Beide weit außerhalb des Korridors.
- Von |B/A| = 1 bis ins Fenster der W-Masse braucht es 4,75 e-Falten (B/A > 0) bzw. 5,47 (B/A < 0). Das Zählpostulat entspräche t = 6,3197.
- Kontrolle der Trefferdichte: t = 2π gibt β = 0,5494093, das sind 3,7·10⁻⁶ neben dem Zählpostulat. Nach dem vorab festgelegten Kriterium
  (|Δβ| < 10⁻⁶) ist das **kein Treffer**. Von zehn Kontrollwerten liegen vier im Korridor (2π, 6, 5 ln 3, 6 ln 3); die Nähe ist also billig.
  Im Bestand gibt es keinen Grund für t = 2π.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, Python und Wolfram):** Befunde 1 bis 3; Spektren; Erhaltung von u²; Eigenräume aus Null-Elementen.
- **Gesetzt:** G mit denselben Gewichten (−½ links, −1 rechts) an einer Wand mit äußerer Spiegeleinheit (in 𝕊 ist e₈² = −1; die Übertragung ist
  eine Lesart); Seiten e± = ½(1 ± j); Tiefe ½ ln 3 und Normierung A = 1.
- **Nicht hergeleitet:** B = 0. Dafür bräuchte man entweder eine Auswahlregel „der Erzeuger an der Wand ist Eigenrichtung von G“ oder eine
  Flusstiefe; beides wäre neu.
- **Nachträglich:** die Nähe von t = 2π zum Zählpostulat (kein Treffer, siehe oben).

## Einordnung zu H277
H277: Frame-Gleichberechtigung und Intensitätserhaltung verlangen |A| = |B|. H278 passt dazu: An einer Spiegelwand ist G selbst ein Schub
(reelle Eigenwerte), erhält die Intensität nicht und ist unter dem Seitentausch ungerade. Wo G wirkt, ist |A| = |B| nicht invariant. Die
Symmetriebrechung, die H277 als fehlend benannt hat, liefert G an einer Spiegelwand also der Art nach, aber nicht der Größe nach.

## Folge (wie vorab festgelegt)
- Register bleibt beim Zählpostulat. OP1 bleibt offen. Keine Companion-Runde aus diesem Thread.
- Der Kurztext für die Artikel bekommt einen Satz (`../null_fluss_h276/Kurzfassung_fuer_Artikel.md`, „Ergänzung H278“).
- Offene Frage, falls der Strang wieder aufgenommen wird: Gibt es im Bestand eine Regel, nach der der Erzeuger an der Wand eine Eigenrichtung
  von G sein muss (etwa Stationarität unter dem Kopienwechsel)? Das wäre die schärfste verbleibende Form.

## Werkzeuge und Grenzen
Python (numpy, scipy, mpmath) für die Hauptrechnung, Wolfram Language exakt in eigener 2×2-Darstellung und mit dem Wandprodukt. Im Wolfram-Lauf
wurde eine Zeile ersetzt und nachgerechnet (siehe `k495b_out.txt`). Qiskit und HDL nicht einschlägig. Grenzen: Wandalgebren mit zwei und drei
Wänden; die Wand zu M in 𝕊 selbst hat keine Spiegeleinheit.
