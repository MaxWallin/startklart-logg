# 626 - Steg 0 backup: kartlaggning av vad som bara finns pa Macen

Specstorlek: 1840 bytes (OK).
Branch: main. Git status: ren.
Diskfritt: 25 GiB (OK, > 2 GB).

## AWX - inventering

### AWX.1 - repo /Users/max/StartKlart, otrackat/ignorerat per toppmapp

Otrackade **icke-ignorerade** filer: 0 (git ls-files --others --exclude-standard).
Alla "extra" filer ar ignorerade enligt .gitignore.

```
# Antal ignorerade filer per toppmapp (git ls-files --others --ignored --exclude-standard)
14540 output
14433 startklart (allt under startklart/data/byggnad_*, fi_* + __pycache__)
 9749 .venv
 9733 venv
  745 tests
  632 .playwright
  452 inbox
  275 config
  131 scripts
   27 logs
    5 .pytest_cache
    2 lokal_hemligt
    1 .env
```

```
# Storlek per ignorerad toppmapp
3.5G	output
2.2G	startklart          (varav 734M = startklart/data/byggnad_*, fi_*)
 565M	inbox
 508M	data                (varav 48K data/regler i git; resten ignorerat)
 426M	.venv
 370M	venv
  15M	.playwright
 5.0M	logs
 372K	.pytest_cache
 8.0K	lokal_hemligt
 575B	.env
```

```
# output/ undermappar (storsta forst)
1.3G	output/korningar     (540 sessionsmappar: 120..626)
1.1G	output/produktinfo
 55M	output/mock_mejl
 23M	output/regression_e2e
 12M	output/ko            (bevakare.log, vakt.log, launchd.log, 500+ sessionsmappar)
 12M	output/dop
6.9M	output/granskning
6.9M	output/spec          (promptfiler per session)
6.9M	output/natdiagnos
 868K	output/docs
 796K	output/mockups
 276K	output/arkiv
 136K	output/natt          (nattkorningens output)
 128K	output/regression
  72K	output/spar
  56K	output/granskning_regel
  24K	output/regelexpert
  12K	output/pilotklart
  12K	output/arkiv_sessionsskript
```

```
# .gitignore rader (forkortat)
.env
*.key
*.pem
__pycache__/
*.pyc *.pyo *.pyd
.Python
*.egg-info/
.venv/ venv/ env/
/data/*              (men !/data/regler/)
output/
.DS_Store Thumbs.db __MACOSX/
.vscode/ .idea/ *.swp *.swo
*.log logs/server.log.*
/inbox/
tests/fixtures/dop_pdfs/
.playwright/
config/playwright_mcp.json
docs/screenshots/
.claude/scheduled_tasks.lock
lokal_hemligt/
startklart/data/byggnad_*/
startklart/data/fi_*/
```

Status: OK.

### AWX.2 - utanfor repot (launchd, Python)

```
# ~/Library/LaunchAgents/ai.startklart.*.plist
ai.startklart.ko.plist     -> /usr/local/bin/python3 /Users/max/startklart/scripts/ko/bevakare.py
                              StartInterval 60 s, WorkingDirectory /Users/max/startklart
                              StandardOut/Err: output/ko/launchd.log
ai.startklart.vakt.plist   -> /usr/local/bin/python3 /Users/max/startklart/scripts/ko/vakt.py
                              StartInterval 60 s, WorkingDirectory /Users/max/startklart
                              StandardOut/Err: output/ko/vakt_launchd.log
ai.startklart.vaken.plist  -> /usr/bin/caffeinate -s (halla system vaket)
                              RunAtLoad + KeepAlive
                              StandardOut/Err: output/ko/vaken_launchd.log
```

Noteras: plistarna refererar `/Users/max/startklart/` (versalfel) - fungerar pa case-insensitive APFS men ar **inte** portabel till case-sensitive FS.

```
# Python
Python 3.14.4 (/usr/local/bin/python3)
```

pip freeze: 84 paket sparade i `output/korningar/626/pip_freeze.txt`.

Status: OK.

### AWX.3 - hemligheter (bara filnamn + variabelnamn, aldrig varden)

```
# /Users/max/StartKlart/.env (575 bytes) - variabelnamn pa radnummer
1:LM_CLIENT_ID
2:LM_CLIENT_SECRET
3:NEON_DATABASE_URL
4:R2_ENDPOINT
5:R2_ACCESS_KEY_ID
6:R2_SECRET_ACCESS_KEY
7:R2_BUCKET
8:CF_EMAIL_TOKEN
```

