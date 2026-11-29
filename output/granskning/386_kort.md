# Kort granskning session 386

## COMMITS
30f5508 data(session386): Contura rokror 150 mm i registret (124 rader)

## FALLNA KOMMANDON
- 2026-11-04T09:49:38Z exit=1 python3 output/korningar/386/dumpa_fore.py
- 2026-11-04T09:54:50Z exit=1 python3 -m pytest tests/test_skriv_rokror_384.py tests/test_rokror_stos150_282.py tests/test_rokror_forifyllning_211.py 
- 2026-11-04T09:59:15Z exit=1 git ls-files --error-unmatch logs/server.pid
- 2026-11-04T09:59:54Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## IJ — BASLINJE
Status: OK.
## IK — rokror_diameter_mm
Status: AVVIKELSE. Forvantat 0 Contura med flaggan `endast_ytterdiameter` kvar, fick 82 (48 A-rader avflaggade; 76 B-rader fick diam=150 men flaggan ror UPDATE_B inte; integritetsskriptet rapporterar `KAND: 76 Contura med endast_ytterdiameter`). Ovriga kontroller OK: 124 nya varden + kalla, C orort (0 diff), stos orord, andra tillverkare orora, 124 aterstalls i dry-run.
## IL — granska
Status: OK.

## FORSLAG
- UPDATE_B i `scripts/skriv_rokror_384.py` tar inte bort `endast_ytterdiameter` ur `flaggor`; 76 B-rader behaller flaggan trots att de nu har `rokror_diameter_mm=150`. En session som utokar UPDATE_B med `jsonb_set(..., '{flaggor}', COALESCE(specs->'flaggor','[]'::jsonb) - 'endast_ytterdiameter')` tar bort den. Nytta: Contura-flagga slutar efter att verklig uppgift finns. Risk: `tests/test_skriv_rokror_384.py` innehaller fore/efter-dumpar som behover uppdateras.
- Faktarutans rad for rokrorsdiameter ar inte infogad i UI:t annu (planerat forst for session 387 enligt 384-kartlaggning). `test_rokror_forifyllning_211` och `test_rokror_stos150_282` faller tills faktarutan och borttagandet av sektionen ar klara.
- `logs/server.pid` dyker upp som untracked vid `git status`. Att lagga till `logs/server.pid` (eller `logs/*.pid`) i `.gitignore` tystar bruset. Nytta: ren status. Risk: inga.
