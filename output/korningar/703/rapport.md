# Session 703 - rapport

Nyckelord BHP: filter
Nyckelord BHQ: sakerhet
Nyckelord BHR: SAMLAT

## BHP - filter

Status: OK

Lade till `--exclude='natdiagnos/'` och `--exclude='*netlog*'` i rsync-raden i `scripts/backup_logg.sh` (foerst av exclude-reglerna, fore `--include='*/'` sa att de fangar in natdiagnos/ som katalog och alla netlog-filer). Lade till `--delete-excluded`. Lade till `/Users/max/startklart-logg/output/kartlaggning_700/plan.md` i `TILLATNA` i `scripts/backup_logg_sakerhet.py`.

Forsta koer av `backup_logg.sh`: exit 2 fran sakerhetsscannern, 42 traffar kvar under `output/natdiagnos/` eftersom exclude-reglerna stod efter `--include='*/'` och `--include='*.json'` (rsync first-match wins). Flyttade `--exclude='natdiagnos/'` och `--exclude='*netlog*'` till forst, korde om.

Andra koer:

```
bash scripts/k.sh bash /Users/max/StartKlart/scripts/backup_logg.sh; echo RC=$?
RC=0
```

Verifiering:

```
bash scripts/k.sh bash -c "find /Users/max/startklart-logg/output -name '*netlog*' | wc -l"
0

bash scripts/k.sh ls /Users/max/startklart-logg/output/natdiagnos 2>&1; echo RC=$?
ls: /Users/max/startklart-logg/output/natdiagnos: No such file or directory
RC=1
```

## BHQ - sakerhet

Status: OK

```
bash scripts/k.sh python3 /Users/max/StartKlart/scripts/backup_logg_sakerhet.py /Users/max/startklart-logg/output; echo RC=$?
SAKERHET_OK
RC=0
```

## BHR - commit och push

Status: STOPP (BHR 1: push mot startklart-logg misslyckades med HTTP 400; BHR 3: ej kord eftersom BHR 1 misslyckades)

BHR 1 - commit lyckades, push misslyckades:

```
bash scripts/k.sh git -C /Users/max/startklart-logg add -A
(ingen utdata)

bash scripts/k.sh git -C /Users/max/startklart-logg commit -m 'Backup output/ 2026-11-29 (text, utan jsonl/binart/natloggar)'
[main (root-commit) 34eafdb] Backup output/ 2026-11-29 (text, utan jsonl/binart/natloggar)
 7892 files changed, 636664 insertions(+)

bash scripts/k.sh git -C /Users/max/startklart-logg push -u origin HEAD:main; echo RC=$?
error: RPC failed; HTTP 400 curl 22 The requested URL returned error: 400
send-pack: unexpected disconnect while reading sideband packet
fatal: the remote end hung up unexpectedly
Everything up-to-date
RC=1
```

Per spec "Hanger/fel: redovisa, STOPP" - ingen retry.

BHR 2 - diagnostik (kord for rapport):

```
bash scripts/k.sh git -C /Users/max/startklart-logg ls-remote origin
(ingen utdata - remote har inga refs; repo finns pa https://github.com/MaxWallin/startklart-logg.git men ar tomt)

bash scripts/k.sh du -sh /Users/max/startklart-logg/.git
9.5M	/Users/max/startklart-logg/.git

bash scripts/k.sh bash -c "git -C /Users/max/startklart-logg ls-files | wc -l"
7892
```

BHR 3: EJ KORD (BHR 1 misslyckades, spec sager STOPP)

## Slutstatus

```
bash scripts/k.sh git -C /Users/max/StartKlart log -1 --oneline
34a65e8 docs: uppdatera CLAUDE.md och STATUS.md

bash scripts/k.sh git -C /Users/max/StartKlart rev-parse origin/main
34a65e8877cf56b872ba82c1456f77904344e109

bash scripts/k.sh git -C /Users/max/StartKlart status --short
?? scripts/backup_logg.sh
?? scripts/backup_logg_sakerhet.py

bash scripts/k.sh git -C /Users/max/startklart-logg log -1 --oneline
34eafdb Backup output/ 2026-11-29 (text, utan jsonl/binart/natloggar)
```

HEAD main (StartKlart): 34a65e8
origin/main (StartKlart): 34a65e8
HEAD main (startklart-logg): 34eafdb (ej pushad till origin)
VPS: ej kontrollerad

## Forslag

- Push till startklart-logg misslyckades med HTTP 400. Vanlig orsak nar man pushar en stor rot-commit over HTTP: standardbufferten ar for liten. En vanlig fix ar `git config http.postBuffer 524288000` (eller 1 GB) pa den lokala kopian. Krav godkannande av Max innan retry.
- Alternativ: dela upp historik i flera mindre commits/pushes, eller anvand SSH i stallet for HTTPS.
- Nar push lyckats behover StartKlart-sidan fortfarande fa in `scripts/backup_logg.sh` + `scripts/backup_logg_sakerhet.py` (BHR 3). Dessa ligger nu otrackade.
