Cache ortofoto-mosaiken per fastighet (`data/cache_ortofoto/<fastighetsnyckel>.tif`, TTL 24 h) sa att kundens forhandsvisning i steg 1 ateranvands i generate — spar ~1,5-3 s per generate.
Parallelisera `fetch_ortofoto`/`lm.find_granspunkter`/`lm.find_byggnader_within`/`lm.find_byggnader_near` via `asyncio.to_thread` i `/api/generate/eldstad` — spar ~1,0 s.
Lagg en spinner-text `'Hamtar ortofoto 1/5...'` → `'5/5 ...'` i knappen under generate sa att 6-9 s kanns kortare, aven innan optimeringarna gjorts.
--
HEAD lokalt: `566f5a5` (docs: uppdatera CLAUDE.md och STATUS.md)
origin/main: `566f5a5` (= HEAD lokalt)
VPS: `83586f4` (sedan 2026-10-17 session 177, enligt CLAUDE.md — ej uppdaterad i denna session, ingen deploy)
