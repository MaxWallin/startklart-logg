# AVSLUTSRAPPORT — Session 275 (Deploy 265-274)

## TL — forkontroll (Nyckelord: passed)

Baslinje, HEAD = origin/main, output/ko/274/KLAR finns, inga beroringar i migrationskansliga filer. Preflight variant a FORE sviten. Hela sviten mot nystartad lokal server i standardmiljo.

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
5bbcc53 feat(session274): modern flamma pa eldstad-kortet pa startsidan
2532c69 feat(session273): mindre komplementbyggnad-symbol + rokror bara nar uppgift saknas + tilluft bort + entreprenor bara foretagsnamn i kundflode
dc6afa2 feat(session272): klartext i 'Vald byggnad att riva' + invalidateSize fore fitBounds pa iPhone
f3f3444 feat(session267): val av byggnad som rutor med symbol och byggnadsarea i rivning + eldstad (punkt 9)
b9a34e3 feat(session266): rivningens situationsplan som PDF (samma layout som eldstadens) + PNG filtreras ur eldstads response-files
59b43d9 feat(session270): varumarkesknapparna laddas i startEldstad + rokror-test '150' -> ''
4ed1eab feat(session265): tvingande falt i eldstadsflodet + detaljplan bara vid utanpaliggande
98dc47b docs: uppdatera CLAUDE.md och STATUS.md
```

```
output/ko/274/KLAR
5bbcc53 feat(session274): modern flamma pa eldstad-kortet pa startsidan
2532c69 feat(session273): mindre komplementbyggnad-symbol + rokror bara nar uppgift saknas + tilluft bort + entreprenor bara foretagsnamn i kundflode
f3f3444 feat(session267): val av byggnad som rutor med symbol och byggnadsarea i rivning + eldstad (punkt 9)
b9a34e3 feat(session266): rivningens situationsplan som PDF (samma layout som eldstadens) + PNG filtreras ur eldstads response-files
59b43d9 feat(session270): varumarkesknapparna laddas i startEldstad + rokror-test '150' -> ''
4ed1eab feat(session265): tvingande falt i eldstadsflodet + detaljplan bara vid utanpaliggande
```

Diff mot 98dc47b for de kansliga filerna (tomt resultat; inga migrationer/requirements/Dockerfile/compose/config.py-rorelser):

```
BASLINJE anvander HEAD 5bbcc5314f320a162bcbed88095e1170317333d5
BASLINJE OK
```

Preflight FORE sviten (variant a, chrome --no-proxy-server):

```
OK https://example.com/ status=200 titel=Example Domain
OK https://startklart.ai/ status=200 titel=StartKlart
```

Server startad, hela sviten korda. Slutraden:

```
2636 passed, 5 skipped, 57 warnings in 1837.01s (0:30:37)
```

Status: OK.

## TM — deploy (Nyckelord: migrations)

Serverns HEAD fore `98dc47b`. Serverloggens tre tal och nyckelnamn:

```
98dc47b
```

```
0
```

```
0
```

```
0
```

```
CF_EMAIL_TOKEN
MEJL_AKTIV
CF_ACCOUNT_ID
KUNDFLODE
```

Deploy — git pull + docker compose build + ny HEAD:

```
Updating 98dc47b..5bbcc53
Fast-forward
5bbcc53
 Container startklart-web-1  Started
