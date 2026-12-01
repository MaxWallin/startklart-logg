# Kort granskning session 714

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-30T11:42:58Z exit=2 ssh ko@37.27.46.167 ss -ltn \| grep -c \":8000 \" \|\| true\; ls -la /tmp/startklart_svit.pid 2\>\&1

## SVITEN
- 2026-11-30T11:40:36Z  16 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BIP - Chrome
Status: OK
## BIQ - output/
Status: OK
## BIR - sviten
Status: OK
## BIS - felanalys
Status: OK

## FORSLAG
- I nasta session: ratta de 4-6 testerna som hardkodar `/Users/max/startklart` sa att de tar sokvag fran miljovariabel eller `Path(__file__)`.
- Undersok playwright-timeout (5000 ms) i det enda kvarvarande fallet - oka marginalen eller gor testet mindre kansligt for kallstart av servern.
- `test_os_kvalitet_444` och `test_nvi_kandidat_507` ar riktiga AssertionError enligt promptens bakgrund - ratta dem separat.
