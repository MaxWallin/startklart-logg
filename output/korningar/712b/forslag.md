Kor `scripts/migrate.py` mot ko-serverns Neon-branch forst (med Maxs
explicita godkannande; Claude Code rakar aldrig --apply utan prompt).
Det bor ta bort stora delar av fasA-errors.
Satt `-n 2` (eller lat svit.sh detektera nproc) pa ko-servern sa pytest-xdist
inte overbokar.
Infor tidslogg i svit.sh (ISO starttid/sluttid i /tmp/svit_<NNN>.log) sa
bade Mac och server far jamforbar tid i rapporterna.
Lagg till en andra BIM-status-polling pa 30 s precision (eller skriv
`date -u +%FT%TZ >> $LOGG` fore och efter varje fas) sa exakt sluttid gar
att avlasa i senare analys.
Analysera fasA.log-filen med en separat prompt dar "grep FAILED tests/"
kommandon ar explicit tillatna - de 388 fasA-felen behover grupperas per
fil/rot (typsnitt, Playwright-sokvagar, fixturers filsystem, DB-migration)
for att avgora om ko-servern kan bli Macens ersattare.
Macens referenstid bor dokumenteras i nasta 71x-svit (t.ex. via `time
bash scripts/svit.sh ...`) sa tidsjamforelsen blir meningsfull.
