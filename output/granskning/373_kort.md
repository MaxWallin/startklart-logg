# Kort granskning session 373

## COMMITS
27c7322 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-03T13:02:31Z exit=141 git log --oneline origin/main
- 2026-11-03T13:27:54Z exit=1 python3 output/e2e_prod_373/gu2.py
- 2026-11-03T13:35:01Z exit=1 python3 -m scripts.chrome_preflight
- 2026-11-03T13:53:51Z exit=1 lsof -i :8000
- 2026-11-03T13:54:19Z exit=1 lsof -i :8000
- 2026-11-03T14:00:17Z exit=141 git log --oneline origin/main
- 2026-11-03T14:02:37Z exit=1 lsof -i :8000

## SVITEN
- 2026-11-03T13:23:23Z  3070 passed, 9 skipped, 51 warnings in 1104.05s (0:18:24)
- 2026-11-03T14:00:23Z  3070 passed, 9 skipped, 51 warnings in 1104.05s (0:18:24)
- 2026-11-03T14:02:17Z  3070 passed, 9 skipped, 51 warnings in 1104.05s (0:18:24)
- 2026-11-03T14:06:28Z  3070 passed, 9 skipped, 51 warnings in 1104.05s (0:18:24)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## GS — forkontroll
Status: OK (passed).
## GT — deploy
Status: OK (migrations).
## GU — kontroll efter deploy
Status: AVVIKELSE pa punkt 4 (preflight misslyckades, ingen e2e); punkterna 1-3 OK. e2e_prod_373.
## GV — dokumenten
Status: OK (COMMITS).
## GW — avslut
Status: OK (granska).

## FORSLAG
1. Chrome i kön saknar natverksatkomst → `scripts.chrome_preflight` misslyckas konsekvent i deploy-sessioner. Overvag en spec-flagga `PREFLIGHT_PAKRAV=nej` som direkt markerar GU 4 som AVVIKELSE utan att prova. Nytta: tydligare rapporter. Risk: att missa visuella regressioner nar natet ar uppe.
2. En `--runs-mot-prod` i `scripts/e2e_prod.py` som anvander requests direkt mot `/api/generate/eldstad` (som `gu2.py` gjorde) skulle gora GU 2 generisk utan egna hjalpskript varje gang. Nytta: aterbrukbart. Risk: kraver product_id-lookup via `/api/produkter/eldstad/modeller` och ingen UI-tackning.
3. Overvag en kodblock-regel i `scripts/hooks/kontrollera_rapport.py` som sanktionerar att ett kodblock far spanna flera loggposter. Nytta: rapporter kan grupperas semantiskt istallet for per-kommando. Risk: svaagare skydd mot fabricerad utdata.
