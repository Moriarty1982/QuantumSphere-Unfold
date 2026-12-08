# Rückrechnung auf den W-Massen-Zentralwert

Für H15 und die Eingaben aus dem vorherigen Messvergleich folgt exakt γ*=m_W/√(m_Z²−m_W²). Bei m_W=80,3625 und m_Z=91,1880 GeV ergibt sich γ*=1,864805161173189358… und β*=0,549429015881788033…. Die lineare Fehlerfortpflanzung aus den beiden als unabhängig behandelten Messunsicherheiten ergibt σ(γ*)=0,000820722. Die vielen ausgegebenen Stellen beschreiben die numerische Inversion der Zentralwerte.

Mit γ=1,864805 beträgt die Differenz −0,001551 MeV, mit γ=1,8648 rund −0,049675 MeV. Der voll ausgewertete Registerwert ergibt dagegen −1,014471 MeV; diese Abweichung stammt aus der Wahl des Werts, nicht aus seiner Dezimalrundung.

Für den vorzeichenbehafteten Differenzfilter werden 60 positive Nullstellenpaare benutzt. Die Anpassung auf denselben W-Massen-Zentralwert liefert q=0,516169654966…. Bei 25 bzw. 40 Paaren lautet die Rückrechnung 0,516108582304 bzw. 0,516167880139. Auf 60 Paaren ergibt die einfache Wahl q=0,516 eine W-Massen-Abweichung +0,040885 MeV. Bei q=0,51617 beträgt sie rund −0,0000831 MeV. Für den zuvor unabhängig gewählten Wert q=1/2 sind es auf derselben 60-Paare-Leiter +4,030432 MeV.

Die Anpassung benutzt die W-Masse als Eingang und braucht für einen unabhängigen Test eine zweite Messgröße bei demselben q. Die verbleibende Trunkierungsunsicherheit des Filters ist nicht rigoros beschränkt. Wolfram Language liefert die Inversion, die Fehlerfortpflanzung, die Rundungsprobe und den Filtervergleich. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
