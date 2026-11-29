# Kort granskning session 247

## COMMITS
d2b6b3b docs: kontroll av produktion (session 247)

## FALLNA KOMMANDON
- 2026-10-22T08:06:01Z exit=1 python3 -c $'\nimport ssl, urllib.request, json, uuid\nctx = ssl.create_default_context()\nctx.check_hostname = False\nc
- 2026-10-22T08:08:12Z exit=1 python3 -c $'\nfrom playwright.sync_api import sync_playwright\nimport time, pathlib\npathlib.Path(\'output/e2e_prod_247
- 2026-10-22T08:15:25Z exit=127 wait 90761
- 2026-10-22T08:16:17Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## PA — förkontroll
Status: OK. Nyckelord: BASLINJE.
## PB — kontroll i produktion
Status: OK. Nyckelord: e2e_prod_247.
## PC — avslut
Status: OK. Nyckelord: granska.

## FORSLAG
1. **Deploy 244+246 saknas i produktion.** Main har `d2b6b3b` (247 docs) + `f684cd4` (246 rivningsguide-rättning) + `65195fc` (244 rivningsguide). Produktionen kör fortfarande `e0f876e` (session 242). Rivningens Guide_rivning.pdf kom inte med i den extra kontrollen 1 och 2 — zip:en innehåller bara Kontrollplan_rivning + Rivningsplan + Materialinventering, inte `Guide_rivning.pdf` som är poängen med 244+246. Deploy av `d2b6b3b` förväntas ta med rivningens kundguide i kundflödet.
2. **Rivningens zip saknar Situationsplan på produktion.** Vid API-anrop utan `/api/generate/situationsplan_rivning` (som kräver koordinater) blir zip:en bara 3 filer. Lov-flödet i rivningen förväntar sig ofta en situationsplan — värt att verifiera om kundflödet i produktion alltid driver kartklicket först (den vägen var inte verifierad här, bara flygbilden i kartsteget renderas; nästa-knappen är disabled utan byggnadsval). En framtida kontroll bör inkludera klick på en byggnad i kartan + genomgång till Handlingar så zip:en blir komplett.
3. **Python 3.14 + LibreSSL (Mac) kräver `ssl.create_default_context + CERT_NONE` för urllib mot `startklart.ai`.** `curl` fungerar men `urllib.request.urlopen` fäller med `CERTIFICATE_VERIFY_FAILED`. En hjälpare i `scripts/` (t.ex. `scripts/_prod_api.py` med en gemensam urlopen-wrapper) sparar jobbet nästa gång en kontroll vill anropa `/api/generate/*` från Python utanför playwright.
