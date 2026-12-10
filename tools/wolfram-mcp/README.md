# wolfram-mcp

Minimaler Wolfram-MCP-Server (stdio, Newline-delimited JSON-RPC 2.0, nur
Standardbibliothek). **v0.3.0 (10.12.2026): FERTIG** — die drei
Wolfram|Alpha-API-Werkzeuge (`wolfram_wa_query`, `wolfram_wa_short`,
`wolfram_wa_llm`) laufen mit einem AppID aus der Benutzer-Umgebungsvariable
`WOLFRAM_APP_ID` und brauchen KEINE lokale Aktivierung, keinen Container und
keine Wolfram Cloud. Damit können MCP-Clients (Vibe, Codex) Wolfram-Rechnungen
direkt fahren — ohne Zwischenweg über ChatGPT oder Docker. Die lokalen
Werkzeuge (`wolfram_eval`, Engine-Teil von `wolfram_status`) bleiben
enthalten, sind aber bis zur Engine-Aktivierung blockiert (Diagnose unten).

## Werkzeuge

| Werkzeug          | Zweck |
|-------------------|-------|
| `wolfram_wa_query` | Full Results API (`v2/query`): strukturierte Pods mit plaintext; Parameter `podstate` (z. B. `2@DecimalApproximation__More+digits`), `units`, `reinterpret`, `ignorecase`, `scan_timeout`, `pod_timeout`, `assumption[]`, `max_pods`. |
| `wolfram_wa_short` | Short Answers API (`v1/result`): EINE Zeile Antworttext, ideal für schnelle Zahlen-Checks. |
| `wolfram_wa_llm`   | LLM API (`www.wolframalpha.com/api/v1/llm-api`): für LLM-Ingestion aufbereiteter Text (Input interpretation, Result, Website-Link). |
| `wolfram_status`   | Billig, ohne Netz: lokaler Engine-Status + API-Key-Präsenz (nur Länge/Fundort, nie der Key selbst). |
| `wolfram_eval`     | Wolfram-Language-Code über lokales wolframscript; blockiert mit `not_activated` bis zur Aktivierung. |

Key-Handling: `WOLFRAM_APP_ID` aus der Prozess-Umgebung; fehlt sie (neue
Prozesse erben Benutzer-Env erst nach Neuanmeldung), liest der Server per
PowerShell aus dem Benutzer-Scope. Der Key wird nie ausgegeben und aus
zurückgegebenen URLs (recalculate) redigiert.

Der Pfad zu wolframscript kann per Umgebungsvariable
`WOLFRAM_MCP_WOLFRAMSCRIPT` überschrieben werden.

## Registrierung

**Vibe** (benutzerweit, `~/.vibe/config.toml`) — eingetragen am 10.12.2026:

```toml
[[mcp_servers]]
name = "wolfram"
transport = "stdio"
command = '"C:\Users\marcb\AppData\Local\Programs\Python\Python312\python.exe"'
args = ["C:/Users/marcb/OneDrive/Dokumente/Quantum Sphera/tools/wolfram-mcp/wolfram_mcp_server.py"]
```

**Codex** (`~/.codex/config.toml`) — eingetragen am 10.12.2026:

```toml
[mcp_servers.wolfram]
command = 'C:\Users\marcb\AppData\Local\Programs\Python\Python312\python.exe'
args = ['C:\Users\marcb\OneDrive\Dokumente\Quantum Sphera\tools\wolfram-mcp\wolfram_mcp_server.py']
```

Backups: `config.toml.bak` (jeweils neben der Datei). In Vibe greift der Server
ab der nächsten neuen Session; in Codex nach deren Neustart.

## Smoke-Test (ohne MCP-Client)

