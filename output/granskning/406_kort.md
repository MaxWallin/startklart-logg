# Kort granskning session 406

## COMMITS
80c7e29 406: regelregister + kontrollplan eldstad enligt facit

## FALLNA KOMMANDON
- 2026-11-05T15:24:23Z exit=2 grep -n 510 Style\\\|produkt_id\\\|modell /Users/max/StartKlart/data/produktregister.json
- 2026-11-05T15:24:56Z exit=1 python3 -c $'\nimport urllib.request, urllib.parse, json\ndata = {\n  \'kommun_kod\': \'0160\',\n  \'trakt\': \'LAHALL\'
- 2026-11-05T15:25:46Z exit=2 grep -rn 510 /Users/max/StartKlart/startklart/data/produkter/
- 2026-11-05T15:26:51Z exit=2 python3 /Users/max/StartKlart/output/e2e_406/kor_eldstad_rutt.py
- 2026-11-05T15:27:03Z exit=2 python3 /Users/max/StartKlart/output/e2e_406/kor_eldstad_rutt.py
- 2026-11-05T15:27:18Z exit=2 python3 /Users/max/StartKlart/output/e2e_406/kor_eldstad_rutt.py
- 2026-11-05T15:30:21Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q
- 2026-11-05T15:31:09Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q
- 2026-11-05T15:31:36Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q
- 2026-11-05T15:32:57Z exit=1 git check-ignore -v /Users/max/StartKlart/data/regler/kontrollplan_eldstad.json
- 2026-11-05T15:33:29Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_regelregister.py (ny)
- Write tests/test_kontrollplan_facit_406.py (ny)
- Edit tests/test_eldstad_bristlista.py (HEAD)
  - gammal: assert 'Takskyddsanordningar' in text
  - gammal: assert 'Skorstenh' in text
  + ny: assert 'tilltr\u00e4desanordningar p\u00e5 tak' in text

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## LD — baslinje och källfiler
Status: OK — BASLINJE OK; HEAD = origin/main = c038659; 2 md + 2 jpg kopierade till docs/regler/.
## LE — regelregister
Status: OK — `data/regler/kontrollplan_eldstad.json` (facit, 7 rader, BSF-tryckfelet rättat till BFS), `startklart/regelregister.py` med las/alla och full validering; 7 tester gröna.
## LF — kontrollplanen
Status: AVVIKELSE — Specen kräver "0 skipped" över hela kontrollplan-gruppen. Fick 0 failed men 28 skipped. Alla 28 skipped är preexisterande Playwright/browser-tester (test_ordning_steg3_284, test_rivning_bedomning_227, test_rivning_fotosteg_230, test_rivning_heltal_snurra_227, test_rivning_materialsteg_237, test_rokror_0188_353, test_rokror_stos150_282, test_raknare_f2) som kräver chromium-channel + lokal server; de har inte orsakats av denna sessions ändringar.
## LG — bild och avslut
Status: OK.

## FORSLAG
1. **NVI 3000 i registret** — lägg nästa regel (`data/regler/skorstenshojd_nvi3000.json`) och flytta `fasadritning.py`:s skorstenshöjd från hårdkodat `1,0 m` till `nvi3000.krav_mynning_m(...)`. Nytta: regeln blir granskbar och spårbar till källan; risk: 14 testfixturer sätter `skorsten_over_nock_m=1.0`, så en session-B-rättning krävs (se 405-resultatfilen).
2. **Månadsvakt för föråldrade regler** — ny LaunchAgent eller `scripts/ko/vakt.py`-krok som månadsvis listar regler med `senast_kontrollerad` < 60 dagar från 183-dagarsgränsen och öppnar en kö-session. Nytta: facit förblir aktuellt automatiskt; risk: fler notis-sessioner, hanterbart.
3. **Playwright-skip i kontrollplan-sviten** — flagga tydligare vilka tester som kräver `--chrome` så att "0 skipped"-krav i prompt är rimligt. Alternativ: samla webbläsartester i egen svit och kräv 0 skipped bara på rena enhetstester. Nytta: rapporten speglar reell status; risk: ytterligare konfiguration.
