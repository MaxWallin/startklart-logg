# Kort granskning session 541

## COMMITS
3d2458b 541: skicka handlingarna till kunden (KUNDFLODE)

## FALLNA KOMMANDON
- 2026-11-15T05:42:51Z exit=2 grep -l iphone\\\|mobile_viewport /Users/max/StartKlart/tests/
- 2026-11-15T05:45:42Z exit=1 python3 /Users/max/StartKlart/scripts/mejl_demo_541.py

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_mejl_kund_541.py (ny)
- Write tests/test_mejl_kund_541_playwright.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AFP — kartlaggning (nyckelord: KUNDFLODE)
Status: OK.
## AFQ — bygg (nyckelord: Skicka handlingarna till kunden)
Status: OK.
## AFR — dokument (nyckelord: STATUS)
Status: OK.
## AFS — avslut (nyckelord: granska)
Status: OK.

## FORSLAG
- Deploy 536c maste kontrollera pa VPS innan deploy: `MEJL_TRANSPORT` sta kvar som `rest` (ALDRIG `mock` i produktion), `MEJL_FRAN=handlingar@startklart.ai`, `CF_EMAIL_TOKEN` finns i `/opt/startklart-secrets/mejl.env`, `CF_ACCOUNT_ID` korrekt. `MEJL_KUND_MAX_PER_TIMME` behover inte sattas (default 5). Testmejl till `info@startklart.ai` efter Maxs godkannande — INTE innan.
- Reservvagen `/h/kund/{token}` lagrar nu lank-mappningen pa fil i `output/kund_lankar/`. Pa VPS maste den katalogen ligga pa en volym som overlever omstart, och gallring (t.ex. via `gallra_cron.sh`) bor rensa lankar med utgang > idag.
- JS-valideringen `_eldKundValideraEpost` speglar serverns `validera_epost` men ar inte en delad kalla. Aven om reglerna ar identiska idag kan de glida isar — overvag en separat test som kor bada mot samma inputs-lista.
- Rate-limit `_KUND_TIDER` ar in-memory och nollstalls vid serverstart. Pa VPS med en enda uvicorn-process racker det, men vid flera workers eller vid omstart under ett angrepp slipper angriparen bort 429. Overvag att flytta till db eller en liten kv-fil om detta blir ett problem.