```bash
printf '%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' \
  '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"wolfram_status","arguments":{}}}' \
  '{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"wolfram_wa_query","arguments":{"input":"N[Cosh[2*61753/100000],15]"}}}' \
  '{"jsonrpc":"2.0","id":5,"method":"tools/call","params":{"name":"wolfram_wa_short","arguments":{"input":"N[Sqrt[2],10]"}}}' \
  '{"jsonrpc":"2.0","id":6,"method":"tools/call","params":{"name":"wolfram_wa_llm","arguments":{"input":"integrate x^2 dx"}}}' \
  | python wolfram_mcp_server.py
```

Getestet 10.12.2026 (v0.3.0): initialize ✓, tools/list ✓ (5 Werkzeuge),
`wolfram_status` → local=ready, api=ready (Key aus Benutzer-Registry, nur
key_len), `wolfram_wa_query` → Result 1.86470107120559 (γ_L), `wolfram_wa_short`
→ `1.414213562`, `wolfram_wa_llm` → „integral x^2 dx = x^3/3 + constant".
Key-Ausgabe geprüft: KEY_SAFE (grep des Gesamtdialogs gegen den Key).

## DURCHBRUCH: API-Schiene (10.12.2026) — erste funktionierende Wolfram-Verifikation

Mit einem **Wolfram|Alpha-AppID** (Benutzer-Umgebungsvariable `WOLFRAM_APP_ID`,
vom Nutzer angelegt) läuft Wolfram erstmals im Projekt — **komplett ohne
lokale Aktivierung, Container oder Wolfram Cloud**. Der Schlüssel: Die
Wolfram|Alpha-API (`api.wolframalpha.com`) ist eine andere Tür als
`www.wolframcloud.com`/`user.wolfram.com`, an der die Engine-Versionen
15.0/1.14.0 seit Wochen scheitern.

### Status

- **Full-Results-API (`GET api.wolframalpha.com/v2/query`): FUNKTIONIERT.**
  Key gültig (Probe `2+2` → 200, 6 Pods), maschinenlesbare `plaintext`-Pods.
- **Short-Answers-API (`GET api.wolframalpha.com/v1/result`): FUNKTIONIERT.**
  Probe `N[Sqrt[2],10]` → 200, `1.414213562`.
- **LLM-API (`GET www.wolframalpha.com/api/v1/llm-api`): FUNKTIONIERT.**
  Probe `integrate x^2 dx` → 200, strukturierter Text mit Result und
  Website-Link. (Doku: products.wolframalpha.com/llm-api/documentation.)
- **Computation-API (`POST services.wolfram.com/api/cag/v1/WolframLanguageCompute`,
  beliebiger WL-Code laut Doku): lehnt diesen AppID bislang ab** — 401
  `not-authorized`, getestet: raw Header, Bearer, Query-Param. Vermutung:
  die App im Developer Portal hat nur W|A-Produkte freigeschaltet; CAG muss
  dort für die App aktiviert werden (ggf. tarifgebunden). Bis dahin decken
  die drei funktionierenden APIs Exaktwerte, geschlossene Formen und Summen
  ab — für mehrstufige Protokolle (Spaltensummen, eigene Definitionen) bleibt
  CAG der Weg.
- **MCP-Server v0.3.0: FERTIG** — siehe Werkzeuge-Tabelle oben; die drei
  `wolfram_wa_*`-Werkzeuge kapseln die funktionierenden Endpunkte.
- **Erste Verifikationsrunde: 6/6 PASS** (k807-Sollwerte = dritte
  unabhängige Implementierung nach Python-Floats und SymPy): γ_L = cosh 2η_t
  = 1.8647011 (diff 2,9e-8), sinh 2η_t = 1.5738837584 (diff 1,0e-14), x_t =
  sech 2η_t = 0.5362789862 (diff 1,7e-11), ε*_b = 1.6244387544037189413
  (diff 0,0 — alle 19 Dokumentstellen exakt), η_min(½) und η_min(1) PASS.
  Protokoll: `run/wolfram_check1_out.txt`.
