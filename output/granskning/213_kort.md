# Kort granskning session 213

## COMMITS
868537c docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-20T06:06:23Z exit=2 bash scripts/baslinje.py
- 2026-10-20T06:07:06Z exit=1 python3 -m pytest tests/ -q
- 2026-10-20T06:41:57Z exit=1 python3 scripts/kontroll_rokror_213.py https://startklart.ai
- 2026-10-20T06:54:16Z exit=1 python3 scripts/kontrollera_integritet.py
- 2026-10-20T06:56:47Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-20T06:07:06Z  1 skipped (hel svit)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## JL — förkontroll
AVVIKELSE (flaky, samma mönster som 116/209/211) — stoppar inte deployen.
## JM — deploy
Status: OK.
## JN — kontroll i fem kommuner
Status: OK.
## JO — montörsflödet stängt
Status: OK.
## JP — dokumenten
Status: OK.
## JQ — avslut
AVVIKELSE: 48 Contura-rader har kvar flaggan `endast_ytterdiameter` efter session 210s inläsning av `rokror_diameter_mm=150`. Datafel i registret, inte deploy-regression. Redovisas, rättas inte.

## FORSLAG
1. På modeller med **både** `rokror_diameter_mm` och `stos_ytterdiameter_mm` visas i produktion samtidigt både förifyllningsraden och stos-ledtexten (sett på Contura 510 Style). Session 211 flaggade detta som förslag; dölj ledtexten när förifyllning sker.
2. Lägg till `--modell`-flagga i `scripts/e2e_prod.py` så att deploy-rapporterna kan göra extra-kontroller (510 Style/i20/Allmoge 520) utan engångsskript. Session 213 krävde `scripts/kontroll_rokror_213.py`.
3. 48 Contura-rader har kvar `endast_ytterdiameter`-flaggan trots att session 210 skrev in `rokror_diameter_mm=150`. Datalägesfix via engångsscript som rensar flaggan, `--apply --bekrafta 48` efter torrkörning.
