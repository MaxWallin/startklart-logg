# Kort granskning session 564

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-19T00:04:39Z exit=141 grep -rn -i PERMETER output/korningar/ startklart/ scripts/ data/
- 2026-11-19T00:06:52Z exit=1 ls /Users/max/StartKlart/output/kartlaggning_564/
- 2026-11-19T00:08:17Z exit=2 python3 scripts/granska.py

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AKD - Gren
Status: OK. Nyckelord: natt/2026-11-19.
## AKE - DoP-nummerformat i skripten (verktyg)
Status: OK (ingen kodandring; forslag redovisas). Nyckelord: DOPSE.
## AKF - scripts/e2e_prod.py --befintlig-hojd (verktyg)
Status: OK. Nyckelord: --befintlig-hojd.
## AKG - Forslag: Playwright-fas i svit.sh
Status: OK. Nyckelord: svit_forslag.md.
## AKH - Avslut
Status: OK. Nyckelord: granska.

## FORSLAG
1. **AKE-fortsattning (ny session):** utvidga `startklart/dop/parser.py` med _RE_FMT_E (`NNN-DOP-YYYY-MM-DD`) och _RE_FMT_F (`DOPSE-<klass>-CPR-<siffror>`). Skriv tester `tests/test_dop_format_564.py` + eventuellt uppdatering av `tests/test_dop_format_*.py` om nagot finns. Kor `scripts/kontrollera_integritet.py` for att se att Schiedel PERMETER 25 Bet.1-7 FEL forsvinner. Kraver spec och Maxs godkannande (parsern ar produktionskod).
2. **AKG-fortsattning (efter deploy 562d):** applicera patchen i `output/kartlaggning_564/svit_forslag.md` pa scripts/svit.sh. Kraver Maxs godkannande och minst en verifierad svitkorning pa natt-/verktygsgren.
3. **Tidsmatning:** en isolerad svitkorning efter fas C-infora som visar att fas A tar lagre tid an idag (mindre xdist-tryck) kan underbygga motiveringen.
