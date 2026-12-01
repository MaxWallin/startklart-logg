# Rapport 712b - Deploy-godkant: hela sviten pa ko-servern 37.27.46.167

Sessionen 712 sparrades av k.sh; 712b ersatter med DEPLOY_GODKAND. Ingen deploy,
ingen kodandring, inga mejl. Produktionsservern 89.167.47.25 rordes inte.

## BIL - forkontroll

Status: OK

Serverkommando BIL:
```
8648e8f
0
ls: cannot access '/tmp/startklart_svit.pid': No such file or directory
2
```

HEAD pa servern = `8648e8f` (forvantat 8648e8f). ss-raknare for port 8000 = 0
(inga uvicorn-processer). Ingen /tmp/startklart_svit.pid. nproc = 2.

Macens svittid (ur 699/691-rapporterna):
```
output/korningar/699/rapport.md: SVIT RESULTAT: passed=4588 failed=0 errors=0 skipped=10
output/korningar/691/rapport.md: SVIT RESULTAT: passed=4588 failed=0 errors=0 skipped=10
```
Tidsangivelse saknas i bada. Mac-svittid: okand.

Nyckelord: 8648e8f - OK.

## BIM - sviten pa servern

Status: AVVIKELSE (forvantat gron svit motsvarande Macens 4588/0, fick
4143 passed / 405 failed / 32 errors / 24 skipped; SVIT STOPP)

Serverkommando BIM-start:
```
2026-11-30T10:03:12Z
pid=5931
logg=/tmp/svit_712.log
```

Starttid: 2026-11-30T10:03:12Z
Sluttid: mellan 2026-11-30T10:10:00Z (FAS B1 START observerad) och
2026-11-30T10:12:09Z (SVIT RESULTAT observerad). Pollingintervall 120 s gjorde
exakt sluttid okand - cirka 10:11-10:12Z.

Serverkommando BIM-status (slutstatus):
```
2026-11-30T10:12:09Z
=== FAS A START ===
FAS A RESULTAT: passed=4084 failed=388 errors=32 skipped=24
FAS B1 RESULTAT: passed=57 failed=17 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=59 failed=17 errors=0 skipped=0
SVIT RESULTAT: passed=4143 failed=405 errors=32 skipped=24
SVIT STOPP: skipped=24 failed=405 errors=32
                                                               [100%]
2 passed in 5.52s
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=59 failed=17 errors=0 skipped=0
SVIT RESULTAT: passed=4143 failed=405 errors=32 skipped=24
SVIT STOPP: skipped=24 failed=405 errors=32
```

FAS A: passed=4084 failed=388 errors=32 skipped=24 (383.90 s, 0:06:23 enligt
pytest-slutraden).
FAS B: passed=59 failed=17 errors=0 skipped=0 (B1 57/17 + B2 2/0).
SVIT RESULTAT: passed=4143 failed=405 errors=32 skipped=24.
Total tid: cirka 9 minuter (10:03:12Z till ~10:12Z). FAS A ensam = 6:23.

Pytest-slutrad FAS A (ur tail): `388 failed, 4084 passed, 24 skipped, 5 warnings, 32 errors in 383.90s (0:06:23)`.

Nyckelord: SVIT RESULTAT - OK.

## BIN - felanalys och avslut

Status: AVVIKELSE (BIN-fel-kommandot gav bara server-loggrader fran
migrationsvakten, inte pytest-raderna; pytest FAILED/ERROR-rader fanns i
samma loggfiler men prefixas inte med 'FAILED '/'ERROR ' pa radstart i
xdist-utdata, vilket forklarar varfor grep bara trafade server-loggen.)

Serverkommando BIN-fel:
```
ERROR    startklart.server:server.py:55 OKORDA MIGRATIONER — kor scripts/migrate.py: 006_doktyp_produktblad.sql
ERROR    startklart.server:server.py:55 OKORDA MIGRATIONER — kor scripts/migrate.py: 006_doktyp_produktblad.sql
ERROR    startklart.server:server.py:55 OKORDA MIGRATIONER — kor scripts/migrate.py: 006_doktyp_produktblad.sql
ERROR    startklart.server:server.py:55 OKORDA MIGRATIONER — kor scripts/migrate.py: 006_doktyp_produktblad.sql
ERROR    startklart.server:server.py:55 OKORDA MIGRATIONER — kor scripts/migrate.py: 006_doktyp_produktblad.sql
ERROR    startklart.server:server.py:55 OKORDA MIGRATIONER — kor scripts/migrate.py: 006_doktyp_produktblad.sql
ERROR    startklart.server:server.py:55 OKORDA MIGRATIONER — kor scripts/migrate.py: 006_doktyp_produktblad.sql
```

Gruppering per orsak (fran enda tillgangliga dataraden):
- Migrationsvakt: `006_doktyp_produktblad.sql` ar okord pa ko-serverns Neon.
  Startklart.server startar med `MIGRATIONSSPARR` under live_server, vilket
  kastar fel vid 422-tester och troligen forklarar bade de 32 errors i FAS A
  (live_server kan inte starta) och en del av de 388 failed (tester som
  forutsatter fungerande server). Inga ovriga grupper gick att bekrafta med de
  tillatna kommandona - pytest-FAILED-raderna finns i /tmp/svit_712.log.fasA
  och .fasB1, men BIN-fel-gradepet traffade dem inte.

Ingen rattning, inga omkorningar.

Serverkommando BIN-stad:
```
0
ls: cannot access '/tmp/startklart_svit.pid': No such file or directory
```

Inga uvicorn-processer kvar pa port 8000. Ingen /tmp/startklart_svit.pid.
Svit.sh stadade sjalv, inga processer dodades.

Bedomning: Nej, sviten kan inte koras pa ko-servern i stallet for Macen i dess
nuvarande skick. Skal: (1) 405 failed + 32 errors mot Macens 0/0 - ko-servern
har inte samma formatsnitt/data/konfiguration som Macen. (2) Migration 006
ar okord pa ko-serverns Neon-branch (den star 'vantar okord' i produktion
ocksa per CLAUDE.md), vilket brister live_server i FAS A. (3) Pytest kordes med
`-n 4` men nproc=2 pa servern, vilket overbokar CPU och kan ge
timeoutsfluktuationer. (4) Macens svittid ar inte dokumenterad, sa
tidsjamforelse (9 min servern mot okand Mac) ar inte avgorande.

Nyckelord: SAMLAT - OK.

## Forslag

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

## HEAD

Lokalt pa Macen: 8648e8f (main)
Servern 37.27.46.167: 8648e8f
VPS 89.167.47.25: ej kontrollerad (prompten kraver det).

git status pa Macen: (klart) - inga lokala andringar.
