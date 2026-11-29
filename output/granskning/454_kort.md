# Kort granskning session 454

## COMMITS
bd66412 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-08T12:47:13Z exit=1 python3
- 2026-11-08T12:50:19Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_454/komplement_454.py
- 2026-11-08T12:52:45Z exit=1 python3 -m scripts.chrome_preflight

## SVITEN
- 2026-11-08T12:30:15Z  9 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## SL — förkontroll
## SM — deploy
## SN — kontroll efter deploy
## SO — dokumenten
## SP — avslut

## FORSLAG
1. **Åtgärda de 15 svit-falleran som ackumulerats sedan 446.** Flera verkar vara äkta regressioner från 449-451:
- `test_rattning_411` × 8: nya "fall-text" i fasadritningens Skorsten-ruta överlappar titelrutan i vissa skorstenslägen (platt_mitt, sadeltak_nock, m.fl.). 449 B la till textblocket. Antingen förkorta texten eller ändra X/Y så textrutan inte konfliktar med titelrutan i alla positioner.
- `test_rivning_default_223`: default-läget (inom detaljplan, ingen särskild) ger idag "Kontakta kommunen" i stället för förväntat "Rivningslov krävs". Troligt att UI-defaulterna från 443 bytts.
- `test_ag3_pulpettak_gavel` × 2: pulpettakets "gavel"-sida räknas till vänster istället för höger för vissa koordinat-konfigurationer.
- `test_kontrollplan_facit_406`-takskydd × 2: nya kontrollplan-layouten (450) saknar takskyddsraden i utanpåliggande och eldar den i invandig.
- `test_rivning_heltal_snurra_227` + `test_rivning_fotosteg_230`: Playwright/Chrome-tester — kan vara miljöflakes men kör stabilt mot lokal server.
2. **Kundguide för (a) invandig saknar "branschstandard"** (SN AVVIKELSE). Antingen (i) införa en kort rad i kundguiden som refererar "enligt branschstandard" vid skorstenshöjd över tak, eller (ii) justera spec-kravet så att den punkten bara gäller utanpåliggande/befintlig där branschstandard faktiskt figurerar i kundguidens text.
3. **Chrome-preflight slår ofta mot example.com i miljön** — överväg att byta probe-URL till något som alltid svarar (t.ex. https://startklart.ai/health) så preflighten inte timeout:ar på externa nätverksproblem.
