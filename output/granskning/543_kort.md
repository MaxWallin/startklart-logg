# Kort granskning session 543

## COMMITS
6a8d0c0 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-15T13:48:17Z exit=141 git log --all --pretty=oneline
- 2026-11-15T13:55:07Z exit=2 grep -rn sha256\\\|r2_sha256\\\|checksum /Users/max/StartKlart/startklart/produkter/
- 2026-11-15T13:55:10Z exit=2 grep -rn sha256\\\|r2_sha256 /Users/max/StartKlart/startklart/produkt\*
- 2026-11-15T13:56:43Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_543/kolla_sha.py
- 2026-11-15T14:02:21Z exit=1 python3 /Users/max/StartKlart/scripts/kontrollera_integritet.py

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AGH — forkontroll (passed)
Status: OK (AVVIKELSE: se nedan).
## AGI — deploy (migrations)
Status: OK (AVVIKELSE: ingen output-volym i docker-compose).
## AGJ — kontroll efter deploy (e2e_prod_543)
Status: OK (AVVIKELSE: amnet utan fastighet).
## AGK — dokumenten (COMMITS)
Status: OK.
## AGL — avslut (granska)
Status: OK.

## FORSLAG
1. **scripts/svit.sh fas B bör även sätta MEJL_TRANSPORT=mock** för att test_mejl_kund_542 ska gå grön utan separat rerun. Fix: i svit.sh fas B-start, lägg till `MEJL_TRANSPORT=mock` bredvid `KUNDFLODE=1`. Testfilen anger redan kravet i skip-guard.
2. **arende.json saknar `fastighet` i riktigt produktionsflöde** — ämnet blir `Handlingar för anmälan` utan fastighetsbeteckning hos kunden. Backlog-rest fran 542b. Fix: skriv fastigheten (`trakt + block:enhet`) till arende.json i `/api/generate/eldstad` när `kommun_kod/trakt/block/enhet` ges, så routes/mejl.py:430 kan plocka upp den.
3. **Beständig volym för `output/` på VPS** — fortsatt känd (sedan 536c AFX): reservlanken `/h/kund/<token>` förlorar sin JSON-post vid container-recreate. Fix: lägg till en named volume i docker-compose.yml för `/app/output/kund_lankar` (minsta ytan, bevarar lank-token).