```
# /Users/max/StartKlart/.env.example (checkad in; bara radnummer + namn)
 2:LM_CLIENT_ID
 3:LM_CLIENT_SECRET
 6:NEON_DATABASE_URL
 8:DB_POOL_TIMEOUT
11:R2_ACCOUNT_ID
12:R2_ACCESS_KEY_ID
13:R2_SECRET_ACCESS_KEY
14:R2_BUCKET
15:R2_ENDPOINT
18:STORAGE_BACKEND
22:CF_EMAIL_TOKEN
24:MEJL_AKTIV
25:MEJL_FRAN
26:MEJL_MAX_BYTES
27:MEJL_LANK_DAGAR
28:MEJL_MAX_PER_ARENDE
29:MEJL_MAX_PER_DYGN
30:VILLKOR_VERSION
33:ADMIN_TOKEN
34:DOP_JSONL_PATH
35:DOP_PDF_DIR
```

```
# /Users/max/StartKlart/lokal_hemligt/ (ignored)
cookies.txt       131 bytes (BankID/e-tjanst-cookies lokalt for e2e)
pilotkod_e2e.txt   13 bytes (pilotkoder)
```

Finns ocksa pa servern (enligt CLAUDE.md "Produktion" + docs/ref): `/opt/startklart-secrets/mejl.env` pa VPS. Pastaende ur docs, ingen ssh-kontroll gjord.

Inga andra filer matchade API_KEY|TOKEN|SECRET|PASSWORD|BEARER|NEON|R2_ utanfor .env/.env.example.

Status: OK.

### AWX.4 - data som inte kan aterskapas

```
# output/ (3.5G, ej i git, ej aterskapbar - historia + beslut)
- output/ARBETSSATT.md, output/STRATEGI.md          (strategi/arbetssatt)
- output/beslutslogg.md                              (central beslutslogg)
- output/spec/                                       (6.9M, 400+ promptfiler per session)
- output/korningar/                                  (1.3G, 540 sessionsmappar med rapporter/logg)
- output/natt/                                       (nattkorningens rapporter)
- output/docs/, output/mockups/, output/produktinfo/
- output/ko/*.log, OMSTART_*.klar, 500+ session-ko-mappar
```

```
# data/ (508M total, delvis ersattbart)
- data/regler/ (48K)                 ** TRACKAD i git - A **
- data/produkt_modeller_lokal.json (24K)  - cache, aterskapbar
- data/byggnad_0115..0188 (86M)      - GPKG, delvis kan hamtas igen fran Lantmateriet
- data/fi_0115..0188 (415M)          - Fastighetsindelning, kan hamtas igen
- data/storage/, topo50_*/, fi_9999/ - tomma
```

```
# inbox/ (565M, ej i git)
- inbox/dop/ (549M)                  - DoP-PDF:er + JSONL fran tillverkare, delvis aterskapbart
                                       men URL:er/avtal med tillverkare kan andras
- inbox/kommun/ (7.6M)               - skordad kommundata
- inbox/e2e/ (6.3M), regler/ (1.8M), vikt/ (52K)
- inbox/anvisning_granskning.jsonl 0B
```

```
# startklart/data/ (734M, ignored via .gitignore)
- byggnad_0115..0123... + fi_*       - lokal serverdata, aterskapbar
```

```
# Neon-migrationer
migrations/001_produktregister.sql
migrations/002_dop_standard.sql
migrations/003_varumarke.sql
migrations/004_mejl_utskick.sql
migrations/005_pilotkod.sql
migrations/006_doktyp_produktblad.sql
(alla 6 TRACKADE i git - A)
```

```
# R2 / lagring for DoP-PDF
Original pa tva stallen:
- R2-bucket (remote, STORAGE_BACKEND=r2 i produktion, EU-endpoint)
- inbox/dop/ (lokalt - 549M, kalla for ladda_upp_dop_r2.py)
Databastabellen 'dokument' pekar via storage_key=dop/{sha256}.pdf.
```

```
# docs/ (16M, mest tracked, undantag)
- docs/screenshots/ 2.0M (ignored)
- docs/ref/ 332K (tracked)
- docs/regler/ 12M (tracked - regelkallor)
- docs/pipeline.log (ignored - *.log)

# tests/fixtures/dop_pdfs 8.3M (ignored - manufacturer DoP PDFs)
```

Status: OK.

### AWX.5 - klassning A-E

