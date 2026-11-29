# Kort granskning session 178

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-17T15:19:46Z exit=1 python3 scripts/tid_178.py
- 2026-10-17T15:43:17Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-17T14:53:32Z  2220 passed, 1 skipped, 54 warnings in 921.79s (0:15:21)
- 2026-10-17T15:21:07Z  2228 passed, 1 skipped, 54 warnings in 1023.52s (0:17:03)

## TESTANDRINGAR
- Write tests/test_fasad_siffror_178.py (ny)
- Edit tests/test_fasad_siffror_178.py (ny)
  - gammal: assert v == '275', v
  + ny: assert v == '27', v
- Write tests/test_fasad_siffror_178.py (ny)
- Write tests/test_steg3_mittlinje_178.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. Cache ortofoto-mosaiken per fastighet (`data/cache_ortofoto/<fastighetsnyckel>.tif`, TTL 24 h) sa att kundens forhandsvisning i steg 1 ateranvands i generate — spar ~1,5-3 s per generate.
2. Parallelisera `fetch_ortofoto`/`lm.find_granspunkter`/`lm.find_byggnader_within`/`lm.find_byggnader_near` via `asyncio.to_thread` i `/api/generate/eldstad` — spar ~1,0 s.
3. Lagg en spinner-text `'Hamtar ortofoto 1/5...'` → `'5/5 ...'` i knappen under generate sa att 6-9 s kanns kortare, aven innan optimeringarna gjorts.
---
HEAD lokalt: `566f5a5` (docs: uppdatera CLAUDE.md och STATUS.md)
origin/main: `566f5a5` (= HEAD lokalt)
VPS: `83586f4` (sedan 2026-10-17 session 177, enligt CLAUDE.md — ej uppdaterad i denna session, ingen deploy)
