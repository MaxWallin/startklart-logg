# Kort granskning session 360

## COMMITS
07a6cff docs: kontroll av produktion (session 360)

## FALLNA KOMMANDON
- 2026-11-02T16:26:04Z exit=1 python3 output/e2e_prod_360/kor.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_360/0160/
- 2026-11-02T16:31:11Z exit=1 python3 output/e2e_prod_360/kor.py --bas https://startklart.ai --kommun 0162 --ut output/e2e_prod_360/0162/ --rokkanal b

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## FC — forkontroll (BASLINJE)
Status: OK.
## FD — kontroll i produktion (e2e_prod_360)
Status: AVVIKELSE (planritning: textrad om innervägg överlappar legendboxen; rumsnamn utan å/ä/ö).
## FE — avslut (granska)
Status: OK.

## FORSLAG
1. **e2e_prod.py: försök goto på nytt vid timeout mot https://startklart.ai/** — 0162 timade ut en gång på `page.goto` under FD punkt 1 (`Page.goto: Timeout 30000ms exceeded`) men gick igenom direkt vid retry. Lägg till en inbyggd retry på `page.goto`/`satt_pilotcookie` (max 2 omgångar) med samma `--no-proxy-server`-flagga. Nytta: färre AVVIKELSE i rapporten från rena nätverkstoppar; risk: ingen (produktionen svarar lika).
2. **Flytta legendboxen i planritning_inomhus.py så (brännbar)-textraden inte överlappar den** — textraden om innervägg (`Innervägg inom 1 m från eldstaden: framför, vänster (brännbar).`) läggs i övre delen av ritningen och överlappar visuellt legendboxen (`Yttervägg insida` + `Brandavstånd 500 mm`). Antingen (a) förkorta `(brännbar)` till `(br.)`/flytta legenden till övre vänstra hörnet, eller (b) placera textraden under ritningen. Nytta: tydligare planritning i både PDF och render; risk: liten layoutändring kan påverka `tests/test_planritning_pilar_355.py:overlap`.
3. **Rendera planritningen i FD-skriptet via samma PDF-utdata som FD punkt 1-körningen** — kräver `--innervagg-ja` på minst en 0160-körning för att visa A-området. Idag kör sessionen två 0160-körningar (en utan och en med innerväggsflaggor). Lägg till `--innervagg-ja framfor,vanster` som default för pilotverifiering (0188 kan behålla `nej`). Nytta: en körning per kommun räcker för att verifiera både tabellutseende och planritning med A-område; risk: ingen för resultatsidan — bara ritningen förändras.
HEAD lokalt: 07a6cffcd0c3cd23a3d2ebd30e4c80909cd46c28
origin/main: 07a6cffcd0c3cd23a3d2ebd30e4c80909cd46c28
VPS: ej kontrollerad.
