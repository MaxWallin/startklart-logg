# Kort granskning session 359

## COMMITS
f1ee19f docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-01T15:30:16Z exit=1 ls lokal_hemligt/pilotkod_e2e.txt output/e2e_prod_359
- 2026-11-01T15:40:13Z exit=1 python3 scripts/chrome_preflight.py

## SVITEN
- 2026-11-01T15:20:15Z  2979 passed, 5 skipped, 51 warnings in 1017.67s (0:16:57)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## EX — forkontroll (passed)
Status: OK.
## EY — deploy (migrations)
Status: OK.
## EZ — kontroll efter deploy (e2e_prod_359)
Status: AVVIKELSE (p2c: 200 i stället för 400; p4: preflight timade ut).
## FA — dokumenten (COMMITS)
Status: OK.
## FB — avslut (granska)
Status: OK.

## FORSLAG
1. **Fallbart `/api/eldstad/produkter`-API för rokror_diameter_mm**: Flödet "produkt_id från katalog + utelämna rokror" ger 200 även för icke-0188-kommuner eftersom `valj_basta_dop` kan ersätta produkten med en EN 13229-variant som har rokror i registret. Antingen (a) förtydliga spec-tester så att P2C använder en produkt vars alla syskon saknar rokror, eller (b) flytta 400-regeln utanför if-grenen så den löser även post-ersättning. Nytta: ensa testbarhet; risk: ingen regressionsrisk om vi gör (a).
2. **chrome_preflight-mod för offline-miljöer**: Preflighten kräver https://example.com — i isolerad eller DNS-begränsad miljö spärras hela e2e-steget. Lägg till `--url http://localhost:<port>/health` eller gör preflight valfri när `OFFLINE=1`. Nytta: möjliggör skarp e2e mot startklart.ai även när example.com inte går att nå; risk: ingen (fallbacken rör inte TLS eller systemkonfig).
3. **Dedup av tidsstämplar i FALLNA KOMMANDON**: `scripts/granska.py` returnerar samma tidsstämpel upp till 4 ggr över arkivloggar och roterad `k.log`; rapportens tidslista blir oöverskådlig. Lägg till `sorted(set(...))` innan utskrift i FALLNA KOMMANDON-sektionen (ändring på max 2 rader). Nytta: tydligare rapport; risk: ingen för granska.py-tester.
HEAD lokalt: f1ee19f127dd1c74cbbf7f5051a3f29dd03a09a6
origin/main: f1ee19f127dd1c74cbbf7f5051a3f29dd03a09a6
VPS: f1ee19f (git pull i FA: `Updating 31a1a7b..f1ee19f`)
