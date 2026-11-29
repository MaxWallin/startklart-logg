# Kort granskning session 309

## COMMITS
ac81f17 feat(session309): prov med --disable-quic + sok systempaverkan

## FALLNA KOMMANDON
- 2026-10-28T13:48:05Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## YN — prov medan felet pagar (disable-quic)
Status: AVVIKELSE (Forvantat att --disable-quic skulle ta bort QUIC-forsoken; faktiskt att QUIC-forsoken kvarstar och timeouten slar in anda).
## YO — systempaverkan i testerna (rg)
Status: OK (sokning gjord; inget behovde andras).
## YP — avslut (granska)
Status: OK (allt klart).

## FORSLAG
- Rotorsak till Chrome-hanget ligger uppenbart djupare an Chrome-flaggor; samre a dyka ner i macOS Network Framework / mDNSResponder efter Max omstart och gora halveringssokning av sviten med `pytest --collect-only --co` + `-k` for att identifiera felet.
- Overvag att installera Playwrights webkit (`playwright install webkit`) som fallback-browser for e2e-prod — da kan `scripts/pw_prod.py` ha en `webkit`-variant som sista utvag nar Chrome ar oanvandbar efter sviten.
- Netlog visar `QUIC_CONNECTION_CANCELLED` fastan `--disable-quic` ar satt — vart att kolla om Chrome gor ett `h3_ok` -check mot HTTPS-RR innan flaggan tilltampas. Kan bli en separat Chrome-bugg-rapport om det bekraftas.
