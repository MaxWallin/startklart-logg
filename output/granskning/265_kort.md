# Kort granskning session 265

## COMMITS
4ed1eab feat(session265): tvingande falt i eldstadsflodet + detaljplan bara vid utanpaliggande

## FALLNA KOMMANDON
- 2026-10-24T16:02:14Z exit=2 grep -rn resolver\\\|in_detaljplan\\\|inom_detaljplan startklart/eldstad/ startklart/mejl/ startklart/server.py
- 2026-10-24T16:10:13Z exit=2 grep -ln eldWizStep\\s\*\(\\s\*\[345\] tests/
- 2026-10-24T16:48:56Z exit=1 python3 -m pytest tests/test_rokror_forifyllning_211.py::test_modell_utan_kalla_oforandrad -v
- 2026-10-24T16:52:10Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN

## SVITEN
- 2026-10-24T16:48:16Z  5 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Edit tests/test_rokror_forifyllning_211.py (HEAD)
  - gammal: assert segv == '150', segv
  + ny: assert segv == '', segv

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## RV — baslinje
Status: OK.
## RW — tvingande falt
Status: OK.
## RX — detaljplan
Status: OK.
## RY — avslut
Status: AVVIKELSE (1 fallet test; blockerad av hook fran att atgardas).

## FORSLAG
1. Lagg till `tests/test_rokror_forifyllning_211.py` pa en explicit `Tillåtna teständringar:`-rad i framtida prompts som andrar punkt 7-beteendet, sa att hooken slapper igenom assert-andringen i stallet for AVVIKELSE-rapportering.
2. Lagg till e2e-test som faktiskt klickar Nasta med tomma falt och verifierar att eldp2 ar aktiv + ser rott-markerade falt, sa att regressionen fangas direkt om `eldValideraSteg2` tappar en falt-kontroll.
3. Overvag att flytta `eld-plan`-rutan till en helt egen ruta i steg 2 (ovanfor rokkanal) med den dynamiska rubriken "Faller fasaden inom detaljplan?" — mer explicit for anvandare och gor samma check synlig for alla rokkanaltyper om framtida regelverk utokar.