```

/health svarar inom tva minuter (forsta forsoket):

```
attempt=1 {"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}HTTP=200
```

migrate.py --dry-run:

```
Inga okorda migrationer.
```

/api/mejl/status:

```
{"aktiv":false,"meddelande_mall":"Hej {fornamn},\n\nHär kommer underlaget till din anmälan om eldstad tillsammans med en steg-för-steg-guide. Du lämnar in anmälan själv i {kommunnamn} kommuns e-tjänst med BankID. Det tar ungefär 10–15 minuter.\n\nHör av dig om du undrar över något.\n{montor}, {firma}","kundflode":true}
```

Antal ERROR/Traceback senaste 10 min efter start:

```
0
```

Status: OK.

## TN — kontroll i fem kommuner (Nyckelord: e2e_prod_275)

AVVIKELSE: Chrome-regression efter sviten (samma symtom som sessionerna 261/269). Preflight variant a och variant d (60 s mellanrum) timade bada ut mot `example.com` och `startklart.ai`. `curl` svarar 200 fran samma maskin, sa produktionen ar framme — det ar Chrome lokalt som fallerat. Spec sager: "Faller den i TN: redovisa ordagrant, AVVIKELSE, fortsatt med TO-TQ."

Preflight efter sviten, variant a:

```
FEL https://example.com/ Page.goto: Timeout 30000ms exceeded.
Call log:
  - navigating to "https://example.com/", waiting until "domcontentloaded"

FEL https://startklart.ai/ Page.goto: Timeout 30000ms exceeded.
Call log:
  - navigating to "https://startklart.ai/", waiting until "domcontentloaded"
```

Preflight efter sviten, variant d:

```
FEL https://example.com/ Page.goto: Timeout 30000ms exceeded.
Call log:
  - navigating to "https://example.com/", waiting until "domcontentloaded"

FEL https://startklart.ai/ Page.goto: Timeout 30000ms exceeded.
Call log:
  - navigating to "https://startklart.ai/", waiting until "domcontentloaded"
```

`scripts/e2e_prod.py` + de fyra extra kontrollerna (`eldstad 0160 steg 2`, `rivning 0162 byggnadsval + situationsplan ur zip`, `eldstad 0160 zip utan .png`, `startsidan + rivning karta iPhone`) under `output/e2e_prod_275/extra/` kraver Playwright → inte korda.

Status: AVVIKELSE (preflight fallerade efter sviten; kontroll i fem kommuner och extra kontroller inte korda).

Forvantat: fem kommuner kontrollerade. Faktiskt: 0 av 5 (Playwright timade ut).

## TO — montorsflodet stangt (Nyckelord: 404)

GET / laddar kundflodet (pilotrutan `#pilot-info` + text 'Under piloten skickar kunden sjalv in anmalan …'). POST /api/mejl/forhandsvisa → 404.

```
76855 /tmp/index275.html
7
```

```
div id='pilot-info' data-pilotbox='1' style='margin:0 0 20px 0;padding:14px 18px;background:var(--blue-light);border:1px solid var(--blue-mid);border-radius:8px'
Under piloten skickar kunden själv in anmälan till kommunen, med det underlag som StartKlart tar fram. I nästa fas blir StartKlart ombud och sköter hela ärendet åt kunden.
Tillgängligt i piloten
```

```
HTTP=404
{"detail":"Mejlsteget ar ej aktivt i kundflodet"}
```

Status: OK.

## TP — dokumenten (Nyckelord: COMMITS)

STATUS.md session 275 overst (serverloggens tre tal, Senast uppdaterad i samma commit); 265, 266, 267, 270, 272, 273 och 274 markerade deployade (272 flyttad till arkiv overst). CLAUDE.md: hashen uppdaterad `28cbfa4` → `5bbcc53`. STATUS.md 19998 bytes, CLAUDE.md 29994 bytes (storlek-tester OK).

```
.....                                                                    [100%]
5 passed in 0.10s
```

Commit med alla tre filerna och push:

```
[main a455ce3] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 34 insertions(+), 19 deletions(-)
   5bbcc53..a455ce3  main -> main
```

VPS: git pull (ingen ombyggnad):

```
Updating 5bbcc53..a455ce3
Fast-forward
   5bbcc53..a455ce3  main       -> origin/main
```

Status: OK.

## TQ — avslut (Nyckelord: granska)

pilotklart.py — 5/5 PASS:

```
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```

sok_personnummer.py:

```
Inga personnummer hittade.
```

kontrollera_integritet.py: 1 FEL — kand resterande rest i produktregistret (48 rader rokror_diameter_mm med flagga endast_ytterdiameter). Avser existerande data, ingen koppling till session 275:

```
RESULTAT: 1 FEL
```

spegla_docs.py och git_log.txt:

```
Speglat 35 filer till /Users/max/StartKlart/output/docs
```

```
git log --oneline -15
a455ce3 docs: uppdatera CLAUDE.md och STATUS.md
5bbcc53 feat(session274): modern flamma pa eldstad-kortet pa startsidan
```

server.sh status + port 8000:

```
stoppad
```

```
port 8000 fri
```

granska.py --session 275 --bas 98dc47b:

```
SKREV /Users/max/StartKlart/output/granskning/275.md
```

### Fallna kommandon under korperioden (fran output/granskning/275.md)

Alla ar fran tidigare sessioner (265-274) utom den sista — kontrollera_integritet.py fel ar en kand restpost i produktregistret, inte en session-275-regression. Specen sager: "Fel under deploy eller kontroll: redovisa och foresla, ratta inte."

```
2026-10-24T16:02:14Z  exit=2  grep (binary pyc)
2026-10-24T16:10:13Z  exit=2  grep (tests/ is a directory)
2026-10-24T16:48:56Z  exit=1  pytest test_modell_utan_kalla_oforandrad (session 265 kand)
2026-10-24T16:52:10Z  exit=1  lsof -nP -iTCP:8000 (ingen lyssnare)
2026-10-24T17:16:48Z  exit=2  grep startklart/web/ (katalog saknas)
2026-10-24T17:16:49Z  exit=1  ls startklart/web/ (katalog saknas)
2026-10-24T17:18:34Z  exit=2  grep (binary pyc)
2026-10-24T18:40:31Z  exit=1  python verifiera_gra_268.py (import)
2026-10-24T18:40:35Z  exit=1  python inline exec (__file__ saknas)
2026-10-24T18:40:40Z  exit=1  python verifiera_gra_268.py (PIL)
2026-10-24T19:23:23Z  exit=1  lsof -i :8000 (ingen lyssnare)
2026-10-24T19:58:49Z  exit=120 python inline fastighet/search
2026-10-24T19:59:16Z  exit=1  python inline geopandas
2026-10-24T20:42:49Z  exit=1  pytest test_cache_busting_js_har_version (session 266 kand)
2026-10-24T21:20:01Z  exit=1  lsof -nP -iTCP:8000 (ingen lyssnare)
2026-10-24T21:53:14Z  exit=1  ls data/lantmateriet/ (katalog saknas)
2026-10-24T22:08:07Z  exit=1  pytest sviten (session 268/269 mellanlage)
2026-10-24T23:02:43Z  exit=1  lsof -i :8000 (ingen lyssnare)
2026-10-25T06:14:19Z  exit=1  ls data/lantmateriet (katalog saknas)
2026-10-25T06:15:04Z  exit=1  python LantmaterietAPI import
2026-10-25T06:20:39Z  exit=2  grep (saknad katalog)
2026-10-25T06:28:28Z  exit=1  pytest delsvit (session 273 mellanlage)
2026-10-25T07:09:15Z  exit=1  pytest 2 tester (session 273 mellanlage)
2026-10-25T07:09:32Z  exit=1  pytest test_kontroll_pass_per_kommun[0160] (session 273)
2026-10-25T07:09:42Z  exit=2  grep pilotklart (saknad katalog)
2026-10-25T07:10:32Z  exit=1  pytest 2 tester (session 273)
2026-10-25T07:12:44Z  exit=1  pytest test_pilotklart + kontrakt (session 273)
2026-10-25T07:47:43Z  exit=1  lsof -i :8000 (ingen lyssnare)
2026-10-25T08:40:14Z  exit=1  lsof -i :8000 (ingen lyssnare)
2026-10-25T09:52:16Z  exit=1  python3 scripts/kontrollera_integritet.py (session 275, kand restpost)
```

Status: OK.

## Forslag

- Chrome+Playwright fallerar lokalt direkt efter en 30-min sviten (observerat 261, 269 och nu 275). Lagga till `conftest.py`-fixture som delar en pw.chromium-launch i alla Playwright-tester, eller flytta over sviten till `pytest-playwright` med en session-scope-browser; da slipper vi att Chrome-processens tillstand skadas av 50+ enskilda launch/close under sviten. Oppna fragan: ta ut Playwright-testerna ur den stora sviten och kora dem i egen fas efter en kort paus.
- Scripts/granska.py drar in arkivloggar fran forra sessioner till en deploy-session, vilket producerar hundratals irrelevanta fallna kommandon i rapporten. Overvag att hos `scripts/granska.py` lagga en `--sedan <timestamp>`-flagga eller filtrera arkivloggar vars sista rad ligger fore sessionsstart; da speglar rapporten bara det som hant sedan `logs/k.log` tomdes med `--ny`.
- Resterande datafel: 48 rader rokror_diameter_mm med flagga `endast_ytterdiameter` (`i40`, `Connect 596`, `Connect 556`, `i400`, `Connect 510` + 43 till). Overvag en liten utredning av om dessa ar riktig innerdiameter eller om listan ska ersattas med andra ratt rokrorsdiametrar. Oppna fragan: kor pa innerdiameter dar flaggan ar `endast_ytterdiameter`?

HEAD lokalt: a455ce3
origin/main: a455ce3
VPS: Updating 5bbcc53..a455ce3 Fast-forward (git pull pa 89.167.47.25)
