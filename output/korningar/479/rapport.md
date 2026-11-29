# Session 479 — Avslutsrapport (Utredning: skydd mot kopiering)

Spec: `output/spec/479_skydd_kopiering_utredning.md`.
Spec-storlek:
```
    3412 /Users/max/StartKlart/output/spec/479_skydd_kopiering_utredning.md
```
Forvantat 3412 B, fick 3412 B. OK.

HEAD vid start lokalt: `3d8de89d5016944cfe9781bc502c446a47025ae8`
origin/main: `3d8de89d5016944cfe9781bc502c446a47025ae8`

GitHub-synlighet (anonymt):
```
curl -s -o /dev/null -w '%{http_code}\n' https://api.github.com/repos/MaxWallin/StartKlart
404
```
Tolkning: 404 => repo ar PRIVAT (eller finns ej for anonyma anropare).

## WA — kod i webbliasen (nyckelord: WEBBLASARE)

Status: OK

Spararade filer under `static/` (totalstorlek 455 399 B):
```
   86208 /Users/max/StartKlart/static/index.html
   40113 /Users/max/StartKlart/static/css/main.css
    4150 /Users/max/StartKlart/static/js/byggval.js
   14148 /Users/max/StartKlart/static/js/ui.js
   18623 /Users/max/StartKlart/static/js/solceller.js
  158885 /Users/max/StartKlart/static/js/eldstad.js
    2868 /Users/max/StartKlart/static/js/pilot.js
   48011 /Users/max/StartKlart/static/js/admin_dop.js
   25890 /Users/max/StartKlart/static/js/rivning.js
   10868 /Users/max/StartKlart/static/js/kommuner.js
      27 /Users/max/StartKlart/static/js/api.js
    6923 /Users/max/StartKlart/static/js/wizard.js
   14325 /Users/max/StartKlart/static/js/map.js
    4357 /Users/max/StartKlart/static/js/pilotkoder.js
    6938 /Users/max/StartKlart/static/js/attefall.js
    2379 /Users/max/StartKlart/static/villkor.html
    3148 /Users/max/StartKlart/static/pilotkoder.html
    5679 /Users/max/StartKlart/static/admin_dop.html
    1859 /Users/max/StartKlart/static/integritet.html
  455399 total
```
Bilderna under `static/img/` (takform-SVGer + skorstenshojd_branschstandard.svg) ingar inte i wc-slingan ovan.

Affarslogik i klienten (gradering hog/medel/lag):

Hog:
- `static/js/eldstad.js` (158 885 B, 203 funktioner): hela eldstadswizarden inkl. `_eldPolygonInat` (polygon-offset for innerranden, rad 635), `_eldStralensSegment` + `eldFyraAvstand` (raycast 4 avstand, rad 807/829), `eldAutoRiktning`/`eldSidesVec` (vridning, rad 1433/1461), `_eldSnapRektTillInre` (snap av eldstadens rektangel), kundflodes-pladdertext inbyggd (rad 19-50), konstruktionshandlings-troskel `ELD_TUNG_ELDSTAD_KG=400` (rad 7, anvands rad 480), skorstensreglagets intervall `[0.3, 3.0]` (rad 673-676), `eldUpdateRokkanal` som laser `ELD_KOMMUNKRAV.fasadritning_niva_per_rokkanal` och faller tillbaka till `ELD_KOMMUNKRAV.fasad_rokkanal_typer` eller hardkodad lista (rad 425-432).
- `static/js/kommuner.js` (10 868 B, 319 rader): hela kommunlistan {kod, namn}.
- `static/js/rivning.js` (25 890 B): hela rivningsflodets steg, faltlistor, bildhantering.

Medel:
- `static/js/map.js` (14 325 B): kart/polygontransformer, OSM-switch.
- `static/js/solceller.js` (18 623 B): hela solcellsflodet.
- `static/js/admin_dop.js` (48 011 B): admin-UI (DoP-granskning), bara UI — API skyddat med `X-Admin-Token` (`startklart/routes/admin.py:110-112`).

Lag:
- `static/js/ui.js` (14 148 B), `wizard.js` (6 923 B), `byggval.js` (4 150 B), `attefall.js` (6 938 B), `pilot.js` (2 868 B), `pilotkoder.js` (4 357 B), `api.js` (27 B = `var API = location.origin;`).

