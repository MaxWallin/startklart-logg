# Rapport session 702 - Forsta backup av output/ till startklart-logg

## BHM - spegel

Klonen fanns inte. Klonade tomt repo fran GitHub.

```
$ bash scripts/k.sh git clone https://github.com/MaxWallin/startklart-logg.git /Users/max/startklart-logg
Cloning into '/Users/max/startklart-logg'...
warning: You appear to have cloned an empty repository.
```

Skrev `/Users/max/startklart-logg/.gitignore` (exakt: .env, lokal_hemligt/, *.log, *.jsonl, karantan/, .DS_Store). Skrev `scripts/backup_logg.sh` och `scripts/backup_logg_sakerhet.py` enligt planen (rsync-rad ur planen b; monster + tillatelselista for de 4 dokumentationsfilerna ur planen e).

Korde `bash scripts/backup_logg.sh`. Rsync-raden avslutades utan fel:

```
$ bash scripts/k.sh tail -5 output/backup_logg/senaste.log
(TOTALT_TRAFF-rad fran BHN, se nedan)

$ bash scripts/k.sh grep -E "^(sent|total size)" output/backup_logg/senaste.log
sent 38356899 bytes  received 187858 bytes  5139300.93 bytes/sec
total size is 37741247  speedup is 0.98
```

Nyckelord: spegel. Status: OK.

## BHN - sakerhet

`backup_logg_sakerhet.py` avslutades med exit 2. 43 traffar fordelade pa 11 filer (inget pa tillatelselistan). Listan under; endast filnamn + radnummer per spec.

```
/Users/max/startklart-logg/output/kartlaggning_700/plan.md rader: 105
/Users/max/startklart-logg/output/natdiagnos/309_quic_netlog_example.json rader: 120,122,126,130
/Users/max/startklart-logg/output/natdiagnos/309_quic_netlog_startklart.json rader: 98,100,104,108
/Users/max/startklart-logg/output/natdiagnos/309_start_netlog.json rader: 120,122,126,130
/Users/max/startklart-logg/output/natdiagnos/efter_0_netlog.json rader: 107,109,113,117
/Users/max/startklart-logg/output/natdiagnos/efter_10_netlog.json rader: 99,101,105,109
/Users/max/startklart-logg/output/natdiagnos/efter_20_netlog.json rader: 120,122,126,130
/Users/max/startklart-logg/output/natdiagnos/efter_rensning_netlog.json rader: 120,122,126,130
/Users/max/startklart-logg/output/natdiagnos/fore_netlog.json rader: 120,122,126,130,978,979
/Users/max/startklart-logg/output/natdiagnos/under_1_netlog.json rader: 120,122,126,130
/Users/max/startklart-logg/output/natdiagnos/under_2_netlog.json rader: 99,101,105,109
TOTALT_TRAFF=43
UNIKA_FILER=11
```

Nyckelord: sakerhet. Status: STOPP (exit 2, 43 traffar).

## BHO - commit och push

EJ KORD. BHN gav exit 2; specen sager uttryckligen "Exit 2: STOPP, ingen commit, redovisa filnamn + radnummer." Inga commits/pushes i `/Users/max/startklart-logg`, inga commits/pushes i StartKlart.

Nyckelord: SAMLAT.

## Forslag

- Lagg till `--exclude='*netlog*.json'` i `scripts/backup_logg.sh` (rsync-raden). De 10 netlog-filerna kommer sannolikt fran Chrome/QUIC-netlogg och innehaller fran monstersynpunkt trafferade segment (ca 7 MB av 36 MB baslinje) som inte horsammas i backupen anda. Forslaget overensstammer med forslag 3 i rapport 700.
- `output/kartlaggning_700/plan.md:105` traffade monstret for att planen beskriver monstret (`AKIA` i text). Overvag att lagga till den fil-sokvagen i `TILLATNA`, pa samma satt som de 4 filerna fran BHI, eller byta till hashbaserad tillatelselista (forslag 2 i rapport 700).
- Nar BHM/BHN kommer igang rent: `git -C /Users/max/startklart-logg ls-remote origin` och `du -sh .git` enligt BHO:2, sedan en forsta commit med `git add -A` + push.

## HEAD / git status

```
$ bash scripts/k.sh git rev-parse HEAD
34a65e8877cf56b872ba82c1456f77904344e109

$ bash scripts/k.sh git rev-parse origin/main
34a65e8877cf56b872ba82c1456f77904344e109

$ bash scripts/k.sh git status --porcelain
?? scripts/backup_logg.sh
?? scripts/backup_logg_sakerhet.py

$ bash scripts/k.sh git -C /Users/max/startklart-logg log --oneline
fatal: your current branch 'main' does not have any commits yet
```

VPS: ej kontrollerad (per spec).
