# Kort granskning session 731

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-12-01T13:51:50Z exit=1 python3.12 -m pytest /Users/max/StartKlart/tests/test_os_kvalitet_444.py /Users/max/StartKlart/tests/test_nvi_kandidat_5
- 2026-11-30T11:42:58Z exit=2 ssh ko@37.27.46.167 ss -ltn \| grep -c \":8000 \" \|\| true\; ls -la /tmp/startklart_svit.pid 2\>\&1
- 2026-12-01T14:16:43Z exit=1 bash -c ls -la /tmp/svit_731.log /tmp/svit_731.log.\* /tmp/startklart_svit.pid 2\>\&1

## SVITEN
- 2026-12-01T14:21:48Z  4658 passed, 21 skipped, 51 warnings in 1585.69s (0:26:25)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BKS - orsak
Status: OK
## BKT - rattning
Status: OK
## BKU - commit
Status: OK (ingen commit).

## FORSLAG
- Lagg till ett preflight-grep i svit.sh (eller eget skript) som bryter tidigt om nagon av de 22 referenserna i `docs/os/*.md` saknas lokalt. Ger samma felmeddelande for alla miljoer (Mac, server) och visar exakt vilken fil.
- Lagg samman `/tmp/svit_NNN.log.fasA` + `.fasB1` + `.fasB2` till `/tmp/svit_NNN.log.full` i slutet av svit.sh sa att en enda grep hittar FAILED-raden med fil+rad.
- `test_os_kvalitet_444.test_varje_kallhanvisning_fil_pekar_pa_existerande_fil` provar aven refs i `output/natt/backlog.md` etc. Overvag att hoja felmeddelandet sa att det sager "saknas (gitignored - rsync?)" nar filen ligger under en gitignored mapp, for snabbare rotorsaksanalys.
