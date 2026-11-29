# Kort granskning session 279

## COMMITS
cc04568 feat(session279): chrome_preflight.py och pw_prod.py (gemensam Chrome-start)

## FALLNA KOMMANDON
(inga)

## SVITEN
- 2026-10-25T17:51:47Z  2653 passed, 5 skipped, 57 warnings in 1837.38s (0:30:37)
- 2026-10-25T17:51:50Z  2653 passed, 5 skipped, 57 warnings in 1837.38s (0:30:37)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_chrome_preflight_279.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## UE — baslinje och matning (BASLINJE)
Status: AVVIKELSE (261/269/275/278:s timeout kunde inte reproduceras i baslinjen — alla sex varianter 200)
## UF — orsak och rattning (preflight)
Status: OK
## UG — avslut (granska)
Status: OK (sviten gron; preflight efter sviten foll — AVVIKELSE som reproducerar 278 UA)

## FORSLAG
1. Lagg till en liten `/health`-liknande "pre-chrome"-stub: `scripts/chrome_preflight.py --tyst` som returnerar exit 0/1 utan utskrift kan vara anvandbart som bevakare-steg innan e2e_prod.py. Nytta: entydig gate i deploy via kon. Risk: en till flagga att dokumentera.
2. Infora en engangsresa `_force_dns_prewarm` i `scripts/pw_prod.py` (hamta IP for example.com via `socket.gethostbyname` innan Chrome startar). Nytta: isolerar om timeout-biten sitter i Chromes DNS-stack vs TCP. Risk: om en resolver har stangt natet gor stegets fel otydligt.
3. Logga chrome-pid och exit-signal i preflight (p.start, p.terminate om timeout) i stallet for att enbart falla pa Page.goto. Nytta: visar om Chrome-processen hinner starta innan nat-trafiken dor. Risk: lite mer kod — langs just den linje som 60-radersgransen klipper.
HEAD lokalt: `cc04568`
origin/main: `cc04568`
VPS: ej kontrollerad
