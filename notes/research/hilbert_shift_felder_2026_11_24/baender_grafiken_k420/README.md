# k420: Grafiken „Bänder auf der Sphäre“ (Entwurf)

Erkundung, kein Test. Ergebnis und Setzungen: `Ergebnis_k420_Baender_Grafiken.md`.

    pip install numpy scipy matplotlib
    python k420_baender_sphaere.py --lang de      # Grafik 1 (auch --lang en)
    python k420_baender_verformung.py --lang de   # Grafik 2 (Optionen --amp, --m2)

Ausgaben der Läufe: `k420_out.txt`; Wolfram-Gegenprobe: `k420b_gegenprobe.wl`, `k420b_out.txt`.

Seit 28.11.2026 liegen Rechnung und Zeichnung im QAM-Grafikmodul (`qam/tools/plot_bands.py`, Katalog `qam/tools/plot_figures.py`). Die Skripte hier rufen das Modul auf und erzeugen dieselben Bilder pixelgleich; zusätzlich `--formats svg pgf` und `--style paper` (Schrift der Artikel).
