# Kort granskning session 633

## COMMITS
e87cc3e docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-25T09:22:03Z exit=1 pgrep -f scripts/svit.sh
- 2026-11-25T09:22:04Z exit=1 ls /tmp/svit_633.log

## SVITEN
- 2026-11-25T09:45:27Z  10 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AYF — forkontroll — STOPP
Status: STOPP (AYF — sviten uppfyller inte kravet, passed=4297 < 4300 och failed=39 > 2 med tester utanfor 362/475).
## AYG — miljo och deploy — EJ KORD (AYF STOPP, inget mot servern)
Status: EJ KORD (AYF STOPP). Nyckelord: migrations.
## AYH — kontroll efter deploy — EJ KORD (AYF STOPP, inget mot servern)
Status: EJ KORD (AYF STOPP). Nyckelord: e2e_prod_633.
## AYI — dokumenten
Status: OK (dokument uppdaterade). Nyckelord: COMMITS.
## AYJ — avslut
Status: OK. Nyckelord: granska.

## FORSLAG
- Rotorsak till 25 "query.request Field required" bor utredas i 631 AXQ (startklart/routes). Sannolik orsak: `request: Request`-parameter utan `from fastapi import Request` eller med dubbel-import. Pafallande att bade kundflode- och mejl-endpoints paverkas → centralt stalle (middleware eller dependency).
- `test_cacheversion_519` blockerar deploy sa lange static/index.html:s `?v=20261123` inte bumpas efter senaste JS/CSS-commit (20261125). Bump i egen patch fore nasta deploy.
- Fallna tester bor rattas i en separat session fore ny deploy av skyddet.
