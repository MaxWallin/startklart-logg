# Kort granskning session 308

## COMMITS
27ef9f7 feat(session308): natdiagnos.py for att undersoka Chrome-nat efter sviten

## FALLNA KOMMANDON
- 2026-10-28T12:06:30Z exit=1 ls scripts/natdiagnos.py tests/test_natdiagnos_308.py output/natdiagnos/
- 2026-10-28T12:25:54Z exit=1 pkill -f Google Chrome for Testing
- 2026-10-28T12:49:24Z exit=1 lsof -i :8000
- 2026-10-28T12:51:29Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q
- 2026-10-28T12:53:02Z exit=1 git commit -m feat\(session308\): natdiagnos.py for att undersoka Chrome-nat efter sviten
- 2026-10-28T12:54:03Z exit=1 lsof -nP -iTCP:8000

## SVITEN
- 2026-10-28T12:23:13Z  2783 passed, 5 skipped, 50 warnings in 714.73s (0:11:54)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_natdiagnos_308.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## YK — matverktyg och matning fore sviten
## YL — under och efter sviten
## YM — slutsats, tester och avslut

## FORSLAG
1. **Preflight mot icke-QUIC-host**: byt `scripts/pw_prod.py:DEFAULT_URL` fran `https://example.com/` till en host som inte listar `h3` i HTTPS-DNS-post (t.ex. `https://httpbin.org/get` eller `https://startklart.ai/health`). Nytta: slipper Chrome-QUIC-vagen helt. Risk: man testar inte sin faktiska slutmalshost — men preflight tar bara pa Chrome, inte produkten.
2. **Chrome-flagga `--disable-quic`** i `scripts/pw_prod.py:starta_chrome` (lagg till `--disable-quic` i args for alla varianter). Nytta: Chrome valjer TCP/HTTP2 direkt och undgar UDP-vagen som faller efter sviten. Risk: liten — testerna behover inte HTTP/3.
3. **Stang Playwright-Chrome i conftest-teardown** (gemensam fixture i `tests/conftest.py` som anropar `pkill -f 'Google Chrome for Testing'` i session finalize). Nytta: samlar ansvaret pa ett stalle. Risk: skulle inte lose detta problem (`pkill` i efter_rensning hjalpte inte), men hygieniskt.