**klass A - redan i git/GitHub** (branch main, remote origin):
- startklart/ (kod, 2.2G inkl. ignored byggnad_*/fi_*)
- tests/, scripts/, src/, static/
- docs/ref/, docs/regler/, docs/gdpr/, docs/os/, docs/*.md (utom screenshots/ och *.log)
- migrations/ (alla 6 .sql)
- config/kommun_register.csv, config/testfastigheter.csv, config/playwright_origins_bas.txt
- data/regler/
- CLAUDE.md, STATUS.md, .env.example, .gitignore, requirements*.txt, pyproject.toml m.fl.

**klass B - maste till GitHub (ingen hemlighet, < 100 MB)**:
- output/ARBETSSATT.md, output/STRATEGI.md, output/beslutslogg.md
- output/spec/ (6.9M, 400+ promptfiler)
- output/natt/ (136K)
- output/docs/ (868K)
- output/arkiv/, output/arkiv_sessionsskript/ (288K)
- output/mockups/ (796K)
- docs/screenshots/ (2.0M)
- ~/Library/LaunchAgents/ai.startklart.*.plist (3 sma XML-filer)
- output/korningar/626/rapport.md + pip_freeze.txt (denna sessions resultat)
- docs/pipeline.log om sjalv-logg behovs for felsokning

**klass C - hemlighet -> GitHub Secrets (eller lokal keystore)**:
- .env variabler: LM_CLIENT_ID, LM_CLIENT_SECRET, NEON_DATABASE_URL, R2_ENDPOINT, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET, CF_EMAIL_TOKEN
- lokal_hemligt/cookies.txt (131 B), lokal_hemligt/pilotkod_e2e.txt (13 B)

**klass D - cache/aterskapbar (ingen backup)**:
- .venv/ (426M) + venv/ (370M duplikat, gammalt; foreslas raderas)
- .pytest_cache/ (372K)
- .playwright/ (15M, profil + extensions)
- logs/ (5M, server.log + rotations)
- data/byggnad_*/ + data/fi_*/ + data/topo50_*/ (508M lokal GPKG/ortofoto, kan hamtas igen)
- data/produkt_modeller_lokal.json (24K, cache)
- startklart/data/byggnad_*/ + startklart/data/fi_*/ (734M, lokal serverdata)
- data/storage/ (tom, byggs av tester)
- startklart/**/__pycache__/

**klass E - for stort for git (annan lagring)**:
- output/korningar/ (1.3G, 540 sessioner) -> foreslas separat privat repo eller R2
- output/produktinfo/ (1.1G) -> R2 eller eget repo
- output/mock_mejl/ (55M) -> delvis aterskapbart, kan lamnas lokalt
- output/regression_e2e/ (23M) -> kan lamnas eller till eget repo
- output/ko/ (12M, mest sessions-kostatus + loggar) -> gallra >60 d, resten backupas
- output/dop/, output/granskning/ (12M+6.7M) -> eget repo
- inbox/dop/ (549M) -> R2 (produktionens egen lagring + sha256-dedup)
- tests/fixtures/dop_pdfs (8.3M) -> OK for git-lfs eller eget repo

Status: OK.

## AWY - forslag och avslut

### Samlad tabell (grupp / sokvag / storlek / klass / atgard)

