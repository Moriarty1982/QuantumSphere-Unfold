# H424 · Legt die Linkshändigkeit von G das Klammerungs-Bit aus H422 fest? Ergebnis

04.12.2026. Vorab-Notiz `Vorab_H424.md` (Commit 2b5bdb49, vor der Rechnung). Rechnung `k654_hand_klammer_h424.py` → `k654_out.txt` (alle 1344
(N)-Fälle). Gegenprobe Wolfram symbolisch `k654b_gegenprobe.wl` → `k654b_out.txt` (kanonischer Fall). Python und Wolfram stimmen überein.
T1 war auf Papier erwartet (teilweise nicht blind), T2 und T3 waren blind.

**Urteil: widerlegt** (nach Vorab-Regel). Das Klammerungs-Bit hängt nicht an der Hand von G. Die Spiegelung K bildet jede Klasse auf sich ab.
Die mit den Gewichten von G gebauten Produkte trennen π/12 und π/4 nicht durch die Hand. **Seed-Liste: Zahl gleich** (7 Zahlen, 2 Bits,
9 Setzungen).

## Befunde
1. **Spiegelung K (T1).**
   - K U_k = −U_k, das ist dasselbe Feld mit gespiegelter Richtung (θ, −n). Es gibt kein δ → −δ und kein k → −k. Die Massen und ihre Ordnung
     bleiben gleich.
   - K((U₀U₁)U₂) = U′₂(U′₁U′₀). Die Klasse „links ≡ π/12“ geht in sich über, ebenso die Klasse „rechts ≡ π/4“, in allen 1344 Fällen.
   - Der Kernwinkel des Bildes ist −ψ, cos² bleibt gleich, die Treffer bleiben bei 15° bzw. 45°.
2. **G-gewichtete Produkte (T2, blind).**
   - (p1) B_G = ½(xy)z + x(yz) und B_KGK = (xy)z + ½x(yz) liegen ganz in R₄, mit Kernbetrag √7/2. Ihre Kernwinkel sind 19,107° − δ bzw.
     40,893° − δ, symbolisch cos² = (5 cos δ + √3 sin δ)²/28 bzw. (2 cos δ + √3 sin δ)²/7. Im Fenster (0°, 60°) gibt keine von beiden K = ⅔,
     der nächste Treffer liegt bei 64,1°. Die gewichtete Mischung zielt also nicht auf einen Baum.
   - (p2) Der Ableitungsdefekt D_G(x, y) = G(xy) − (Gx)y − x(Gy) gibt dieselbe Zweiteilung wie die reinen Wörter:
     - D_G(D_G(U₀,U₁),U₂) absteigend trifft 15°, D_G(U₀,D_G(U₁,U₂)) absteigend trifft 45°.
     - Aufsteigend ist es umgekehrt.

     Das Bit taucht als Schachtelungsrichtung wieder auf.
3. **Relative Hand (T3).** G → KGK bei festem Q ändert keine Trefferliste und keine Klasse.
   - Q − ½ = (i/3)G gilt nur bei gleicher Hand.
   - Die Ladungsgewichte sind für alle Bildungen gleich.
   - Keine Regel im Bestand verlangt eine relative Hand. H405 nennt sie messbar, H406 benutzt sie nicht.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zwei Werkzeuge):** K bildet beide Klassen auf sich ab. Die Treffer hängen nur an Klammerung bzw. Schachtelung
  zusammen mit der Ordnungsrichtung, nicht an der Hand. Die Kernwinkelformeln der G-gewichteten Klammern sind exakt.
- **Gesetzt geblieben:** das Klammerungs-Bit aus H422. Es ist von der Hand unabhängig, also kein Teil von S5/S6.
- **Nachträglich:** Das Bit lässt sich als „Ordnungsrichtung der Schachtelung“ lesen: Wird von der schwersten Generation aus nach innen
  geschachtelt, ergibt sich π/12. Ob die Zeitrichtung aus S6 (positive Frequenz) eine solche Ordnung festlegt, ist nicht geprüft.

## Antwort auf die Frage
Nein. Die Linkshändigkeit von G legt das Bit nicht fest. Spiegelt man die Hand, bleibt jedes Wort in seiner Klasse und trifft denselben Winkel.
Baut man die Produkte mit den Gewichten von G, verschwindet der Treffer im Fenster ganz, oder das Bit kehrt als Schachtelungsrichtung
zurück.

## Seed-Liste
Zahl gleich. Kein Eintrag fällt weg.
