# Kartlaggning 557 - instabila Playwright-tester

Datum: 2026-11-18 (nattsession).
Villkor: lokal server via scripts/server.sh start KUNDFLODE=1 (MEJL_TRANSPORT=mock, bekraftat via ps -E paa pid 4360). Filerna kordes seriellt, 5 varv i foljd per fil, utan -p no:randomly (pluginen pytest-randomly saknas). pytest-xdist finns, men behovdes inte - inga fall.

## Resultat per fil (varv x status, tid i s)

| Fil | Varv 1 | Varv 2 | Varv 3 | Varv 4 | Varv 5 | Fallna |
|-----|--------|--------|--------|--------|--------|--------|
| tests/test_steg3_355.py | 11 passed / 154.95 | 11 passed / 153.14 | 11 passed / 152.67 | 11 passed / 153.32 | 11 passed / 152.82 | 0 |
| tests/test_etiketter_overlapp_362.py | 4 passed / 51.17 | 4 passed / 51.19 | 4 passed / 51.08 | 4 passed / 51.14 | 4 passed / 51.13 | 0 |
| tests/test_fasad_forhandsvisning_463.py | 4 passed / 52.75 | 4 passed / 52.99 | 4 passed / 53.13 | 4 passed / 52.99 | 4 passed / 52.89 | 0 |
| tests/test_skorsten_nock_475.py | 3 passed / 55.14 | 3 passed / 54.72 | 3 passed / 53.11 | 3 passed / 53.92 | 3 passed / 55.18 | 0 |

Summa: 4 filer x 5 varv = 20 korningar. 22 testfall per varv (11+4+4+3). 440 passed, 0 failed, 0 error.

## Fallna test och felrad
Inga fall i nattens matning. Steg 4 (seriellt vs parallellt med xdist -n 0) utloste aldrig, eftersom inget fall.

## Trolig orsak
Eftersom inget fall observerades i 5x4 seriella varv, kunde ingen rotorsak identifieras i natt. Backlog-prio 3-beskrivningen ("faller ibland i sviten, grona vid omkorning") talar for att instabiliteten ar kopplad till interaktion med andra testfall i hela sviten (globalt tillstand, fildelning i tmp, portcollisioner, paralleltest eller slumpmassig ordning), snarare an inneboende otajming i varje enskild fil. Nar filen kors isolerad visar matningen att den ar deterministisk.

Hypoteser i prioritetsordning (ej verifierade i natt, FORSLAG ENDAST):
1. Delad port/httpx-klient mot lokal uvicorn: samtidiga tester kan trigga race paa /tmp-filer, SQLite eller process-poolen bakom servern.
2. Testordning: pytest-randomly kor inte lokalt, men i den stora sviten/CI kan annan ordning gora att fixtur-aterstallning eller cookie-cache lacker mellan fall.
3. Playwright-timeouter: default-timeouten (30 s) raknar fran launch; under tung sviten (CPU-tryck) kan start av Chromium ta langre tid an 30 s sporadiskt.
4. Canvas-render racing: fasad/skorsten/etikett-fallen laser DOM strax efter load; vid CPU-tryck hinner inte canvas-renderingen fardigt.

## Forslag (inga tester andras i natt)
- **Markering:** marker filerna med `@pytest.mark.serial` + custom plugin eller `pytest-xdist` `xdist_group='playwright_canvas'` saa att de kor pa samma worker och efter andra fall.
- **Timeouter:** hoj Playwright `expect` timeouten till 15 s och `page.set_default_timeout(15000)` for just dessa 4 filer; inte globalt (vill inte dolja riktiga regressioner).
- **CPU-isolering i CI:** om sviten paralleliseras i CI, ge playwright-filerna egen job/step saa att canvas-mattning inte stors av fastigheterskripten.
- **Deterministisk ordning:** om pytest-randomly installeras, satt `--randomly-seed=last` i CI och spara utfall per seed.
- **Trace paa fail:** satt Playwright `trace='retain-on-failure'` saa att nasta fall i CI ger reproducerbart fotavtryck utan att filen andras i vardagsfall.

Alla forslag kraver godkannande fran Max innan tester eller plugins andras.
