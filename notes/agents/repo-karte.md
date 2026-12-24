# Ordnerkarte

Wortlaut unverändert aus `AGENTS.md`.

- `sources/research/`: der modulare Kandidat (`v480-companion.tex` mit Teilen unter `parts/`). Die Runden v4.9.0-r01–r86 stehen in
  `parts/v490-post-release-layers.tex` (so in v4.10.0 veröffentlicht); die Runden `v4.10.0-r01` bis `r86` stehen in
  `parts/v4100-post-release-layers.tex`. **Ab der nächsten Runde nach r86** (Entscheidung des Autors vom 30.11.2026) heißen neue Runden
  `v5-rNN`, beginnend mit `v5-r01`, und kommen in die neue Schichtdatei `parts/v5-research-layers.tex` (beim ersten Mal anlegen und in
  `parts/support-route.tex` direkt nach `v4100-post-release-layers` einbinden). Labels `sec:v5-rNN-…`, Ordner `notes/research/v5_rNN_<thema>/`.
  Die alten Runden behalten ihre Namen (append-only).
- `notes/research/v4_10_0_rNN/`: Notizen, Skripte und Rundentext je Runde. Vorab-Notizen liegen in
  `notes/research/predictions/`.
- `analysis/`: Arbeitsstände, u. a. das OP5-Vergleichsmodell unter `analysis/op5-field-slices/`.
- `wiki/`: Quelle des GitHub-Wikis. Sie wird beim Push auf `main` automatisch gespiegelt.
- `notes/anleitungen/`: Schritt-für-Schritt-Abläufe.
- `skills/`: [Methoden für alle Sprachmodelle](../../skills/README.md), auch durch direktes Lesen der passenden `SKILL.md`.
