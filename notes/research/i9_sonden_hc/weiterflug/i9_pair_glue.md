# I9 – Stetige Verklebung bei null

Lokale Erkundung im neutralen gemischten Zwölferraum. Reproduktion mit
`python -B notes/research/i9_sonden_hc/weiterflug/i9_pair_glue.py`. Der Sektor wird nur am Rand vorausgesetzt.

Schreibe d(H)M = HM + MHᵀ und Γ(h)M = hMhᵀ. Auf beiden Halbachsen gilt
M = W Z mit W = exp(i d(D)/(8t²)). Dann ist Z' = W† d(T) W Z / √15.
Die Norm des Koeffizienten ist höchstens 2. Die Integralgleichung ab null
hat für jedes Z(0) eine eindeutige Lösung je Seite mit Z(t)=Z(0)+O(|t|).
Für neutrale Daten ist W Z(0)=Z(0). Also sind sämtliche zwölf Daten als
gemeinsame stetige Grenzwerte möglich. Für Vektorstetigkeit sind umgekehrt
nichtneutrale Komponenten wegen ihrer oszillierenden Phase ausgeschlossen.

Γ(B) lässt den stärksten Kontakt X[2] fest, ebenso Γ(B) mit Konjugation.
Dieser reelle Zustand ist kein C16-Zeitumkehrstrahl. Seine normierte
Rückkehr ist +1/4. Die zusätzliche ungerade HC-Parität liefert nur eine
sichtbare Richtung mit −1/2, legt aber den Eingang nicht eindeutig fest.

Γ(L) mit Konjugation, L=B C16, fixiert genau die reelle Gerade i m
(m aus i9_pair_time.py). Sie ist derselbe physikalische Strahl wie m.
Diese zusätzliche antiunitäre Randregel ergibt die Halbierung. Für eine
exakte Spiegelung ganzer Lösungen über B oder L mit Konjugation müsste
auch d(h T hᵀ+T) den Grenzwert vernichten, da der singuläre Term bereits
korrekt transformiert. Der gemeinsame Kern mit der Fixbedingung ist
jeweils trivial. Für C16 allein transformiert schon D anders.

Die Deutung r als negative normierte Rückkehr, r=cos²(2α) für gleiche
unabhängige Messungen und η=artanh(r) bleiben zusätzliche Zuordnungen.
