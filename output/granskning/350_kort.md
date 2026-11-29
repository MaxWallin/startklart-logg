# Kort granskning session 350

## COMMITS
dc9f2fe docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-31T15:44:38Z exit=2 grep -n \"0160\"\\\|\"produkt_id\"\\\|\"placement_x\"\\\|placement_y\\\|contura.\*i8\\\|modell.\*i8\\\|product_i8\\\|pro
- 2026-10-31T15:46:28Z exit=1 python3
- 2026-10-31T15:51:57Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-31T16:01:54Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN

## SVITEN
- 2026-10-31T15:33:49Z  2923 passed, 5 skipped, 51 warnings in 924.20s (0:15:24)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## DN — förkontroll
## DO — deploy
## DP — kontroll efter deploy
AVVIKELSE punkt 4: förväntat var e2e_prod_350 fem kommuner + Täby-skärmbild; fick preflight-fel → ingen e2e. Övriga punkter i DP är OK.
## DQ — dokumenten
## DR — avslut

## FORSLAG
1. Lägg till `/output/` och `/data/` i `.gitignore` för `scripts/`-helper-skripts (eller mönster `scripts/bild_*.py`), så en vilande ad-hoc-fil från session N inte spärrar deploy i session N+1 (uppstod tydligt i session 350: `scripts/bild_349.py` från 349 blockerade baslinjen). Nytta: färre deploy-STOPP av städskäl. Risk: ingen — mönstret matchar bara en namngiven klass.
2. Preflighten mot `https://example.com/` har fallit i varje produktionsdeploy sedan 343 (343 CW, 350 DP4 — båda AVVIKELSE som specen tillåter). Byt målet till `https://startklart.ai/health` eller gör preflight `--skippable` i spec-mallen så AVVIKELSE blir normalfall. Nytta: slutar förorena rapporterna med en förväntad AVVIKELSE. Risk: måste uppdatera `scripts/chrome_preflight.py` + spec-mall.
3. DP2 kräver en direkt `/api/generate/eldstad` via `requests` med "samma falt som e2e_prod.py" — men e2e_prod.py är ett ~740 raders playwright-skript där formulärens värden beräknas i JS. Skapa `scripts/direkt_generate.py` som sätter pilot-cookie, slår `fastighet/search` → beräknar `placement_x/y` + `building_lat/lon`, bygger POST-payload och packar upp zip. Nytta: DP2 blir ett kommando. Risk: en till underhållspunkt.
