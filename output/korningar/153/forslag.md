Lägg till en autouse-fixture i `tests/conftest.py` som rensar `startklart.routes.eldstad._etjanst_mapp_cache` efter varje test. Nytta: ingen framtida testfil kan läcka cachen. Risk: minimal — cachen fylls på nytt vid behov.
Add en TTL-gräns på `_etjanst_mapp_cache` eller `functools.lru_cache(maxsize=N)` istället för en global dict. Nytta: tydligare semantik, mindre risk för läckor. Risk: kan påverka cold-start-prestanda.
Lägg in en liten FastAPI-middleware som loggar `request duration` för `/api/generate/eldstad` lokalt (bakom miljöflagga). Nytta: enkelt att se om server-tiden kryper över 15 s under last. Risk: ingen vid flagga av; produktion opåverkat.
HEAD lokalt: `dc31a13 docs: uppdatera CLAUDE.md och STATUS.md`
origin/main: `dc31a13 docs: uppdatera CLAUDE.md och STATUS.md`
VPS: oförändrad — commit `806185e` (session 148) kör sedan 2026-10-15 med `KUNDFLODE=1`. Session 153 deployas inte (ingen produktionspåverkan; fix i tests/).
