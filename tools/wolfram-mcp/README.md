# wolfram-mcp

Minimaler Wolfram-MCP-Server (stdio, Newline-delimited JSON-RPC 2.0, nur
Standardbibliothek). Stellt Wolfram-Language-Auswertung als MCP-Werkzeug bereit,
damit MCP-Clients (Vibe, Codex) Wolfram-Rechnungen direkt fahren können — ohne
Zwischenweg über ChatGPT, Docker oder Wolfram Cloud.

## Werkzeuge

| Werkzeug         | Zweck |
|------------------|-------|
| `wolfram_eval`   | Wolfram-Language-Code über lokales wolframscript auswerten; gibt stdout zurück. |
| `wolfram_status` | Billiger Check: existiert wolframscript, ist die Engine aktiviert (läuft `wolframscript -version`). |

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
  | python wolfram_mcp_server.py
```

Getestet 2026-12-10: initialize ✓, tools/list ✓ (2 Werkzeuge), tools/call ✓ —
`wolfram_status` meldet `ready` (WolframScript 1.14.0, Engine 15.0 vorhanden),
`wolfram_eval` meldet sauber `not_activated`.

## AKTUELLER BLOCKER: Aktivierung (Stand 10.12.2026)

Die Wolfram Engine 15.0 ist **nicht aktiviert**; es existiert noch keine
Lizenzdatei (weder `%ProgramData%\Mathematica\Licensing` noch
`%APPDATA%\Mathematica\Licensing`). Bisher gescheiterte Wege: Container
(wolfram-engine), Desktop-Varianten, `wolframscript -activate` — alle aus
derselben Ursache.

### Diagnose (10.12.2026, gemessen)

- `https://activate.wolfram.com` → **NXDOMAIN** — nicht nur lokal (Fritz!Box),
  sondern auch über Google-DNS (8.8.8.8) und Cloudflare (1.1.1.1): der Host
  existiert global nicht (mehr). Die installierte Engine 15.0 / WolframScript
  1.14.0 verweist damit auf einen toten Aktivierungsendpunkt.
- **Gegenprobe (10.12.2026):** `activate.wolframcloud.com` löst auf
  (140.177.50.65, Wolfram-IP-Block 140.177.x; HTTPS am Root → 403, Dienst
  vorhanden), `www.wolfram.com` → 140.177.52.200. Plausible Lesart:
  Domänenmigration; alte Installationen hängen am Migrationsrest.
  WolframScript 1.14.0 `-help` sagt selbst: „Activate the Wolfram Engine
  through the cloud or with a key" — zusätzlich existiert
  `-entitlement ID` (on-demand licensing).
- `https://www.wolframcloud.com` → 200 (erreichbar), `api.wolframalpha.com`
  → erreichbar. Es ist also KEIN allgemeines Netz-, Proxy- oder Firewall-
  problem; die Aktivierungsdomäne ist der einzige Ausfall.
- Kein hosts-Eintrag, keine Proxy-Variablen, keine laufenden
  WolframKernel-Prozesse.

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

### Aktivierungsweg (einmalig, interaktiv — vom Nutzer)

Wolfram-ID-Passwort und Aktivierungsschlüssel sind Nutzergeheimnisse und
werden nicht durch Agenten eingetippt:

1. In einem normalen Terminal (gleicher Benutzer):
   `wolframscript -activate`
   — oder mit Schlüssel aus https://user.wolfram.com:
   `wolframscript -activate <AKTIVIERUNGSSCHLUESSEL>`.
2. Hinweise: Die kostenlose Engine erlaubt nur **2 Aktivierungen pro
   Wolfram-ID** (ggf. alte Maschine deaktivieren); laufende Kernel beenden;
   bei Bedarf Engine-Update von https://www.wolfram.com/engine/ laden (neuere
   Builds nutzen vermutlich einen gültigen Aktivierungsendpunkt).
3. Danach Kontrolle: `wolframscript -code "1+1"` → `2`. Der MCP-Server
   braucht keine Änderung; `wolfram_status`/`wolfram_eval` zeigen den
   Erfolg sofort an.

## Historie

Ursprünglich gebaut (Dezember 2026), um Wolfram-Rechnungen des Quantum-Sphera-
Projekts (η-Konstanten, Deckel-Hierarchien, k80x-Prüfungen) unabhängig vom
eigenen numerischen Harness gegen ein CAS zu prüfen. Der Umweg über ChatGPT
(„ChatGPT soll mit seinem eigenen Wolfram rechnen“) wurde verworfen; dieser
Server macht Wolfram direkt als Werkzeug zugreifbar.
