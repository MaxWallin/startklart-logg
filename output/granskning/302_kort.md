# Kort granskning session 302

## COMMITS
939882d feat(session302): adminkodens hash gors pa normaliserad kod

## FALLNA KOMMANDON
- 2026-10-27T21:47:44Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-27T21:46:07Z  2778 passed, 5 skipped, 57 warnings in 2476.19s (0:41:16)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_adminkod_hash_302.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## XO — baslinje
Status: OK
## XP — hashen och verktyget
Status: OK
## XQ — tester och avslut
Status: OK

## FORSLAG
1. Lagga en pre-commit-kontroll som verifierar att hashar i `startklart/config/pilotadmin.json` kan matcha nagon normaliserad kod (format-check pa sha256-hex, inte innehall) — fangar om nagon lagger in en okand strang som hash. Nytta: hindra 302:s rotorsak igen. Risk: lag — bara hex-regex.
2. `scripts/pilotkod.py lista-admin` som skriver ut `id` + forsta 8 tecknen i hashen for varje adminpost. Nytta: Max kan verifiera att ratt hash ligger i `pilotadmin.json` utan att oppna filen. Risk: ingen (ingen hemlighet lacker).
