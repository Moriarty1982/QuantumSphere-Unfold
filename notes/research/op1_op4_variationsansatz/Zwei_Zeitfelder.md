# Zwei dynamische Zeitrichtungen ohne elektrischen Fluss

01.12.2026. Analytische Erkundung nach Feste_Kopplungen.md. Der Maxwell-Uhrenfeld-Zweig liefert im ungeladenen Grenzfall keinen regulären Feldquotienten. Hier werden zwei mögliche Träger der relativen Zeitrichtung ohne elektromagnetischen Hintergrund untersucht. Es werden weder Projekt-Frames noch Leptonfelder neu identifiziert. Der Zielwert für den Zahlenvergleich stammt aus dem Register.

## Zwei Uhren als Skalargradienten

Seien k₁=∂χ₁ und k₂=∂χ₂ konstante zeitartige Gradienten in 3+1 Dimensionen mit Signatur (+,−,−,−). Die Wirkung sei L=P(Y₁,Y₂,Z), mit Y_i=k_i² und Z=k₁·k₂. Bezeichne t=(k₁₀,k₂₀) und g_j=(k₁ⱼ,k₂ⱼ) für die räumlichen Gradientenkomponenten. Dann gilt mit der symmetrischen Matrix

    C = [[2P_Y₁, P_Z],[P_Z, 2P_Y₂]]

exakt N=∂L/∂t=Ct und ∂L/∂g_j=−Cg_j. Bei lokal invertierbarer Legendre-Transformation und Festhalten beider Shift-Ladungsdichten ist ∂H/∂g_j=Cg_j. Stationarität bei freien räumlichen Gradienten verlangt deshalb Cg_j=0. Nichtparallele Zeitgradienten enthalten mindestens ein g_j≠0 und erzwingen einen Kern von C. Wären beide Ladungen null, läge zusätzlich t im Kern. Da bei nichtparallelen Zeitgradienten t und mindestens ein g_j unabhängig sind, folgt in diesem Fall C=0.

In drei Raumdimensionen gibt es eine Wellennormale n senkrecht zu beiden räumlichen Gradienten. Für Störungen in dieser Richtung verschwinden die linearen räumlichen Variationen aller drei Invarianten. Der Zeit-Raum-Kreuzterm in dieser Richtung verschwindet ebenfalls. Das Hauptsymbol lautet exakt ω² T−|q|² C, wobei T=L_tt der Zeitblock ist. Für T≻0 und Rang C=1 gibt es einen defekten doppelten Nullzweig. Für C=0 fehlen beiden skalaren Moden die quadratischen räumlichen Rückstellterme in dieser Richtung. Die rang-eins-Aussage setzt die freie Variation des homogenen Gradienten voraus. Vorgegebene Gradienten, weitere Felder oder höhere Ableitungen ändern die Fragestellung.

## Zwei unabhängige zeitartige Einheitsvektoren

Die stationäre Argumentation für Skalargradienten gilt nicht für unabhängige zeitartige Vektorfelder. Auf festem Minkowski-Hintergrund seien U und V zwei zukunftsgerichtete Einheitsvektorfelder. Wir wählen den positiv kinetischen Sigma-Modell-Term auf jedem Einheitshyperboloid und ein gemeinsames Potential W:

    L = −(f_U²/2) ∂_μ U_ν ∂^μ U^ν − (f_V²/2) ∂_μ V_ν ∂^μ V^ν − W(ξ),
    U²=V²=1,   ξ=U·V≥1,   W(ξ)=(M⁴/2)(ξ−ξ*)²,
    f_U,f_V,M>0,  ξ*>1.

Das Minuszeichen der beiden kinetischen Terme kompensiert die negative Minkowski-Metrik der Tangentialrichtungen am Hyperboloid. In räumlichen Koordinaten v eines Einheitsvektors ist die induzierte positive Zielraummetrik I−vvᵀ/(1+v²). Die Energie der gewählten Wirkung ist auf dem festen metrischen Hintergrund nach unten beschränkt. Der Sigma-Modell-Ansatz für einen zeitartigen Einheitsvektor ist aus dem [Sigma-model aether](https://arxiv.org/abs/0812.1050) bekannt. Die Kopplung zweier solcher Felder über ξ ist die hier gewählte Modellkonstruktion.

Ein stationärer Vertreter ist U=(1,0,0,0), V=(ξ*,ξ*b,0,0), b²=1−1/ξ*². Der Parameter ξ* wird gewählt. In normierten Tangentialkoordinaten ist δξ=ξ*b(δv_x−δu_x). Nach kanonischer Normierung hat die Potential-Hesse-Matrix genau Rang eins. Die einzige positive Eigenmasse ist

    m_rel²=M⁴(ξ*²−1)(1/f_U²+1/f_V²).

Fünf Fluktuationen sind masselos. Alle sechs haben reguläre positive Zeitableitungs- und Raumgradiententerme. Ihre linearen Zweige sind fünfmal ω²=|q|² und einmal ω²=|q|²+m_rel². Sie haben dieselben Minkowski-Charakteristiken. Das Resultat gilt für die ausdrücklich gewählten kinetischen Terme mit festem Metrikhintergrund. Weitere zulässige Terme oder Kopplung an Gravitation und Materie sind nicht einbezogen.

Für den Registerwert b=0,5494056 verlangt der Ansatz ξ*=1,196808167558. Im Beispiel f_U=f_V=M=1 ergibt sich m_rel²=0,864699579868. ξ* ist der relative Lorentzfaktor der beiden Vektoren. Er ist in dieser Notiz nicht die Zählgröße γ_L.

## Elektromagnetische Sonde und Familienauslese

Die Konstruktion setzt kein elektromagnetisches Vakuumfeld voraus. Man kann jedoch eine beliebig schwache elektrische Sonde in der Ruhbasis von U wählen. Ihr Feld sei dort rein elektrisch und bilde den Winkel θ mit der relativen Bewegungsrichtung. Unter dem Boost ergibt sich

    |B_V|²/|E_V|² = b² sin²θ/(1−b² cos²θ).

Bei 90 Grad liest die Sonde b exakt aus. Bei 45 Grad wäre das Verhältnis |B_V|/|E_V|≈0,421604 für den eingesetzten Registerwert, und bei paralleler Sonde ist es null. Der Versatz ist ohne Sonde als relative Rapidität definiert. Das Feldverhältnis bei exakt verschwundener Sonde ist undefiniert. Die physikalische Wahl der transversalen Sonde und die Überführung ihrer beiden Komponenten in die neutrale Familienrichtung bleiben offen.

## Geltungsbereich der Gegenproben

Python wertet das kanonische Massenspektrum und drei Sondenwinkel aus. Wolfram prüft die Normbedingungen, den Gradienten des Lorentzfaktors, die Potential-Hesse-Matrix, das Masspolynom, die Sondenformel und die allgemeinen transversalen Ableitungsidentitäten im Zweiuhrmodell. Nullwerte sind symbolische Prüfresiduen. Der letzte Ausgabewert Null kommt von Print. Keine Messdaten oder Quantenschaltung. Die Konstruktion liefert einen kalibrierbaren Zustand ohne elektrisches Hintergrundfeld. Die Herleitung des eingestellten Versatzes sowie die Verknüpfung mit der Lepton-Auslese bleiben offen.
