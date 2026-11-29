# Kort granskning session 482

## COMMITS
20dafb5 482: sviten kors i tva faser (fas A montorsflodet, fas B kundflodet)

## FALLNA KOMMANDON
- 2026-11-10T16:40:47Z exit=1 bash -c sleep 300 \&\& tail -n 15 /tmp/svit_482.log \&\& echo \'--- fasA ---\' \&\& tail -n 5 /tmp/svit_482.log.fasA 2\>
- 2026-11-10T16:45:58Z exit=1 tail -n 5 /tmp/svit_482.log.fasB
- 2026-11-10T16:46:06Z exit=1 bash -c sleep 180 \&\& tail -n 10 /tmp/svit_482.log \&\& echo \'--- fasA sista rad ---\' \&\& tail -n 3 /tmp/svit_482.lo

## SVITEN
- 2026-11-10T16:49:16Z  3608 passed, 9 skipped, 51 warnings in 1579.04s (0:26:19)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## WL — baslinje (Nyckelord: BASLINJE)
Status: OK
## WM — rattning (Nyckelord: svit_kundflode)
Status: OK
## WN — prov, avslut (Nyckelord: granska)
Status: AVVIKELSE (forvantat passed >= 3612 och 0 failed; fick passed=3619 och failed=1; omkorning av filen ensam = 3 passed).

## FORSLAG
1. Latent flakighet: `test_skorsten_nock_475` i fas B kors parallellt med `test_samtidighet_476` via xdist. Samtidighetstestet kor tva tunga genereringar + `/health`-polling var 0,1 s, vilket halkar `test_skorsten_nock_475`:s `/api/eldstad/fasad_forhandsvisning` bakom tidsgransen for `rad_text`-uppdateringen. Alternativ:
- Markera `test_samtidighet_476` eller `test_skorsten_nock_475` med `@pytest.mark.serial` + conftest-logik sa de inte kors samtidigt (teständring; inte denna session).
- Separera fas B i tva underfaser (-n 1 + -n 4) sa samtidighetstestet kors seriellt (inte "samma xdist-installning").
- Lagga ett maxWarmup+paus i `test_samtidighet_476` fore samtidighetsdelen.
2. `scripts/svit.sh` stoppar nu servern efter fas B aven nar fas B hoppas over pa grund av tom `FAS_B_ARG` (server-start/stop sker bara om `FAS_B_ARG` har innehall). Rekommendation: lagg en eksplicit `scripts/server.sh stop` sist oavsett fas B-korning sa svit.sh alltid lamnar servern stoppad. Inte gjort i denna session (kraver koldre teständring eller ny designregel).
3. Pilotflodet mot produktion kor `KUNDFLODE=1`; sviten standar i `KUNDFLODE=0` som montorsvy. Overvag att byta default i svit.sh till `KUNDFLODE=1` nar pilotbeslutet inte langre tacker montorsflodet — men da maste alla tester som tidigare antog montorsflodet sattas i en ny fas eller fa sitt eget patchstod.