Vad serverns svar redan tacker:
- Regelinnehall `/api/regler/{regel_id}` (`startklart/routes/core.py:10`).
- Kommunkrav `/api/actions/kommunkrav/{kod}` returnerar `fasadritning_niva_per_rokkanal`, `fasad_rokkanal_typer`, `fasad_text`, falt per kommun, saknade handlingar. `eldstad.js:425-452` laser direkt dar.
- Fasadforhandsvisning som PDF `/api/eldstad/fasad_forhandsvisning` (`startklart/routes/eldstad.py:1367`) — alla beraknade varden (`skorsten_over_nock_m`, NVI-fall) ligger i metan.
- Zip-generering: `/api/generate/eldstad`, `/rivning_zip`, `/solceller`, `/slutbesked` (ingen handling byggs i klienten).
- Produktregistret bakom `/api/produkter/eldstad/*` och `/api/produkter/skorsten/*` (`startklart/routes/produkter.py:123-174`) — kraver `status = 'verifierad'`.

Forslag (a) flytta till servern:
- `ELD_TUNG_ELDSTAD_KG = 400`, `ELD_INRE_LINJE_M = 0.3`, `ELD_GRANS_M = 1.0` till ny `/api/regler/eldstad_konst` eller inlagda i befintlig `/api/actions/kommunkrav/{kod}`. Vardena ar inte hemliga (regelinnehall), flytten ar kosmetisk — klienten slipper kopierbara konstanter.
- Fasadnivan avgors redan pa servern (`startklart/rules/fasad.py:fasadritning_niva`), klienten speglar bara resultat (`eldstad.js:425-432`) — OK.

Forslag (b) minifiering/forsvagning vid deploy:
- Macen har inget stdlib-verktyg. `python -c 'import rjsmin'` finns inte i produktion. Enklast: lagg `esbuild` som byggsteg i Dockerfile (nytt byggberoende, inte runtime). Alt: skriv enkel Python-minifierare (strip kommentarer/whitespace) som kors av `scripts/bygg_frontend.py` fore `docker build`.
- Effekt pa tester: `tests/test_frontend_kontrakt.py` laser kallkoden med grep-liknande regexer (t.ex. `_eldFasadJust`, `PILOTKOMMUNER`, API-rutt-strangar). Minifiering bryter sadana tester om mang namnar omdops. Losning: bygg minifierad variant till `static/dist/` och las originalfilen i tester, serva `dist/` i produktion via staticfiles-byte (Dockerfile) eller symlink. Jobb ca 3 h.

Nyckelord: WEBBLASARE.

## WB — atkomst och skrapning (nyckelord: SKRAPNING)

Status: OK

Routes utan pilotkod-krav (`startklart/server.py:29-78`):
- Exakt oppna: `/health` (`startklart/routes/core.py:51`).
- Prefix-oppna: `/api/pilot/*` (login-endpointen sjalv).
- Allt annat under `/api/` kraver cookie `sk_pilot` + registrerat cookie-radrekord (middleware `_pilot_gate` i `server.py:64-78`); saknas cookie returneras `401 {'pilot': 'kod_kravs'}`.
- Statiska filer (`/static/*`, `/`) och nedladdningar (`/files/*`) gar forbi middlewaren ("`if not path.startswith('/api/'): return`"). Dvs. alla JS/CSS/HTML kan hamtas utan pilotkod — nagon som gissar en kommungrans eller ett endpoint-namn kan grafta i klienten utan konto.
- Admin-routar (`startklart/routes/admin.py:506-1167`): bakom `X-Admin-Token` header och registreras bara om `ADMIN_TOKEN` env ar satt + storage-backend ar r2 (`server.py:95-110`).

