# Kort granskning session 718

## COMMITS
7156473 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-30T19:08:19Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_718/kor_bj.py

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BJE — förkontroll
Status: OK. Nyckelord: passed.
## BJF — deploy
Status: AVVIKELSE (env-check-kommandot i promptens kommandolista saknar backslashes före `$KUNDFLODE` etc. — känd AVVIKELSE sedan 699; `migrate.py --dry-run` bevisar att env är laddad). Nyckelord: migrations.
## BJG — kontroll efter deploy
Status: AVVIKELSE. Nyckelord: e2e_prod_718.
## BJH — dokumenten
Status: OK. Nyckelord: COMMITS.
## BJI — avslut
Status: OK (efter commit, push, server-pull, granska). Nyckelord: granska.

## FORSLAG
- (bj1) Kundguiden för 2380 Östersund renderas på 2 sidor; `tests/test_kundguide_z3.py::_KODER` täcker bara 5 av 10 kommuner (0115, 0117, 0160, 0162, 0188). Öka `_KODER` till alla 10 (lägg till 0123, 0163, 0186, 2380, 2580) så att commit-rubriken "en sida för alla 10" verifieras maskinellt. Om någon kommuns tabell inte ryms behöver `_bygg_fritext_std` eller noterna förkortas ytterligare, eller `_valj_skala` tillåta lägre `z` än 0,82.
- (bj2) Strängen "Skicka in" som förekommer i "Efter startbeskedet"-sektionen ("Skicka in kontrollplanen och sotarens intyg till kommunen i e-tjänsten") kan förväxlas med submit-knappen, som i de nya e-tjänsterna heter "Slutför". Byt t.ex. till "Lämna in kontrollplanen …" eller "Ladda upp kontrollplanen …" för att undvika att testet behöver en whitelist.
- (BJF env-check) Promptens env-check-kommando har sedan 699 fel quoting (`$KUNDFLODE` expanderas på VPS-host, inte i containern). Lägg `\$` före `$KUNDFLODE`, `$MEJL_TRANSPORT`, `$PILOTSPARR` i promptmallen så att STOPP-kriteriet ("MEJL_TRANSPORT annat än rest") kan verifieras ordagrant i stället för som AVVIKELSE varje deploy.
SAMLAT
