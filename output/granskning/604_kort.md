# Kort granskning session 604

## COMMITS
812438e docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-23T06:44:07Z exit=1 bash -c for s in 594 595 595b 596 602 602b 602c 603\; do echo \"=== \$s ===\"\; tail -5 /Users/max/StartKlart/output/ko/
- 2026-11-23T07:18:40Z exit=1 git -C /Users/max/StartKlart add STATUS.md docs/status_arkiv.md output/korningar/604/rapport.md output/granskning/604.md

## SVITEN
- 2026-11-23T07:06:30Z  10 skipped (hel svit)
- 2026-11-23T07:11:03Z  10 skipped (hel svit)
- 2026-11-23T07:11:23Z  10 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ASU — forkontroll
AVVIKELSE: `output/ko/595b/` och `output/ko/602c/` har `AVBRUTEN`-fil (orsak "processen finns inte (omstart?)") men bada rapport.md slutar med `SAMLAT: OK` och commits (`47e32d3`, `fadc208`) ligger pa main. Sessionerna fullfordes och godkandes offline. Fortsatter per spec (sessionerna klara enligt rapport-filerna).
## ASV — deploy
Status: **EJ KORD** (orsak: ASU STOPP; "Sviten kors inte om"; inget mot servern utover ASU/ASY). Nyckelord: migrations.
## ASW — kontroll efter deploy
Status: **EJ KORD** (orsak: ASV ej kord). Nyckelord: e2e_prod_604.
## ASX — dokumenten
Status: **OK**. Nyckelord: COMMITS.
## ASY — avslut

## FORSLAG
- 13 fallna svittester speglar de tre kundgranskade orsakerna i 594-603: (1) nya pilotkommuner Lulea (596) + Ostersund (595) breddar `_PILOT_NAMN` och 422-texten; (2) 595b officiellt kommunnamn bytte nominativ mot possessiv form i guidens rubrikrad; (3) 602 kommunspecifika handlingar + 594 produktbladssprak la till NVI-regelforekomster. Oppna en ny session som uppdaterar `tests/test_pilotkommuner_180.py` (forvantad lista nu 10 kommuner), `tests/test_guide_rivning_rattning_246.py` (possessivformen), `tests/test_etjanst.py:253` (422-texten), `tests/test_rivning_sista_sidan_250.py:80` (rubrikraden), `tests/test_entreprenor_bara_namn_591.py:55` (cacheversion `20261122e`), `tests/test_kommunprofil_571.py` (baslinjen via `scripts/baslinje.py --skriv` efter manuell granskning av diffen) och `data/regler/_sparrar/_kanda_forekomster.json` (de tva nya NVI-raderna i `startklart/routes/eldstad.py`).
- Sparrade `AVBRUTEN`-markor (595b, 602c) trots fullfort arbete pa main kommer fran vakten som flyggar sessioner vars process inte lever langre. Overvag att vakten bara markerar om `rapport.md` saknar `SAMLAT: OK`-raden; nuvarande falska AVBRUTEN kraver manuell tolkning i varje deploy-granskning.
- `scripts/svit.sh` loggar bara slutraden fran pytest (ingen `-v` eller `-rF`). STOPP-granskningen tvingades leta efter `_____`-rubriker i loggen. Overvag `-rF` eller `-rN` for att fa lista pa fallna tester direkt vid slutraden.
