# Kort granskning session 232

## COMMITS
bd634cc docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-21T06:16:22Z exit=141 bash -c pgrep -fla pytest\; echo \"---\"\; wc -l /tmp/svit_232.log\; echo \"---\"\; tail -20 /tmp/svit_232.log
- 2026-10-21T06:47:49Z exit=1 lsof -i :8000
- 2026-10-21T06:48:46Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-21T06:21:32Z  1 skipped (hel svit)

## TESTANDRINGAR
- Write tests/test_rokror_jotulgroup_232.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## MS — baslinje
Status: OK
## MT — hämtning
Status: OK
## MU — provlista
Status: OK
## MV — avslut
Status: AVVIKELSE (hela sviten föll 35 av 2417; retry individuellt gav 17 kvar — alla Playwright-tester som flaggas i STATUS.md "Kända rester" som miljöbundna).

## FORSLAG
- Playwright-sviten föll miljöbundet. Förslag: lägg till en gemensam Playwright-fixture (session-scoped) i `tests/conftest.py` som startar en Chromium-process och återanvänder context — minskar både körtid och race-conditions. Nytta: stabilare retry; risk: ändrar laddningsordningen för befintliga Playwright-tester.
- `_matcha_med_variant` returnerar OSAKER för F 164 och F 166 trots att F 160-manualen listar dem i Energy Label. Förslag: komplettera `inbox/dop/jotul/jotulgroup_dokument.csv` med `ENERGY_LABEL_F_160_P03_EN16510_10052922.pdf` som extra manifest-källa (ingen MANUAL) så variant_fynd fångar F 164 och F 166. Nytta: 2 FORSLAG; risk: Energy Label är ett övergripande dokument utan Røykrørsdimensjon per modell — måste läsa in försiktigt.
- I 320 FRL (1 rad) saknar MANUAL på documents.jotulgroup.com. Max länk till `jotul.de/sites/deutsch/files/products/Manual_I 320 FRL_P05_DE.pdf` tyder på att Jøtul publicerar den regionalt. Förslag: lägg till `jotul.se` och `jotul.de` i allowed origins (efter Max OK) och fetch därifrån. Nytta: 1 FORSLAG; risk: utökar scrape-ytan utanför pilot-kommunerna.
