# Kort granskning session 476

## COMMITS
94c7e56 476: generators-routar kors i tradpool sa servern inte blockerar /health under generering

## FALLNA KOMMANDON
- 2026-11-10T06:26:53Z exit=1 python3 /tmp/476_baslinje.py
- 2026-11-10T06:34:17Z exit=1 python3 -m pytest tests/test_samtidighet_476.py tests/test_frontend_kontrakt.py tests/test_etjanst.py tests/test_kundflo

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_samtidighet_476.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## VP — baslinje (BASLINJE)
Status: OK.
## VQ — rattning (threadpool)
Status: OK.
## VR — tester, avslut (granska)
Status: OK.

## FORSLAG
- `TokenManager` saknar lock. Enkel forbattring: `threading.Lock` runt uppdateringen av `self._token` och `self._expires_at` for att undvika att tva samtidiga 401 vid cold start startar tva token-byten parallellt. Idag verkar oskadligt, men blir prydligare och spar en requests.post vid race.
- Cold-start-tiden for forsta genereringen (1,48 s max `/health` innan varmup) beror troligen pa lazy imports + matplotlib-font-init. En valfri varmup pa server-startup (en dummy fasadritning) skulle ge < 1 s aven for allra forsta requesten.