| Grupp | Sokvag | Storlek | Klass | Atgard |
|---|---|---|---|---|
| Kod (allt tracked) | /Users/max/StartKlart (tracked) | ~16M netto | A | Pusha redan till `origin main` som idag |
| Strategi+beslut | output/{ARBETSSATT,STRATEGI}.md, beslutslogg.md | ~300K | B | Push nattlig till privat repo `startklart-logg` |
| Sessionsprompter | output/spec/ | 6.9M | B | Push nattlig till `startklart-logg` |
| Nattkorningar | output/natt/ | 136K | B | Push nattlig till `startklart-logg` |
| Docs-utkast | output/docs/, output/mockups/ | 1.7M | B | Push nattlig till `startklart-logg` |
| Skarmdumpar | docs/screenshots/ | 2.0M | B | Push nattlig till `startklart-logg` |
| LaunchAgents | ~/Library/LaunchAgents/ai.startklart.*.plist | ~4K | B | Komplement i `scripts/launchd/` i huvudrepot |
| Pip freeze + Python | output/korningar/626/pip_freeze.txt | 2K | B | Lagg som `requirements-frysta.txt` eller halla lokal |
| Hemligheter | .env, lokal_hemligt/* | 752B | C | Till GitHub Secrets (ALDRIG i publikt repo) |
| Venv (dubbel) | .venv/, venv/ | 796M | D | Ingen backup. Foreslag: radera `venv/` (gammalt dupl.) |
| Playwright-profil | .playwright/ | 15M | D | Ingen backup (regenereras) |
| Lokal cache | logs/, .pytest_cache/, data/produkt_modeller_lokal.json | 5.4M | D | Ingen backup |
| GPKG + ortofoto (data) | data/byggnad_*, data/fi_*, startklart/data/byggnad_*, fi_* | 1.2G | D | Ingen backup (hamtas igen fran Lantmateriet) |
| Sessionsrapporter | output/korningar/ | 1.3G | E | **Egen privat repo** eller R2-mapp `logg/korningar/` (sha-dedup) |
| Produktinfo | output/produktinfo/ | 1.1G | E | R2-mapp eller eget repo `startklart-produktinfo` |
| Mock-mejl | output/mock_mejl/ | 55M | E | Behall lokalt, aterskapas vid e2e |
| Regression-e2e | output/regression_e2e/ | 23M | E | Eget repo eller R2 |
| Ko-logg | output/ko/ | 12M | E | Gallra sessioner > 60 d, resten till `startklart-logg` |
| DoP-arbete | output/dop/, output/granskning/, output/natdiagnos/ | 26M | E | Eget repo eller R2 |
| DoP-PDF original | inbox/dop/ | 549M | E | R2 (ladda_upp_dop_r2.py) + sha256 i Neon |
| Testfixturer DoP | tests/fixtures/dop_pdfs/ | 8.3M | E | git-lfs eller eget repo `startklart-fixtures` |

### Forslag pa backupstruktur

**klass B - privat GitHub-repo `startklart-logg`** (uppskattad total ~12 MB):
```
startklart-logg/
  ARBETSSATT.md
  STRATEGI.md
  beslutslogg.md
  spec/                     (output/spec/ - sessionsprompter)
  natt/                     (output/natt/ - nattkorningar)
  docs/                     (output/docs/)
  mockups/                  (output/mockups/)
  screenshots/              (docs/screenshots/ eller symlank)
  ko-logg/                  (gallrad output/ko/, bara aktuellt + senaste 60 d)
  launchd/                  (plistarna fran ~/Library/LaunchAgents)
  pip_freeze.txt
```

Push nattligt via script i `scripts/natt/push_logg.sh` (lagg till session). Commit-meddelande: `logg: <ISO-datum> session <N>`.

**klass E - separat lagring**:
- **R2** (redan infrastruktur): `inbox/dop/` -> upprepa `ladda_upp_dop_r2.py` sa fler PDF:er finns i molnet. Addera ny nyckel `logg/korningar/<N>.tar.gz` for komprimerad sessionsarkivering.
- **Eget stort repo** `startklart-arkiv` (privat, med git-lfs aktivt): `output/korningar/`, `output/produktinfo/`, `output/dop/`, `output/regression_e2e/`. Kraver git-lfs for >100 MB-filer.
- Eller enkel variant: `rclone` mot R2 `backup/`-prefix, nattligt.

**klass C - GitHub Secrets** (overflyttas manuellt via GitHub UI):
- Obligatoriska: `LM_CLIENT_ID`, `LM_CLIENT_SECRET`, `NEON_DATABASE_URL`, `R2_ENDPOINT`, `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`, `R2_BUCKET`, `CF_EMAIL_TOKEN`
- Eventuella fran .env.example: `R2_ACCOUNT_ID`, `ADMIN_TOKEN`
- Lokalt-bara: `lokal_hemligt/cookies.txt`, `lokal_hemligt/pilotkod_e2e.txt` - helst i 1Password eller Keychain, inte GitHub Secrets.

**Uppskattad storlek:**
- Nytt privat repo `startklart-logg`: ~12 MB (spec 6.9M + natt 136K + docs 868K + beslutslogg + strategi + skarmdumpar 2M + gallrad ko 2M)
- Nytt privat repo `startklart-arkiv` (via git-lfs): ~1.4 GB (korningar 1.3G + produktinfo delvis), eller ersatt med R2.
- R2 nya nycklar: ~550 MB (inbox/dop) + eventuell `logg/korningar.tar.gz` ~400 MB komprimerat.
- Totalt backup-fotavtryck: **~1-2 GB effektivt**, eftersom .venv/venv/data/byggnad/fi/startklart/data kan aterskapas och inte ska backupas.

Status: OK.

### Rotbelopp och sista rader

HEAD lokalt / origin (main):

```
d9baa85 docs: uppdatera CLAUDE.md och STATUS.md
```

git branch --show-current:

```
main
```

SAMLAT