```
@router.get('')                                     # /api/actions
@router.post('/resolve')                            # /api/actions/resolve
@router.get('/kommunkrav/{kod}')                    # /api/actions/kommunkrav/{kod}
@router.post('/fastighet/search')                   # /api/fastighet/search
@router.get('/ortofoto')                            # /api/ortofoto
@router.post('/rivning_zip')                        # /api/generate/rivning_zip
@router.post('/rivningsplan')                       # /api/generate/rivningsplan
@router.post('/materialinventering')                # /api/generate/materialinventering
@router.post('/kontrollplan_rivning')               # /api/generate/kontrollplan_rivning
@router.post('/situationsplan_rivning')             # /api/generate/situationsplan_rivning
@router.post('/api/generate/slutbesked')
@router.post('/generate/eldstad')
@router.post('/eldstad/forvarm')
@router.post('/eldstad/fasad_forhandsvisning')
@router.post('/solceller')                          # /api/generate/solceller
@router.get('/eldstad/varumarken'), /modeller       # /api/produkter/*
@router.get('/skorsten/varumarken'), /modeller
@router.get('/api/mejl/status')
@router.post('/api/mejl/forhandsvisa')
@router.post('/api/mejl/skicka')
@router.get('/h/{token}', response_class=HTMLResponse)
@router.get('/api/regler/{regel_id}')
```
Alla ovan gar via `_pilot_gate` och kraver pilot-cookie. Ingen av dem har egen rate-limit.

Rate-limit i appen: ja, bara pa `/api/pilot/kod` (`startklart/routes/pilotkod.py:23-43`) — 10 forsok per 15 min per IP. IP fran `cf-connecting-ip` eller `request.client.host`.

```
_rate = {}
_RATE_FONSTER = 15 * 60
_RATE_MAX = 10
```

Proxy/docker-config i repot: `Dockerfile` (uvicorn direkt pa 0.0.0.0:10000), `render.yaml` (bara env-vars for LM). Ingen nginx-config, ingen `docker-compose.yml` i repot (STATUS Kanda rester: servern har `docker-compose.yml`, `docker-compose.override.yml`, `gallra_cron.sh` utanfor git).

CORS: `allow_origins=['*']`, `allow_methods=['*']`, `allow_headers=['*']` (`server.py:56-61`). Pilotgate blockerar fortfarande, sa CORS-stjarnan ar mest estetisk — men vid framtida CSRF-kanslig funktion (t.ex. BankID-lank) bor den stramas at.

IP/anvandar-loggning per anrop (utan personuppgifter):
- Ingen strukturerad per-rutt-access-logg. FastAPI/uvicorn har default access-log (stdout) med IP + metod + ruta, det ar allt.
- Pilotkod-kontext: `_log.info('pilotkod ok admin')` / `'pilotkod fel'` / `'pilotkod ny namn=%s'` (pilotkod.py:67, 75, 80, 150). Loggar bara ok/fel + namn pa koden, inte IP.

Forslag (sorterade efter nytta/arbete):
1. **Rate-limit per pilotkod pa `/api/generate/*` och `/api/fastighet/search`** — egen middleware av samma typ som `pilotkod.py:_rate_check` (stdlib `dict` + tid). Forslag: 30/dygn per cookie pa `/api/generate/*`, 60/dygn per cookie pa `/api/fastighet/search`. Returnera `429` med `retry_after`. Jobb ca 2 h. Kraver Max (beslut om grans).
2. **Rate-limit per IP pa `/api/fastighet/search` + `/api/ortofoto`** — skyddar LM-nyckeln (kostar pengar). 60/dygn per IP. Jobb ca 2 h. Kraver Max.
3. **Strukturerad access-logg `logs/access.jsonl`** — rad per `/api/*`-anrop: `{ts, metod, ruta, status, ip_sha=sha256(ip+SALT), pilot_cookie_sha, bytes}`. Ingen personuppgift i klartext (sha256 med server-salt ar GDPR-OK). Jobb ca 1,5 h. Kraver Max (beslut om loggens plats + rotation).
4. **Larm vid onormalt manga anrop** — nattligt cron eller sliding window-rakare i middlewaren: om > N anrop/min pa `/api/generate/*` fran samma `pilot_cookie_sha` eller samma `ip_sha`, skicka SMTP-mejl till Max via befintliga `startklart/mejl/`. Jobb ca 2 h. Kraver Max.
5. **`robots.txt`** — skriv `static/robots.txt` med `User-agent: *` + `Disallow: /`. `StaticFiles` serverar den pa `/robots.txt`. Jobb 0,5 h. Kraver ej Max.
6. **CORS: skarp till `['https://startklart.se']` + `allow_credentials=True`** — behovet av `*` finns inte (alla klienter ar samma origin). Jobb 0,5 h. Kraver ej Max.

