# Kort granskning session 252

## COMMITS
efff8cb feat(session252): specmallens tre nya regler + baslinje.py defaultar HEAD

## FALLNA KOMMANDON
- 2026-10-23T11:05:43Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN

## SVITEN
- 2026-10-23T11:02:53Z  2602 passed, 1 skipped, 59 warnings in 1957.85s (0:32:37)

## TESTANDRINGAR
- Write tests/test_baslinje_head_252.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## PS — baslinje
Status: OK
## PT — specmall och baslinje.py
Status: OK
## PU — avslut
Status: OK

## FORSLAG
1. Lagga `logs/STOPP` i `.gitignore` finns redan; overvag att lata `scripts/baslinje.py` utan `--head` endast skriva STOPP i ett `--strikt`-lage sa att en manuell "visa HEAD"-korning (som den som fallit i session 243, 244, 246) inte skriver STOPP och sedan sparrar hooken.
2. `scripts/granska.py` kan sortera fallna kommandon pa cmd forst och sedan tid, sa att samma kommando som fallit flera ganger samlas i granskningen.
3. En snabb avstamning av `requests`/`httpx`-anrop i `scripts/`-tradet mot regeln `Stang aldrig av TLS-verifiering` kan automatiseras med en `tests/test_tls.py` som grep:ar efter `verify=False` och `CERT_NONE` i spar av skriptfiler.
HEAD lokalt: `efff8cbe748a2d55042d8018c931ad1bd2095fb8`
origin/main: `efff8cbe748a2d55042d8018c931ad1bd2095fb8`
VPS: ej kontrollerad
