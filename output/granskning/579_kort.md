# Kort granskning session 579

## COMMITS
1bd74fc docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-21T08:06:44Z exit=1 ls /tmp/svit_579.log
- 2026-11-21T08:06:49Z exit=1 pgrep -f svit.sh
- 2026-11-21T08:06:50Z exit=1 pgrep -f pytest
- 2026-11-21T08:24:46Z exit=2 pgrep -cf pytest
- 2026-11-21T08:37:15Z exit=1 pgrep -f pytest
- 2026-11-21T08:42:01Z exit=1 python3 -m pytest tests/test_mejl_kund_541.py tests/test_mejl_kund_541_playwright.py tests/test_mejl_kund_542.py tests/t
- 2026-11-21T08:48:57Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_579/kor.py
- 2026-11-21T08:51:31Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_579/kor.py

## SVITEN
- 2026-11-21T08:33:06Z  3999 passed, 9 skipped, 51 warnings in 1488.58s (0:24:48)
- 2026-11-21T08:37:14Z  3999 passed, 9 skipped, 51 warnings in 1488.58s (0:24:48)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## API — forkontroll
Status: **OK**. Nyckelord: passed.
## APJ — deploy
AVVIKELSE (aterkommande fran 565j/561c/573/536c): ingen output-rad i `docker-compose.yml` eller `docker-compose.override.yml` (bara `volumes:`-rubriken). Fortsatter per spec (AVVIKELSE, ej STOPP).
## APK — kontroll efter deploy (requests, inga mejl, ingen webblasare)
Status: **OK** (med AVVIKELSE (h), (k), (l) – samma som 565j/573, aterkommande). Nyckelord: e2e_prod_579.
## APL — dokumenten
## APM — avslut

## FORSLAG
- Output-volym saknas fortfarande i `docker-compose.yml`/`docker-compose.override.yml` pa servern. AVVIKELSE sedan 536c/561c/565j/573. Sakert fix: lagg till namngiven volym i compose sa `output/`-mappen overlever container-recreate.
- `arende.json` (k) och DoP-`sha256`/`url` i modeller-API (h) aterkommer som AVVIKELSE varje deploy. Antingen lagg till dem eller stryk kontrollerna i e2e-mallen.
- Separat parallellkorning av kundflode-tester (`test_mejl_kund_541*`, `test_mejl_kund_542`, `test_skorsten_nock_475::test_playwright_nvi_rad_fylls_med_taktackningen_dator`) utanfor sviten gav 15 failed (503 + state-fel). I sviten fas B gick de grona (seriellt/loadfile). Specen 579 kraver inte separat parallellkorning av kundflode, bara icke-kundflode. Overvag att dokumentera detta i `docs/ref/tester.md` sa att framtida sessioner inte korkar `-n 4` pa kundflode utanfor sviten.
- 573-specen namnde `FASAD MOT ÖSTER/SÖDER` som forvantat for Lahall 12:9 utan genomforing. Verkligheten ger `FASAD MOT VÄSTER` (langsida) + `FASAD MOT SÖDER` (gavel). Specen 579 (ersattes till `FASAD MOT <vaderstreck>`-neutral i testet) stammer. Forslaget fran 573 kvarstar: dokumentera vilket vaderstreck som galler for respektive testfastighet nar nya kommuner laggs till.
- 0186 JARVEN 3 planritning levereras nu som PDF (574-rattningen funkar skarpt); namnrutan och rubriken visar bada 1:125. 572b noterade PNG-leveransen som avvikelse — den ar nu stangd.
- 0186 Fasadritning blad 1 har mycket smal byggnadssilhuett (24,5 m x 2,7 m) p.g.a. att vagghojden som skickas (2,70 m) blir relativt obetydlig mot langsidan. Overvag om bladet bor anvanda en mindre skala (t.ex. 1:200) nar langsidan >= 20 m sa att nock+takfot inte dominerar hojdens visuella rymd.
