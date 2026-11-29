# Kort granskning session 335

## COMMITS
84716f0 docs: kontroll av produktion (session 335)

## FALLNA KOMMANDON
- 2026-10-30T16:41:45Z exit=1 ls output/e2e_prod_328/kor.py
- 2026-10-30T16:42:19Z exit=1 ls output/e2e_prod_307/0160/
- 2026-10-30T16:53:26Z exit=1 python3 output/e2e_prod_335/extra/kor_steg3.py iphone_invid
- 2026-10-30T17:06:23Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN

## SVITEN
- 2026-10-30T16:43:01Z  2814 passed, 5 skipped, 36 warnings in 723.51s (0:12:03)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BV — forkontroll
Status: OK
## BW — kontroll i produktion
Status: OK
## BX — avslut
Status: OK

## FORSLAG
1. **`output/e2e_prod_335/extra/kor_steg3.py` kan generaliseras** — den innehåller en komplett driver av steg 1-2 + placering invid längsta inre kant + hämtning av zip. Den är användbar i varje framtida deploy-kontroll som vill verifiera UI-beteendet mot alla fem kommuner. Nytta: deterministisk UI-kontroll utan att vänta på Max-skärmbild. Risk: ingen; nytt skript, inga regler brutna.
2. **`scripts/e2e_prod.py` kunde få en flagga `--stanna-vid-steg 3`** så att det nuvarande `--skicka`-löst-flödet kan stoppas före `_klicka_canvas`-anropet för specialdrivare. Nytta: fler kontroller kan återanvända e2e_prod helpers utan att behöva kopiera `_fyll_eldstad` till en lokal variant. Risk: ingen; befintligt beteende oförändrat utan flaggan.
3. **Pilot-rutan på startsidan** har rubrik "Pilot" i stället för "Pilotkod" eller "Testläge" — vilket kan förvirra nya kunder. Men spec för 335 säger "redovisa, rätta inte", så lämnas till nästa UX-pass. Nytta: tydligare första intryck. Risk: ingen; textändring.