- **Zweite Runde — B-Anker der Bombe: 2/2 PASS** (`wolfram_check2_b_anker.py`,
  Protokoll `run/wolfram_check2_b_anker_out.txt`): die beiden schärften
  k809/k810-Anker wurden von Wolfram komplett nachgerechnet — zwei exakte
  Spaltensummen, analytischer Ab, Kombination, alles in Wolfram (exakte
  Brüche, N 30): **B(15, ½) = 0.943830104315** und **B(8, 1) = 0.926750202388**
  — beide 12-stelligen Werte der EXAKT-Methode auf die letzte Stelle
  reproduziert (diff 4,3e-9 / 2,4e-9 gegen die 8-stellige Dokumentnotierung,
  tol 5e-8). Damit ist der Kern des Wolfram-Merkzettels (k808/k809/k810)
  nachgeholt.
- **Dritte Runde — S1-Profilanker + Ruhekarte-Kreuzungen: 12/12 PASS**
  (`wolfram_check3_s1_ruhekarte.py`, Protokoll
  `run/wolfram_check3_s1_ruhekarte_out.txt`): alle vier S1-Anker PASS,
  wobei Wolfram die vollen 12 Stellen der k810-Werte liefert (z. B.
  B(33, 1) = 1.00382681858 — stellengleich); beide dokumentierten
  Ruhekarte-Kreuzungen unabhängig bestätigt: ε = ½: B(53) =
  0.999885226207 < 1 ≤ 1.00005234957 = B(54); ε = 8/5: B(13) =
  0.998988790720 < 1 ≤ 1.00122035085 = B(14); alle vier η_e-Intervall-
  grenzen auf 12 Stellen (1.28221098785, 1.29179522805, 1.13716921605,
  1.17708462890). Damit ist die k810-Ruhekarte an zwei Gitterpunkten
  unabhängig reproduziert — **der Wolfram-Merkzettel der k808–k810-Runden
  ist vollständig nachgeholt** (dritte Implementierung neben
  Python-Floats und SymPy).
- **Parser-Grenze (betriebswichtig):** W|A-Freiform zerlegt große
  geschachtelte Ausdrücke (Eigendarstellung mit drei Wurzeln →
  `success=false`, didyoumean-Zerfall in „Sqrt 7640219“). Workaround:
  algebraisch kompakte Form senden — (√λ₊+√λ₋)/2 = √(s+2√det)/2 mit
  det = ω²m²−ε² (eine Schachtelung statt dreien); damit gehen Einzeltern
  und Summen k=1..15 durch. Identität lokal auf 15 Stellen verifiziert.
  Zusätzlich gemessen: **unreduzierte Compound-Brüche** (z. B.
  `((1)*(53 - 359781/500000))/(4*2)`) zerbrechen ebenfalls in großen
  Summen — Brüche immer exakt vorreduzieren (`26140219/4000000`).
