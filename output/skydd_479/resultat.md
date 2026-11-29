# Session 479 — Skydd mot kopiering (sammanstallning)

HEAD vid start: `3d8de89d5016944cfe9781bc502c446a47025ae8` (= origin/main).

GitHub MaxWallin/StartKlart: PRIVAT (anonym `curl` -> `404`).

## Atgardstabell (sorterad efter nytta/arbete)

| Atgard | Skyddar mot | Arbete (h) | Kostnad | Kraver Max | Rekommendation |
|---|---|---|---|---|---|
| Behall GitHub privat (redan OK) | Kallkodslackage | 0 | 0 | nej | OK, inget att gora |
| Lagg till `static/robots.txt` (Disallow: /) | Sokmotorindexering | 0.5 | 0 | nej | Gor direkt |
| CORS `allow_origins=['*']` -> `[konfig-list]` | Cross-origin skrap/missbruk | 0.5 | 0 | nej | Gor direkt, enda webben som behover ar startklart.se |
| Rate-limit per IP pa `/api/fastighet/search` | LM-skrapning + LM-nyckelkostnader | 2 | 0 | ja | Gor fore pilot. Egen `dict`-middleware som i `pilotkod.py:35-43`, 30/dygn per IP |
| Access-logg `logs/access.jsonl` (ip-hash + ruta + pilot-cookie-sha) | Spar bevis, upptack monster | 1.5 | 0 | ja | Gor fore pilot. GDPR: logga sha256(ip+salt) inte ip |
| Rate-limit per pilotkod pa `/api/generate/*` | Skrapning via giltig pilotkod | 2 | 0 | ja | Gor fore pilot. 20/dygn per kod, 429 vid overskridande |
| Larm till Max vid >N anrop/min pa `/api/generate/*` | Pagaende skrapning | 2 | 0 | ja | Efter pilot. SMTP via befintlig `startklart/mejl/` |
| `Secure`/`SameSite=strict` + rotera pilotkod efter N anvandningar | Kompromiss av pilotkod | 1.5 | 0 | ja | Lag prioritet; SameSite redan `lax` (`pilotkod.py:49`) |
| Minifiera `static/js/eldstad.js` m.fl. med `esbuild` i Dockerbilden | Reverse engineering | 3 | 0 | ja | Efter pilot. Lagger `esbuild` i Dockerfile (byggtid, inte runtime); bryter `test_frontend_kontrakt.py` som grep:ar kallkod -> maste kora mot osan kalla, inte minifierad |
| Flytta `ELD_TUNG_ELDSTAD_KG=400` + `ELD_INRE_LINJE_M=0.3` + `ELD_GRANS_M=1.0` till `/api/regler/eldstad_konst` | Affarslogik i klient | 1 | 0 | ja | Lag prioritet; vardena ar inte hemliga (kommunkrav) |
| `/api/actions/kommunkrav/{kod}` servar fasadnivan (redan gjort) | — | 0 | 0 | nej | OK (`startklart/rules/fasad.py` + `eldstad.js:425`) |
| Admin-UI: `admin_dop.js` (48 kB) servas oppet, API skyddat med `X-Admin-Token` | Admin-exponering | 0 | 0 | nej | OK (API-skydd finns, JS-filen innehaller ingen hemlighet) |
| Code-obfuskering av `kommuner.js` (hela kommunlistan) | Konkurrent-kopiering | 2 | 0 | ja | Marginellt — kommunlistan ar offentlig data |
| Blockera `/api/*` utan `Referer` fran `/static/` | Enkel bot-blockering | 0.5 | 0 | nej | Marginell nytta, enkelt att ha med |
| Rotera CLIENT_SECRET/API-nycklar efter pilot | Lackage efter pilot | 0.5 | 0 | ja | Inget att gora nu, planera post-pilot |

## Status kort

- GitHub privat. Git-historik: ingen traff pa `AKIA`, `postgres://`, `nyckel=`, inga tillagda `.env`/`.pem`/`.key`/`lokal_hemligt/*`. Tva tekniska traffar pa `-----BEGIN` (ortofoto-testdata) och `Bearer ` (`natdiagnos.py` netlog-testdata) — inga riktiga hemligheter.
- `.gitignore` tacker `.env`, `*.key`, `*.pem`, `lokal_hemligt/`, `/inbox/`, `data/*` (utom `data/regler/`), `startklart/data/byggnad_*`, `startklart/data/fi_*`. `.dockerignore` tacker `.env`, `data/` (utom `data/regler/`), `output/`.
- Spararade filer under `static/`: 455 399 B (14 JS + 4 HTML + 1 CSS + SVG). `eldstad.js` ensam 158 885 B med 203 funktioner — tung affarslogik i klienten (canvas-placering, 4-avstand, konstruktionshandlings-troskel, kommunkrav-tolkning).
- Ratelimit i appen finns bara pa `/api/pilot/kod` (10/15 min per IP, `pilotkod.py:23-43`). Inget annat ratelimit, ingen proxy/nginx-config i repot (serverns `docker-compose.yml` ligger utanfor git).
- CORS: `allow_origins=['*']` (`server.py:56-61`).
- Access-logg: endast standard FastAPI/uvicorn (ingen strukturerad per-rutt-logg med IP).
