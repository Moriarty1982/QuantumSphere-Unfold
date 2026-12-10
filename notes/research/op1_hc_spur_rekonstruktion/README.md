# Rekonstruktion einer Ein-Frame-Spur für OP1

## Wegweiser

- [Historischer Fixpunkt](historischer_fixpunkt.md) und [Riemann-Paper v4.15](riemann_paper_v415.md) dokumentieren die spektrale Rechnung und die Rolle der vierten Potenz.
- [Erstes Nullstellenpaar](erstes_nullstellenpaar.md) und [Spektralfilter](spektralfilter.md) prüfen die Rekonstruktion und ihre Abhängigkeit von der Auslese.
- [Getrennte Messreferenzen](gamma_getrennte_referenzwerte.md), [Massenfit](w_tau_gemeinsamer_fit.md) und [Normierung aus den Massen](gamma_t_aus_massen.md) dokumentieren die empirischen Vergleiche.
- [Zählkatalog](zaehlkatalog_w_tau.md), [Spinabschnitt](spinabschnitt_fein_w_tau.md) und [thermische Gewichtung](spinleiter_thermische_gewichtung.md) prüfen alternative Zählungen.
- [Tau-Auslese](tau_auslese_statt_spinkorrektur.md) und [Kappenrückfluss](tau_kappe_rueckfluss.md) behandeln die alternative Herkunft der kleinen Abweichung.
- [Kappendiffusion](tau_kappe_diffusion.md), [Oktantmessung](tau_diffusion_oktantkopien.md) und [Transportmischungen](tau_diffusion_wolfram_familie.md) prüfen, wie ein Rückfluss entsteht und an welchen Kanalausgängen sich die Varianten unterscheiden.
- [Spinträger im Bestand](tau_diffusion_spintraeger_bestand.md), [Dreierladung](tau_oktant_dreierladung.md) und [thermische Vorauswahl](tau_oktant_thermische_vorauswahl.md) prüfen, ob der Companion die erforderliche Achsenauswahl begründet.

Die Notizen sind Erkundungen und enthalten nachträgliche Modellvergleiche. Sie führen keine neue Hypothesennummer und keine Änderung des Vorhersageregisters ein.

Erkundung der historischen Behauptung in `sources/parts/03_core_sphaera_and_physics_baseline.tex` beim Satz zum Beobachterversatz. Die dort genannte spektrale Spur hat den Generator L₀. Die hier rekonstruierte Zählspur besitzt den dimensionslosen Flächenoperator A als Generator. Die Gleichsetzung oder eine kanonische Übertragung der Generatoren ist offen.

Im selben Bezugsrahmen kann man auf einem gemeinsamen Raum zwei ausgewählte Zustandsmengen mit einem Flächenoperator auswerten. Wählt man in der ersten Menge genau das Spin-½-Dublett und A = √(J²), liefert die gewöhnliche Spur Z(g) = 2 exp(−π√3 g). Die Gleichung Z(g) = 1 gibt g = ln 2/(π√3). Der Faktor 2 stammt aus der Dimension des Dubletts. Der Faktor π√3 stammt aus dem eingesetzten Exponenten −2πg √(j(j+1)).

Wählt man auf der zweiten Menge je Spin genau zwei Zustände, erhält man mit demselben Flächenoperator Z(g) = Σ über j ≥ ½ von 2 exp(−2πg √(j(j+1))). Dividiert man den zweiten positiven Wurzelwert durch den ersten, ergibt sich die normierte Gleichung aus v4.10.0-r67.1. Die Wolfram-Gegenprobe mit 160 Summanden liefert 1,8646997646093725635278574167571967. Die abgeschnittene Summe ist eine numerische Gegenprobe zum vorhandenen Ergebnis. Eine Quantenschaltung ist für diese Spur und Skalierungsfrage nicht benötigt.

## Was der HC-Projektor allein festlegt

Im endlichen Gegenmodell sind P = diag(1,1,0,0) und Q = I−P die beiden Projektoren eines festen Involutionssplits. Ein gemeinsamer positiver Operator A = diag(√3/2, √3/2, b, b) kommutiert für jedes b > 0 mit beiden Projektoren. Beide Spuren werden in exakt derselben Basis und Normierung genommen. Ihre Wurzeln haben das Verhältnis √3/(2b), das bei unveränderten Projektoren variabel ist. Das widerlegt eine Ableitung aus den bloßen Projektorbedingungen. Es ist kein Gegenmodell zu den zusätzlichen Feldgleichungen des Companion.

Bei exakt äquivalenten Sektoren mit einem unitären Transport U und A_Q = U A_P U† wären die beiden gewöhnlichen Spuren dagegen identisch, sofern sie existieren. Ein Verhältnis ungleich eins verlangt daher einen konkret benannten Unterschied, etwa eine Auswahl verschiedener Moden oder einen Generator, der unter dem Transport verschieden wirkt. Die Zählrekonstruktion setzt die Modenauswahl ein. Die alte Behauptung benötigt eine Ableitung dieser Auswahl und die Verbindung L₀ → A aus dem Bestand.