- **Vierte Runde — k811-Querverifikation ε*: 6/6 PASS**
  (`wolfram_check4_registerbreite.py`, Protokoll
  `run/wolfram_check4_registerbreite_out.txt`): der k811-Kandidat
  ε* = 0.240736559995722 (Route „Leiterende", B(119, ε) = 1) ist
  **dreibeinig**: C1 Klammer in Wolfram — B(119, 6/25) = 0.999986475322320
  < 1 < 1.00016348195976 = B(119, 1/4) (exakte Brüche, 30 Stellen);
  C2/C3 Wolfram = SymPy bei 1/4 (diff 2,0e-15) und 6/25 (diff 0,0);
  C4a **B(119, 13/54) = 1.00000007538143 > 1** — mit C1 folgt
  ε* ∈ (6/25, 13/54) = (0.24, 0.2407407) ⊇ 0.240736559995722, der
  Vorhersagewert 1 + 7,4e-8 wurde exakt getroffen; C4b Wolfram = SymPy
  bei 13/54 (diff 1,16e-9 ≤ 5e-9 — genau der gemessene
  Signifikanz-Boden); C5 SymPy |B(119, ε*) − 1| = 1,8e-15. Damit hängt
  der k811-Befund an drei Implementierungen (Python-Floats, SymPy dps 30,
  Wolfram-API).
- **Parser-Lektionen der vierten Runde (alle gemessen, Diagnoseketten in
  `diag_*.py`):** (a) Zahlenliterale brechen im Summen-Kontext ab **19
  Zeichen** — 768822847/108000000 (19 Z.) failt schon bei n=5, während
  177420657/25000000 (18 Z., 9-stelliger Zähler!) bis n=119 mit 30
  Stellen läuft; Dezimale ab 18 Ziffern failen, 17 laufen; unreduzierte
  20-Zeichen-Brüche (5964021900/800000000) failen ebenfalls. (b)
  Rechenausdrücke in m-Position brechen über Triviallänge („7+1/8" OK,
  26+ Zeichen failen — τ-Formelgestalt, Produktform, exakte Identität
  m119 = m120 − ε/4); llm-api-Endpunkt: cannot_interpret. (c)
  Signifikanzarithmetik: Output-Präzision folgt der Eingabe — Bruch → 30
  Stellen, 17-stelliges Dezimal → bei n=119 nur ~10; **Dezimal-
  Zwischenwerte in der Kombinations-Query kollabieren (B = „1.")** —
  niederpraezise Werte (≤ 17 s.f.) kommen deshalb als exakte Brüche in
  die Combo, 30-stellige als Dezimale (~65-stellige Brüche failen in
  Combos reproduzierbar). (d) Konsequenz: `m_wl()` wählt Bruch (≤ 18 Z.)
  oder 17-stelliges exaktes Dezimal; ε* selbst ist nicht direkt
  übergebbar (15-stellige Literale) — Wurzel-Lokalisierung über den
  kurzen Kettenbruch 13/54 (4,2e-6 über ε*); Kombinations-Queries
  laufen mit Retry (3 Versuche), da sie gelegentlich flackieren.

- **Fünfte Runde — k812/k813-Querverifikation der Ziel-Füllstands-Anker:
  10/10 PASS** (`wolfram_check5_zielfuellung.py`, Protokoll
  `run/wolfram_check5_zielfuellung_out.txt`): alle vier Anker
  g_n = B(n, 4γ_L/(n+τ)) von Wolfram nachgerechnet (Split-Architektur:
  S1/S2/AB je eigene Query, Combo mit Bruch-Regel) — **g_119 =
  0.988402570194366** (diff 7,6e-11, k812 V1a), **g_630 = 0.997520970896266**
  (diff 6,7e-10), **g_1250 = 0.998723175626758** (diff 1,2e-6 — größter
  Stützpunkt des k813-Rate-Fits), **g_5 (trunkiert, ε = ε*_b) =
  0.904131169705072** (diff 9,9e-8, k813 V1b); dazu γ_L in Wolfram auf 30
  Stellen (1.86470107120558682144151826995, diff 3e-15) und die
  Eintritts-Identität m_(n+1) = ε/ω_(n+1) je Anker (≤ 2,7e-51). Damit hängt
  die Ziel-Routen-Kette (k811 ε*, k812 Supremum, k813 Asymptotik) an drei
  Implementierungen (dokumentierter Sollwert, SymPy dps 50, Wolfram-API).
  Near-zero-det bei k = n (analytisch det = 0 am Zweigrand): der S2-Output
  trägt |Im| ≤ 2e-8 — der Realteil ist davon unberührt (Abweichung geht
  zweiter Ordnung ein), geparst und dokumentiert.
- **Parser-Lehre der fünften Runde (Längenhypothese, gemessen in
  `diag_check5*.py`):** die check4-Lektionen (a) und (b) sind Schatten
  EINER Grenze — die **Query-Gesamtlänge im Sum-Kontext liegt bei ~200
  Zeichen** (Proben: 194/196/200 Zeichen OK, 205 FAIL; parsetiming ~0,002
  bei sofortiger Verwerfung). Zwei Sums in einer Query (ab ~369 Zeichen)
  failen, in-query-ε²-Ausdrücke (226) failen, voll substituierte exakte
  Summanden (292–544) failen — alles Länge. Der **Cosh-Ausdruck im
  m-Slot läuft** und liefert 30 Stellen (F4: `Cosh[2*61753/100000]`,
  20 Zeichen) — aber die exakten Pfad-Summanden überschreiten das Budget;
  der exakte Pfad (1e-12) bleibt Folgearbeit (kürzere exakte Formulierung
  oder CAG-Freischaltung). Bewährte Architektur: SPLIT-Queries (je ≤ ~200
  Zeichen) + Combo mit Bruch-Regel; Literale m 15 s.f. / ε² 12 s.f. mit
  lokal gemessener Rundungssystematik (|δg| ≤ 3,7e-13, vernachlässigbar).

### Präzisionsfalle (gemessen)

W|A rundet `N[expr, k]` auf die **signifikanten Stellen der Eingabe**:
`0.617530` (6 s.f.) ergibt nur `1.8647` statt 15 Stellen. Konstanten deshalb
immer als **exakte Brüche** senden (`61753/100000`).

### Key-Hygiene

Der AppID liegt NUR in der Benutzer-Umgebungsvariable `WOLFRAM_APP_ID`
(Registry `HKCU\Environment`); er wird nie ausgegeben, nie in Dateien oder
das Repository geschrieben. Neue Prozesse erben Benutzer-Env-Variablen erst
nach Neuanmeldung — der Lese-Weg im Skript greift daher per PowerShell auf
den User-Scope zu (`[Environment]::GetEnvironmentVariable(...,'User')`).

### Nutzung / Erweiterung

```bash
python tools/wolfram-mcp/wolfram_wa_check.py
```

Neue Merkzettel-Posten: Eintrag in `CHECKS` (Name, W|A-Input mit exakten
Brüchen, dokumentierter Sollwert, Toleranz), Lauf, Output nach
`run/wolfram_check<N>_out.txt`, commitieren. Rate-Limits des Free-Tiers
sind für Dutzende Calls unkritisch.

## AKTUELLER BLOCKER: Aktivierung (Stand 10.12.2026) — NUR NOCH LOKAL RELEVANT

Die Wolfram Engine 15.0 ist **nicht aktiviert**; es existiert noch keine
Lizenzdatei (weder `%ProgramData%\Mathematica\Licensing` noch
`%APPDATA%\Mathematica\Licensing`). Bisher gescheiterte Wege: Container
(wolfram-engine), Desktop-Varianten, `wolframscript -activate` — alle aus
derselben Ursache.

### Diagnose (10.12.2026, endgültig — mit pktmon-Paketnachweis)

Die Fehlermeldung „Could not connect to https://www.wolframcloud.com/" ist
IRREFÜHREND. Der Paketschniffer (pktmon, UDP 53 + TCP 443) zeigt den wahren
Ablauf von `wolframscript -authenticate` (mit fingierten Zugangsdaten getestet,
keine echten Credentials im Spiel):

1. WolframScript fragt DNS nach **`user.wolfram.com`** (16× A?-Query, TXID 2767)
   — NIEMALS www.wolframcloud.com.
2. Die Fritz!Box antwortet korrekt: `CNAME user.wolfram.com.cdn.cloudflare.net.,
   A 172.67.204.150, A 104.21.93.49`.
3. TCP zu 172.67.204.150:443 läuft komplett: 8× SYN, 4× SYN-ACK, 44 Datenpakete,
   12× FIN — Handshake und TLS-Dialog finden statt.
4. TLS-Verifikation mit Wolframs eigenem Bundle
   (`Wolfram Engine\15.0\SystemFiles\Components\CURLLinkResources\cacert.pem`):
   `Verify return code: 0 (ok)`. Zertifikat: CN=user.wolfram.com, Issuer
   Let's Encrypt YE2 (notBefore 8.11.2026).
5. TROTZDEM bricht WolframScript sofort ab mit „Could not connect".

Widerlegte Hypothesen (jeweils gemessen): Proxy (keiner gesetzt, WinHTTP direct),
Firewall-Regeln gegen Wolfram (keine), AV blockiert (nur Defender, blockt
ausgehend nicht), IPv6/Teredo (KURZ frappierend: keine echte IPv6-Anbindung, nur
Teredo-Tunnel; ABER: kein IPv6-Paket im Wolfram-Trace, und die
Prefixpolicy-Änderung ::ffff:0:0/96 46 4 änderte nichts), TLS-Root fehlt
(Verify ok), DNS falsch (Antwort korrekt).

Diagnose: WolframScript 1.14.0 (Stand Anfang 2025) hängt an der LEGACY-
Authentifizierungsinfrastruktur — `user.wolfram.com` antwortet heute 302
(Weiterleitung, curl beweist: Service lebt hinter Cloudflare), der alte Host
`activate.wolfram.com` ist global NXDOMAIN (auch via 8.8.8.8/1.1.1.1). Die
Auth-Logik von 1.14.0 kommt mit der Migration nicht klar und wirft einen
generischen Verbindungsfehler mit falscher URL.

### Aktivierungsweg (Stand 10.12.2026)

**Wolfram Engine auf 15.0.1 bringen** (aktuelles Patch-Release; über der
installierten 15.0): Download über https://www.wolfram.com/engine/ mit der
Wolfram-ID, Installer überschreibt 15.0 und bringt neues WolframScript mit
aktuellem Auth-Flow. Die Aktivierung (Wolfram-ID-Passwort bzw.
Aktivierungsschlüssel aus
https://www.wolframcloud.com/users/user-current/activationkeys) ist
Nutzerinteraktion — Zugangsdaten werden nie durch Agenten eingetippt.
Hinweise: 2 freie Aktivierungen pro Wolfram-ID; laufende Kernel beenden.

Kontrolle danach: `wolframscript -code "1+1"` → `2`; im MCP-Server zeigt
`wolfram_status`/`wolfram_eval` den Erfolg sofort. Der Server selbst braucht
keine Änderung.

Zusatzmessungen 10.12.2026 (Domainlage): activate.wolfram.com NXDOMAIN (global),
activate.wolframcloud.com → 140.177.50.65 (403 am Root, Dienst vorhanden),
account.wolfram.com → 140.177.52.200, cloudlm-api/cloudlm.wolfram.com →
140.177.8.234 (404 am Root, Dienst vorhanden), wolframcdn.com → 301,
user.wolfram.com → Cloudflare 172.67.204.150/104.21.93.49 (302). Alle
offiziellen Endpunkte (Support 12409: wolfram.com, wolframcloud.com,
wolframalpha.com, wolframcdn.com, wolfr.am, cloudlm-*) sind erreichbar.

### Zerlegung im Docker-Image (10.12.2026) — Verdrahtung kartiert, Patch-Weg geprüft

Container-Struktur (identisch zum Host): Kernel **15.0.0**, WolframScript
**1.14.0**, gleiche Config-Keys, leere Config. Alle Stellen mit
`user.wolfram.com` im Image:

- `/usr/bin/wolframscript` (ELF; URLs darin NICHT als Klartext — Logik liegt
  woanders)
- `WolframEngine/15.0/SystemFiles/Kernel/Binaries/Linux-x86-64/wolframscript`
  (zweites Binary, mit URL)
- `SystemFiles/Activation/Linux-x86-64/reqpwd.exe` (Aktivierungshelfer)
- `SystemFiles/Links/CloudObject/Kernel/CloudConnectAuthentication.m`
  (**WL-Quellcode, editierbar!**) — enthalt die URL-Logik:
  `makeAuthURL[Alternatives@@prdServers] := "https://user.wolfram.com/oauth/access_token"`
  und den Fallback `automaticAuthURL[base_String] := base <> "/oauth/access_token"`
- `libWolframEngine.so`, `ProductSelector.mx`, FrontEnd-Dialoge (.nb)

Experimente im (ephemeralen, root-)Container:

1. `.m`-Patch (`user.wolfram.com` → `user.wolframcloud.com`, 2 Stellen):
   Verhalten von `-authenticate` UNVERÄNDERT — wolframscript nutzt für
   `-authenticate` seine Binary-Pfade, nicht die `.m` (die dient dem
   Kernel-seitigen CloudConnect).
2. Ziel-Endpunkt **`user.wolframcloud.com`** LEBT (140.177.50.65, Wolfram-
   Rechenzentrum — NICHT Cloudflare) und ist der mutmaßliche Nachfolger im
   `automaticAuthURL`-Muster (`base + "/oauth/access_token"`), antwortet aber
   **403 auf GET und POST** (auch mit `WolframScript/1.14.0`-UA) — Endpunkt
   vorhanden, aber für externe Clients gesperrt bzw. erwartet etwas anderes.
3. Binary-Patch unmöglich: Stringlänge fix („user.wolfram.com" = 16 Zeichen),
   kein gleichlanger lebender Ersatz (`auth.wolfram.com` existiert nicht mehr).
4. Version-Update im Image: Hub hält bei 15.0/1.14.0; neueres Standalone-
   WolframScript nur hinter account.wolfram.com-Login (Nutzer-Download).

**Konsequenz:** Der Host-Weg bleibt — entweder WolframScript-Standalone-
Installer von https://account.wolfram.com/products/downloads/wolframscript
(klein, nutzt die bestehende Engine 15.0, bringt den neuen Auth-Flow) oder
das Engine-Update 15.0.1, oder Wolfram-Support mit der Trace-Diagnose.

### Zerlegung der Installation (10.12.2026) — Server-Umstellung unmöglich

Auf Nutzerwunsch wurde die Installation auf Umstellungsmöglichkeiten des
Auth-Servers hin zerlegt. Befunde:

- **WolframScript-Konfiguration** (`%APPDATA%\Wolfram\WolframScript\
  WolframScript.conf`, lesbar/schreibbar via `wolframscript -configure`):
  Keys `WOLFRAMSCRIPT_KERNELPATH`, `WOLFRAMSCRIPT_CLOUDBASE` (Standard
  `https://www.wolframcloud.com`), `WOLFRAMSCRIPT_AUTHENTICATIONPATH`,
  `WOLFRAMSCRIPT_CLOUDLICENSESERVER` (leer = Legacy-Default). Experiment:
  `WOLFRAMSCRIPT_CLOUDLICENSESERVER=https://activate.wolframcloud.com`
  gesetzt → `-authenticate`-Verhalten UNVERÄNDERT (weiterhin user.wolfram.com);
  Konfiguration danach auf Original zurückgesetzt (Backup `.conf.bak`).
- **Registry**: keine Wolfram-Keys unter HKLM/HKCU `\SOFTWARE\Wolfram Research`
  — die URLs liegen nicht in der Registry.
- **Binary** (`wolframscript.exe`, beide Installationen identisch): URLs im
  Klartext, u. a. `https://user.wolfram.com/oauth/access_token` (der
  `-authenticate`-Endpunkt) sowie test-/devel-Varianten und die
  Activation-Keys-URL. Kein konfigurierbarer Platzhalter für den Host.
- **`-activate <KEY>` wird in 1.14.0 NICHT als Argument unterstützt** —
  getestet mit Fiktiv-Key: er fragt trotzdem Wolfram-ID + Passwort (der
  Key-Flow existiert erst in neueren WolframScript-Versionen).
- **Die Legacy-OAuth-API ist abgeschaltet, nicht umgezogen**: POST
  `/oauth/access_token` → bei user.wolfram.com (Cloudflare) hängt die Anfrage
  (Origin antwortet nicht, curl 000), am account-Server mit vHost
  user.wolfram.com → 500, bei account.wolfram.com kommt nur die UI-Shell
  (HTML der „Wolfram Account"-SPA, kein Token-Endpoint), bei
  www/api.wolframcloud.com → 404. Es gibt keinen Host, der die alte API noch
  bedient — damit scheitern Binary-Patch (kein gleichlanger, kompatibler
  Ersatzhost) und hosts-Umleitung (kein Ziel für die alte API).

**Konsequenz:** Eine Umstellung der installierten Version 1.14.0/15.0 ist
nicht möglich — der einzige Weg ist das Update auf **Wolfram Engine 15.0.1**
(neues WolframScript, neuer Auth-Flow), siehe oben.

### Docker-Image (10.12.2026 geprüft)

Container `wolfram-engine` (Image `wolframresearch/wolframengine:latest`,
12.7 GB, gebaut 2026-06-12, Ubuntu 24.04, Build 13627825): enthält
**WolframScript 1.14.0 for Linux** — exakt dieselbe Version wie der Host,
daher dasselbe Legacy-Auth-Problem. Docker Hub: `latest`/`15.0` zuletzt
gepusht 2026-06-22; **kein 15.0.1-Image**. Die offizielle Revision-History
listet 15.0.1, die Free-Engine-Seite sagt aber „version 15.0" — ob der
Free-Engine-Download inzwischen 15.0.1 ausliefert, zeigt erst der Installer
selbst. Falls weiterhin 15.0: trifft das Problem ALLE Free-Engine-Nutzer,
Weg ist dann Wolfram-Support (mit der Trace-Diagnose oben) oder Warten.
Ein Docker-Pull bringt nichts, solange Hub 15.0/1.14.0 ausliefert.

### Forenlage (10.12.2026)

Zu Engine-Aktivierungsproblemen existieren Foreneinträge; die NXDOMAIN-Wurzel
von `activate.wolfram.com` ist dort NICHT dokumentiert (Suchmaschinenlage:
„no widespread confirmation that activate.wolfram.com itself is permanently
down") — der DNS-Befund oben ist damit eigener Messwert, kein Zitat.

- Mathematica StackExchange: „The Wolfram Kernel must be activated for
  WolframScript to use it" (198822), „WolframScript fails to activate"
  (236043), „Activation asks for activation key instead of login" (258750),
  „Wolfram Engine deactivated itself?" (312623).
- Wolfram Community: „Issue activating Wolfram Engine on Windows" (1803365).
- Wolfram Support: „How do I activate if my product cannot connect to the
  activation server?" (75569).

Foren-Lösungen, die direkt auf uns passen: Aktivierungsschlüssel aus
https://www.wolframcloud.com/users/user-current/activationkeys ; Engine-App
direkt starten (nicht nur wolframscript); dieselbe Wolfram-ID wie beim
Download und AGB unter wolfram.com/engine/free-license akzeptiert;
2-Aktivierungen-Limit der Free Engine beachten.

### Historischer Aktivierungsversuch (vor der 15.0.1-Diagnose, verworfen)

`wolframscript -activate` auf Version 15.0/1.14.0 scheiterte mehrfach (Container,
Desktop, Host-Terminal) — Ursache siehe Diagnose oben: der Legacy-Auth-Flow von
1.14.0 kommt mit der migrierten Infrastruktur nicht klar; die Meldung nennt eine
falsche URL. Nach dem 15.0.1-Update gilt wieder der normale Weg:
`wolframscript -activate` (interaktiv, gleicher Benutzer) bzw.
`wolframscript -activate <AKTIVIERUNGSSCHLUESSEL>`; 2 freie Aktivierungen pro
Wolfram-ID beachten.

## Historie

Ursprünglich gebaut (Dezember 2026), um Wolfram-Rechnungen des Quantum-Sphera-
Projekts (η-Konstanten, Deckel-Hierarchien, k80x-Prüfungen) unabhängig vom
eigenen numerischen Harness gegen ein CAS zu prüfen. Der Umweg über ChatGPT
(„ChatGPT soll mit seinem eigenen Wolfram rechnen“) wurde verworfen; dieser
Server macht Wolfram direkt als Werkzeug zugreifbar.
