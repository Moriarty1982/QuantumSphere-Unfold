# HC und Teichmüller – lokaler Transport der Abschlussstrahlen

16.12.2026 · OP1 offen · Erkundung nach der Rechnung, nicht blind.
Bezug H570/k840, H579, H600/k873 und H603. Keine neue H-Nummer, keine Änderung an Seeds oder Vorhersagen.

## Scheibenmodell

Auf dem reellen Kern ist der normierte Defekt für B = J_B gleich cos²(2θ).
Die zusätzliche Zuordnung μ = r exp(2iθ), 0 < r < 1, macht B zur Spiegelung μ ↦ −conj(μ).
Für die Scheibenmetrik d(z,w) = artanh |(z−w)/(1−conj(w)z)| folgt durch Quadrieren

$$D_B = ((1-r^2)/(2r))^2 \sinh^2 d(\mu,-\bar\mu).$$

Der Radius bleibt frei. r = β_sym ist eine mögliche Lesart. In Klein-Koordinaten
2μ/(1+|μ|²) ist die nichtselektive Mittelung aus H579 auf reellen Bloch-Koordinaten
(x,y) ↦ (0,y) die Lotprojektion auf den Durchmesser. Reine Zustände liegen am Rand.
Der selektive Schritt aus H345 addiert auf seiner Achse ±artanh(m) zu artanh(z).
Das Scheibenmodell liefert keine physikalische Auswahl der Hamiltonstruktur.

## Gewichteter Defekt

Für eine symmetrische Involution g und einen Einheitsvektor v mit gv = s v gilt
D_g(w) = 1 − (wᵀgw/wᵀw)². Entwicklung bei w = v + th ergibt
D_g = 2t² hᵀ(1−sg)h + O(t³). Die unnormierte Fassung in k840 hat hier dieselbe Hesse-Matrix.
An v = (e₀ + q e₈)/√2, q = ±1, folgt für die Gewichte a,b,c der Kanäle B,X,J_L

$$H=4[a(1-qB)+b(1-qX)+c(1-J_L)],\qquad N=R_8H,$$
$$N^2=-32(a+c)(b+c)(1-J_L).$$

N ist eine angenommene Hamiltonsche Linearisierung im umgebenden Vektorraum.
Für nichtnegative, nicht sämtlich verschwindende Gewichte gibt es globale Nilpotenz
genau bei B oder X allein. Die Ränge von N und N² sind jeweils (8,0), bei J_L (14,14)
und für (1,1,1) (15,14). Der Kern allein unterscheidet B und X nicht.
Die sieben Querblöcke haben Determinante 64(a+c)(b+c). Ein verschwindendes
Verschiebungsinfimum allein schließt elliptische Blöcke mit innerem Fixpunkt nicht aus.

## Transport

Mit L_j = L(e_j), P = [e₀,e₈] und T_j = L_j L₈ gilt für j = 1,…,7

$$T_j P=L_{j+8}P=R_8L_jP=[e_{j+8},-e_j].$$

Die lokale Vierteldrehung bewirkt μ ↦ −μ. Für B allein gilt N T_j P = T_j N P
für beide q. Der 45°-Strahl wird lokal zum 135°-Strahl bei gleichem B-Eigenwert.
Die sieben Transporte sind orthogonal und kommutieren mit B. Bei θ = 0 kehrt
Konjugation die Vorzeichen von L_j und L₈ um und erhält die sechs anderen Feldgeneratoren.
Kovarianz verlangt entsprechend mitgedrehten Impuls. Global hat [T_j,R₈] Rang 12
und [T_j,N] Rang 6. Die Spurpaarung tr(R₈ᵀ L_k) ist für k = 1,…,8 gleich −12 δₖ₈.
Orthogonale Transporte, die R₈ erhalten und den Raum dieser acht Generatoren normalisieren,
müssen daher die Tiefe festhalten. Keine globale Symmetrie oder eindeutige Verbindung abgeleitet.

## Getrennte Kontrolle nach H600

Die antilineare Hebung U = Ω(1−V_g) aus k873 ist eine eigene Annahme.
Bei θ = 0 und Einheitsstärke hat U für B und X Rang 32 und Quadrat null.
Die Kommutatoren mit der freien Dynamik D haben für B achtmal Rang 0,
für X siebenmal Rang 16 und längs e₈ Rang 0. Bei k = e₁ hat W = (D+U)²+1
die Ränge (W,W²) = (32,0) für B und (40,16) für X.
Das begründet eine bedingte Auswahl unter diesen zwei Kandidaten.
Weder die Feldhebung noch die Forderung nach globaler Nilpotenz folgen aus H570.

Reproduktion im Ordner mit Python 3 und SymPy, ohne Optimierungsflag:
`python check.py`. Der exakte Lauf prüft die Scheibenidentität nach Beseitigung der Nenner,
die gewichtete Quadratformel, sieben Transporte, 56 Kovarianzen und die H600-Kontrolle.
Holonomie wurde nicht untersucht.
