# Kort granskning session 334

## COMMITS
304ae95 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-30T15:05:36Z exit=2 bash scripts/baslinje.py --deploy-fran 0dfd837
- 2026-10-30T15:24:54Z exit=1 ls scripts/e2e_prod.py scripts/e2e_prod_omslag.py scripts/pw_prod.py
- 2026-10-30T15:26:09Z exit=1 python3 output/e2e_prod_334/bs_requests.py
- 2026-10-30T15:27:24Z exit=1 python3 output/e2e_prod_334/bs_requests.py
- 2026-10-30T15:27:46Z exit=1 python3 output/e2e_prod_334/bs_requests.py
- 2026-10-30T15:28:05Z exit=1 python3 output/e2e_prod_334/bs_requests.py
- 2026-10-30T15:28:59Z exit=1 python3 output/e2e_prod_334/hamta_byggnader.py
- 2026-10-30T15:29:10Z exit=1 python3 output/e2e_prod_334/hamta_byggnader.py
- 2026-10-30T15:30:01Z exit=1 python3 output/e2e_prod_334/bs_requests.py
- 2026-10-30T15:30:56Z exit=1 python3 output/e2e_prod_334/bs_requests.py
- 2026-10-30T15:33:11Z exit=2 grep -n GRANS_KAND_M\\s\*= startklart/
- 2026-10-30T15:33:20Z exit=1 python3 output/e2e_prod_334/bs_requests.py
- 2026-10-30T15:49:50Z exit=1 bash -c awk \'NR\>=1810 \&\& NR\<=1900\' logs/k.log \| head -80
- 2026-10-30T15:53:18Z exit=1 python3 -c $'\nimport sys\nsys.path.insert(0, \'scripts/hooks\')\nimport kontrollera_rapport as kr\nrapport = open(\'out

## SVITEN
- 2026-10-30T15:23:17Z  2887 passed, 5 skipped, 51 warnings in 835.01s (0:13:55)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BQ — forkontroll
Status: OK
## BR — deploy
Status: OK
## BS — kontroll efter deploy
Status: AVVIKELSE (punkt 4 preflight)
## BT — dokumenten
Status: OK
## BU — avslut
Status: OK

## FORSLAG
1. **Mac-omstart-schema före pilot** — Chrome tappar internet efter en lång pytest-körning oavsett session; samma AVVIKELSE i 328 och 334. Lägg in en launchagent eller en liten skripthook som varnar när `uptime` passerar 24 h, så att en omstart hinner före nästa deploy. Nytta: deploy-kontrollernas Punkt 4 går igenom utan AVVIKELSE. Risk: ingen; omstart är frivillig.
2. **scripts/e2e_prod_smoke.py** — jag fick fyra fel body-fel (saknar tillverkare, firma, fel beteckning, placering utanför) innan `/api/generate/eldstad` svarade 200 på 0160. En litet skript som gör samma requests som BS2+BS3 (läser `config/testfastigheter.csv` + `_CONTURA_I8` + `montor_firma`) kan återanvändas i varje deploy och sparar 5–10 minuter per session. Nytta: snabbare post-deploy. Risk: ingen; nytt skript.
3. **Hjälpare för "invid yttervägg"-placement** — för BS3 fick jag räkna om byggnadspolygonen (hämta /fastighet/search, invertera bounds, välja punkt 0,69 m söder om SV-kanten) för att slippa 400 Placering utanför. En `scripts/post_deploy_placement.py` som returnerar `placement_x, placement_y, eld_riktning_grad` för "centrum" och "invid baksidan" gör BS3 deterministisk. Nytta: BS3 reproducerbar. Risk: ingen; läsanrop.
