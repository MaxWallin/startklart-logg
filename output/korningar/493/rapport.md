# Avslutsrapport session 493 — Playwright-origins for StartKlarts egna sidors resurser

Spec: `output/spec/493_playwright_origins_lagrisk.md` (3205 B, verifierat).
Mandat Max 2026-11-11 14:45 (B-492): lagrisk-origins inom beslutsmandat (bibliotek/typsnitt/karta/Lantmateriet-API, StartKlarts egna sidor), aldrig BankID/IdP/kommunala e-tjanster/betalning, aldrig wildcard, aldrig OpenStreetMap.

## YH — inventering

Status: OK. Nyckelord: BASLINJE.

```
$ bash scripts/k.sh git switch main
Already on 'main'
$ bash scripts/k.sh git pull --ff-only
Already up to date.
$ bash scripts/k.sh git rev-parse HEAD
a72dbe14200a029e2280b44cd42d20ee4a92124d
```

HEAD lokalt = origin/main = `a72dbe14200a029e2280b44cd42d20ee4a92124d` (40 tecken). OK.

Grep i `static/` efter `https://`:
```
static/js/map.js:336:  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
static/index.html:7:<link rel='stylesheet' href='https://unpkg.com/leaflet@1.9.4/dist/leaflet.css'/>
static/index.html:8:<script src='https://unpkg.com/leaflet@1.9.4/dist/leaflet.js'></script>
```

GET-ar mot produktion:
```
$ curl -sI https://startklart.ai/   -> HTTP:200 bytes:86208
$ curl -s https://startklart.ai/static/js/map.js       -> HTTP:200 bytes:14325
$ curl -s https://startklart.ai/static/js/eldstad.js   -> HTTP:200 bytes:160415
$ curl -s https://startklart.ai/static/css/main.css    -> HTTP:200 bytes:40113
```

Externa origins i svaren: `unpkg.com` (`sk_index.html` rad 7+8, leaflet.css/js), `tile.openstreetmap.org` (`sk_map_js.txt` rad 336). `sk_eldstad_js.txt` hade inga traffar pa `https?://`. `sk_leaflet_css.txt`: enbart en `data:image/svg+xml` url, inga externa resurser. `Glob startklart/**/*.html` -> tomt (ingen HTML-templates server-side laddar i webblasaren).

| origin | var | vad | redan i allowedOrigins | lagrisk ja/nej |
|--------|-----|-----|------------------------|----------------|
| https://unpkg.com | static/index.html:7, static/index.html:8 | CDN for Leaflet (bibliotek) | nej | ja — bibliotek-CDN som StartKlarts egen sida laddar, matchar mandatet ordagrant |
| https://{s}.tile.openstreetmap.org | static/js/map.js:336 | OpenStreetMap karttiles | nej | nej — FORBUDET per mandat, redovisas som fel i produkten, lagges INTE till |

`startklart.ai` och `www.startklart.ai` ar StartKlarts egna origins (redan i listan, raknas inte som externa).

OpenStreetMap-traffen (fel i produkten) ar redan kand sedan tidigare — `STATUS.md:33` 'Kommande utveckling': 'Kartbakgrunden i webbgransnittet hamtas i dag fran openstreetmap.org... Den byts mot Lantmateriets data'. Rattas inte i denna session.

## YI — lagga till

Status: OK. Nyckelord: unpkg.

Tillagd origin: `https://unpkg.com` (en, ingen wildcard).

Edit i `config/playwright_origins_bas.txt`:
```
# StartKlarts egna sidors resurser (session 493, mandat Max 2026-11-11)
#   Källa: static/index.html:7 (leaflet.css) och static/index.html:8 (leaflet.js)
https://unpkg.com
```

Bygg:
```
$ bash scripts/k.sh python3 scripts/bygg_playwright_config.py
Skrev 422 origins till /Users/max/StartKlart/config/playwright_mcp.json
```

Verifiering i genererad config:
```
$ grep -n unpkg.com config/playwright_mcp.json
141:      "https://unpkg.com",
```

Lokal kontroll `output/korningar/493/kontroll_leaflet.py` — Chromium headless `channel='chrome'`, `page.route('**/*', ...)` abortar varje request vars origin inte finns i `allowedOrigins`, oppnar `https://startklart.ai/` med `wait_until='networkidle'`, laser `typeof window.L !== 'undefined'`, inga klick:
```
$ bash scripts/k.sh python3 output/korningar/493/kontroll_leaflet.py
window.L definierat: True
Antal blockerade requests: 0
Unika blockerade origins: 0
```

Leaflet laddades, inga requests foll bort = alla origins som startsidan tackte av `allowedOrigins`. `unpkg.com` darmed verifierad i praktiken.

## YJ — avslut

Status: OK. Nyckelord: granska.

STATUS.md:
```
$ bash scripts/k.sh wc -c STATUS.md CLAUDE.md
   15239 STATUS.md
    8607 CLAUDE.md
```
STATUS.md < 20000 B, CLAUDE.md < 30000 B. Senast uppdaterad -> session 493. Ny rubrik 493 overst. 490d flyttad till `docs/status_arkiv.md` overst.

`test_docs_storlek`:
```
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED
============================== 5 passed in 0.13s ===============================
```

Commit + push:
```
$ git commit -m "docs: uppdatera CLAUDE.md och STATUS.md ..."
[main 46a94a3] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 21 insertions(+), 9 deletions(-)
$ git push origin main
   a72dbe1..46a94a3  main -> main
```

`spegla_docs.py`:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

`granska.py`:
```
SKREV /Users/max/StartKlart/output/granskning/493.md
```
Diff --stat matchar: 3 filer (STATUS.md, config/playwright_origins_bas.txt, docs/status_arkiv.md), +21/-9. Inga fallna kommandon, inga sakerhetstraffar, inga pytest-korningar (ingen testsvit kord per spec), inga skippade tester, inga tester ersatta.

## Forslag

- OpenStreetMap-traffen i `static/js/map.js:336` ar redan kand rest i `STATUS.md` 'Kommande utveckling' (ska bytas mot Lantmateriets flygbild/webbkarta). Ingen atgard i denna session, men rapporteras formellt enligt YH som fel i produkten (mandatet forbjuder att lagga till den).
- Leaflet tappas bakom `unpkg.com` for `leaflet.css` + `leaflet.js`. Om MCP-listan nagon gang andras till en strangare whitelist kan versionsspecifika paths (`/leaflet@1.9.4/...`) inte lasas — om sadan lista infors behover en annan CDN eller lokal kopia av Leaflet overvagas. Ingen atgard nu, rapporteras bara.

## HEAD

HEAD lokalt: `46a94a374a5aa9314cb89712f88cac32554ef525`
origin/main: `46a94a374a5aa9314cb89712f88cac32554ef525`
VPS: ej kontrollerad (ingen deploy enligt spec).
