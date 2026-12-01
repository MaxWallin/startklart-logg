# Kort granskning session 712b

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-30T10:12:17Z exit=2 ssh ko@37.27.46.167 ss -ltn \| grep -c \":8000 \" \|\| true\; ls -la /tmp/startklart_svit.pid 2\>\&1

## SVITEN
- 2026-11-30T10:09:55Z  24 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BIL - forkontroll
Status: OK
## BIM - sviten pa servern
Status: AVVIKELSE (forvantat gron svit motsvarande Macens 4588/0, fick
## BIN - felanalys och avslut
Status: AVVIKELSE (BIN-fel-kommandot gav bara server-loggrader fran

## FORSLAG
1. Kor `scripts/migrate.py` mot ko-serverns Neon-branch forst (med Maxs
explicita godkannande; Claude Code rakar aldrig --apply utan prompt).
Det bor ta bort stora delar av fasA-errors.
2. Satt `-n 2` (eller lat svit.sh detektera nproc) pa ko-servern sa pytest-xdist
inte overbokar.
3. Infor tidslogg i svit.sh (ISO starttid/sluttid i /tmp/svit_<NNN>.log) sa
bade Mac och server far jamforbar tid i rapporterna.
4. Lagg till en andra BIM-status-polling pa 30 s precision (eller skriv
`date -u +%FT%TZ >> $LOGG` fore och efter varje fas) sa exakt sluttid gar
att avlasa i senare analys.
5. Analysera fasA.log-filen med en separat prompt dar "grep FAILED tests/"
kommandon ar explicit tillatna - de 388 fasA-felen behover grupperas per
fil/rot (typsnitt, Playwright-sokvagar, fixturers filsystem, DB-migration)
for att avgora om ko-servern kan bli Macens ersattare.
6. Macens referenstid bor dokumenteras i nasta 71x-svit (t.ex. via `time
bash scripts/svit.sh ...`) sa tidsjamforelsen blir meningsfull.
