# Kort granskning session 191

## COMMITS
636fa9f docs: uppdatera STATUS.md
1b896bc feat(session191,GR): granska_kort pa head-fore/head-efter + ignorera kodblock i STATUS
b5e985b chore(session191,GQ): ignorera .claude/scheduled_tasks.lock (falde baslinjen i 142)
1bd40b8 feat(session191,GP): Neon-vakten skriver till egen loggfil (undviker falsk traff via cat)
ce59593 feat(session191,GO): dela upp sammansatta kommandon i produktionskommando-hooken

## FALLNA KOMMANDON
- 2026-10-19T05:22:18Z exit=2 bash scripts/baslinje.py
- 2026-10-19T05:22:34Z exit=1 ls tests/test_produktionskommando\*.py
- 2026-10-19T05:26:34Z exit=1 grep -rn ANVAND INTE PRODUKTIONS-DB scripts/ tests/ startklart/ docs/ref/
- 2026-10-19T05:27:49Z exit=1 grep -rn PRODUKTIONS-DB . --include=\*.py
- 2026-10-19T05:30:11Z exit=1 python3 scripts/baslinje.py --head 28137cbcc341270fa4a771e2782c4f7c41cbdead
- 2026-10-19T05:32:05Z exit=1 python3 -m pytest tests/test_granska_kort_191.py -q
- 2026-10-19T05:32:52Z exit=1 python3 -m pytest tests/test_granska_kort_191.py::test_status_ignorerar_rubriker_i_kodblock -v -s
- 2026-10-19T05:33:12Z exit=1 python3 -m pytest tests/test_granska_kort_191.py::test_status_ignorerar_rubriker_i_kodblock -v -s
- 2026-10-19T05:56:49Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN

## SVITEN
- 2026-10-19T05:34:31Z  2279 passed, 1 skipped, 54 warnings in 1124.58s (0:18:44)

## TESTANDRINGAR
- Write tests/test_produktionskommando_191.py (ny)
- Write tests/test_neon_vakt_191.py (ny)
- Write tests/test_granska_kort_191.py (ny)
- Edit tests/test_granska_kort_191.py (ny)
  + ny: assert 'ska ignoreras' not in status_sek

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## GN — baslinje och gren
Status: OK.
## GO — produktionskommando-hooken delar upp sammansatta kommandon
## GP — Neon-vakten skriver till egen loggfil
## GQ — ospårade filer som fäller baslinjen
## GR — granska_kort pålitlig
## GS — svit och avslut

## FORSLAG
1. `er_produktionskommando` kan returnera det tratfade sub-segmentet sa att hookens felmeddelande visar exakt vilken del som faller — just nu visas bara det yttre kommandot.
2. Bevakaren kan skriva `head_efter` till `KLAR` fore `granska_kort`-anropet, sa att even en senare manuell `granska_kort --session <NNN>` far samma sha.
3. `scripts/neon_vakt.py` kan rotera eller tomma `logs/neon_vakt.log` nar `k.sh --ny` koer — i dag ligger gamla sessions trafftar kvar och forvirrar `antal_overtradelser_sedan`.