Nyckelord: SKRAPNING.

## WC — kallkod och hemligheter, avslut (nyckelord: granska)

Status: OK

1. GitHub-synlighet: 404 anonymt -> PRIVAT (eller finns inte for anonyma anropare). Se `curl`-raden overst i rapporten.

2. Git-historik, sok efter hemlighetsliknande strangar (`git log -p --all`):
```
git log --all -p -S "AKIA"           -> (tom)
git log --all -p -S "postgres://"    -> (tom)
git log --all -p -S "BEGIN RSA"      -> (tom)
git log --all -p -S "Bearer "        -> 1 matchande commit 27ef9f7 (session 308 natdiagnos.py, chrome netlog testdata, inga reella hemligheter)
git log --all -p -S "-----BEGIN"     -> 1 matchande commit 6ed7465 (session 108 ortofoto feature, trolig testbas64/text, ingen privat nyckel)
git log --all -p -G "(api_key|API_KEY|password|SECRET|CLIENT_SECRET).*="  -> ingen traff med langa varden
git log --all -p -G "^[A-Z_]{3,}_(SECRET|TOKEN|KEY|PASSWORD) *= *[\"'][A-Za-z0-9/+=_-]{12,}" -> (tom)
git log --all -p -G "Bearer [A-Za-z0-9._~+/-]{20,}" -> (tom)
```
Filer som borde vara ignorerade — tillagda i historiken:
```
git log --all --diff-filter=A --name-only -- '*.env' '*.pem' '*.key' 'lokal_hemligt/*' -> (tom)
git ls-files | grep -E '\.(env|pem|key)$|lokal_hemligt|\.env\.' -> .env.example
```
Enda spararad .env-lika fil ar `.env.example` (OK, exempel utan varden).

`.gitignore` (utdrag):
```
.env
*.key
*.pem
lokal_hemligt/
/inbox/
/data/*
!/data/regler/
startklart/data/byggnad_*/
startklart/data/fi_*/
```
`.dockerignore`:
```
.git
.env
data/
!data/regler/
!data/regler/**
output/
__pycache__
*.pyc
.venv
```

3. Atkomst, `git remote -v` (maskad enligt spec):
```
origin  https://github.com/MaxWallin/StartKlart.git (fetch)
origin  https://github.com/MaxWallin/StartKlart.git (push)
```
URL innehaller ingen token mellan `//` och `@` — HTTPS utan inbakade uppgifter (credential helper hanterar autentisering utanfor repot).

Sammanstallning: `output/skydd_479/resultat.md` (tabell med 14 rader sorterad efter nytta/arbete).

STATUS.md: uppdaterad, under 20 000 B, 475 flyttad till `docs/status_arkiv.md`.
spegla_docs.py + granska.py --session 479 — se nedan.

Nyckelord: granska.

## Forslag

- Kortsiktigt (fore pilot): lagg till `robots.txt`, straeck CORS, rate-limit per cookie pa `/api/generate/*`, rate-limit per IP pa `/api/fastighet/search`, strukturerad access-logg. Totalt ca 6,5 h. Max tar beslut om granserna.
- Langsiktigt (efter pilot): minifiering/forsvagning av `static/js/eldstad.js` via `esbuild`-byggsteg i Dockerfile, SMTP-larm vid onormal trafik, rotera pilotkoder efter N anvandningar. `esbuild`-flytten kraver att `tests/test_frontend_kontrakt.py` laser osan kalla, inte minifierad.
- Inget att gora kring kallkodslackage (GitHub privat, ingen hemlighet i historiken). Fortsatt att inte commita `.env`/`lokal_hemligt/`.

## HEAD

- HEAD lokalt: `3d8de89d5016944cfe9781bc502c446a47025ae8`
- origin/main: `3d8de89d5016944cfe9781bc502c446a47025ae8`
- VPS: ej kontrollerad (ingen atkomst mot produktionsservern i denna session).
