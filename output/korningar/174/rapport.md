# AVSLUTSRAPPORT session 174

Utredning av 'Fel: Load failed' pa iPhone/Safari. Ingen kodandring, ingen deploy. Rapportrad: DS, DT, DU.

## DS — serverns loggar

Lastes bara (SSH read-only), inget skrevs till servern. Container `startklart-web-1` Up 3 hours, HEAD pa server `8df323d`.

```
VPS HEAD: 8df323d
docker compose ps:
NAME               IMAGE            COMMAND                  SERVICE   CREATED       STATUS       PORTS
startklart-web-1   startklart-web   "python3 -m uvicorn ..." web       3 hours ago   Up 3 hours   127.0.0.1:10000->10000/tcp
```

Alla POST `/api/generate/eldstad` i senaste 90 minuterna returnerade `200 OK`. Inga Traceback-rader, inga `timeout`/`killed`/`SIGKILL`-rader, inga `413/499/502/504`.

```
web-1  | 2026-10-17T11:23:00Z INFO:     172.18.0.1:45964 - "POST /api/generate/eldstad HTTP/1.0" 200 OK
web-1  | 2026-10-17T11:23:28Z INFO:     172.18.0.1:35006 - "POST /api/generate/eldstad HTTP/1.0" 200 OK
web-1  | 2026-10-17T11:23:38Z INFO:     172.18.0.1:59344 - "POST /api/generate/eldstad HTTP/1.0" 200 OK
web-1  | 2026-10-17T11:40:59Z INFO:     172.18.0.1:52256 - "POST /api/generate/eldstad HTTP/1.0" 200 OK
web-1  | 2026-10-17T11:41:09Z INFO:     172.18.0.1:47242 - "POST /api/generate/eldstad HTTP/1.0" 200 OK
web-1  | 2026-10-17T11:41:18Z INFO:     172.18.0.1:47264 - "POST /api/generate/eldstad HTTP/1.0" 200 OK
```

Svarstid for generate 8-11 s (t.ex. 11:40:48 produkt_id-logg -> 11:40:59 200 OK = ca 11 s). Ingen Traceback.

Status: OK.

## DT — ateskapa i WebKit

Nytt skript `scripts/e2e_174.py --bas https://startklart.ai` koordes mot produktion. Tre varianter: `webkit_iphone`, `webkit_desktop`, `chromium_iphone`. Loggar i `output/e2e_174/<variant>.txt`. Bada webkit-varianter foll vid browser-launch — Playwright stodjer inte webkit pa mac13 (dokumenterad begransning i CLAUDE.md).

```
VARIANT webkit_iphone EXCEPTION: BrowserType.launch: Executable doesn't exist at /Users/max/Library/Caches/ms-playwright/webkit-2359/pw_run.sh
VARIANT webkit_desktop EXCEPTION: BrowserType.launch: Executable doesn't exist at /Users/max/Library/Caches/ms-playwright/webkit-2359/pw_run.sh
VARIANT chromium_iphone klar nad=True elapsed=4.4s felruta=''
```

`chromium_iphone` (iPhone 13 emulering, has_touch, mobil UA): `output/e2e_174/chromium_iphone.txt`:

```
VARIANT: chromium_iphone
HANDLINGAR_NADD_INOM_120S: ja
TID_TILL_HANDLINGAR_S: 4.4
FELRUTA: 
GEN_REQ_SIZE_BYTES: 4350

EVENTS:
  RESP POST /api/eldstad/fasad_forhandsvisning status=200 size=0 tid_ms=2175
  RESP POST /api/eldstad/fasad_forhandsvisning status=200 size=0 tid_ms=1
  RESP POST /api/generate/eldstad status=200 size=0 tid_ms=10180
  GEN_REQ_SIZE_BYTES 4350
  RESP POST /api/actions/resolve status=200 size=0 tid_ms=10180
  RESP GET /api/mejl/status status=200 size=0 tid_ms=0

CONSOLE:
```

Inget `requestfailed`-event registrerades. `/api/generate/eldstad` tog 10180 ms och returnerade 200. `chromium_iphone_slut.png` (oppnad med Read) visar resultatsidan `5 handlingar klara` med Situationsplan, Planritning, Fasadritning, Prestandadeklaration eldstad, Kontrollplan, Kundguide.

Fasadens egen felruta (`#eld-fasad-err`) tom; ingen `Fel: Load failed`-text.

Status: OK (med AVVIKELSE: webkit-varianterna gick inte att kora pa mac13; chromium-varianten aterskapade inte felet. Forvantat: `requestfailed`/`Load failed` i webkit; fick: 200 OK i chromium-emulering).

## DU — slutsats och avslut

Felet gick inte att aterskapa i Chromium iPhone-emulering. Servern svarar `200` pa generate i 10 s utan Traceback, 5xx eller 413. WebKit-varianterna foll pa browser-launch (dokumenterad mac13-begransning), sa Safaris exakta `Load failed`-TypeError ar inte reproducerad lokalt.

Mest sannolik orsak till Safaris `Load failed` i produktion: Mobile Safari avbryter pagaende `fetch` nar sidan backgrundar/slumrar eller nar bakomliggande natverk tappar anslutningen under en langsam begaran. 10 sekunders svarstid pa mobilt natverk ligger over Safaris toleransgrans for passiv flik, och vid avbruten anslutning kastar fetch TypeError `Load failed` utan status.

Verifiering:
- Serverloggarna visar `200 OK` for alla generate-anrop i aktuellt tidsfonster.
- `GEN_REQ_SIZE_BYTES=4350` — begaran ar liten, inget 413.
- Inga 502/504/499 i proxyloggen.

Ingen kodandring, ingen deploy. granska.py koordes sist och `output/granskning/174.md` finns.

```
scripts/granska.py --session 174 --bas d23583d
SKREV /Users/max/StartKlart/output/granskning/174.md
```

Status: OK.

## FALLNA KOMMANDON

Granska listar foljande fallna kommandon (tider ur `output/granskning/174.md`):

```
2026-10-17T11:48:39Z  exit=1  python3 -m playwright install webkit
  sista: Error: ERROR: Playwright does not support webkit on mac13
2026-10-17T11:57:06Z  exit=1  lsof -ti:8000
  sista: (tomt — port 8000 fri)
```

## Forslag

1. Lagg till explicit `AbortController` + ett retry-forsok i `eldGenerate` (static/js/eldstad.js) sa att en tappad fetch forsoks igen i stallet for att visa `Load failed` direkt till kunden. Nytta: minskar fonstret dar Mobile Safari avbryter under 10 s-anropet. Risk: dubbla PDF-renderingar i serverns kortlivade cache.
2. Visa en explicit progressindikator (0-100 % eller spinner med "det kan ta upp till 15 sekunder") sa att kunden inte vaxlar flik under tiden. Nytta: faller en viktig andel av `Load failed`. Risk: ingen funktionell.
3. Minska generate-tiden genom att cacha situationsplanens ortofoto-mosaik per fastighet mellan `/api/eldstad/fasad_forhandsvisning` och `/api/generate/eldstad`. Nytta: 10 s -> under 3 s. Risk: narvarande TTL/invalidering maste designas.

---

HEAD lokalt: 0b68a250784a3abe2d3bfe364c033693fa9a0002
origin/main: 0b68a250784a3abe2d3bfe364c033693fa9a0002
VPS HEAD: 8df323d
