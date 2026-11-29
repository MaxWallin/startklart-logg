# Rapport session 700 - Kartlaggning backup logg

## BHI - nulage

### 1. Finns lokal klon? Referenser i docs/scripts?

Ingen lokal klon pa de tre tankbara placeringarna. Inga referenser till
`startklart-logg` i docs, output/docs eller scripts.

```
$ bash scripts/k.sh ls -d /Users/max/startklart-logg /Users/max/StartKlart-logg /Users/max/StartKlart/../startklart-logg
ls: /Users/max/StartKlart-logg: No such file or directory
ls: /Users/max/StartKlart/../startklart-logg: No such file or directory
ls: /Users/max/startklart-logg: No such file or directory

$ bash scripts/k.sh grep -rn 'startklart-logg' /Users/max/StartKlart/docs /Users/max/StartKlart/output/docs /Users/max/StartKlart/scripts
(0 traffar)
```

Status: OK

### 2. git ls-remote (EN gang, timeout 600000 ms)

Noll refs, tom stdout och stderr. Troligen privat repo utan automatiskt
authsvar fran credential helper - inga credential-kommandon korda per
spec. Inga felrader.

```
$ bash scripts/k.sh git ls-remote https://github.com/MaxWallin/startklart-logg.git 2>&1 | tee /tmp/lsremote_700.txt | head -5
---totalt---
       0
```

Status: OK

### 3. Textmangd och storsta 20 textfiler

Textmangd (md/csv/txt/json/py/sh/patch, < 2 MB):

```
antal=7853, bytes=37488237, MB=35.75
```

Jsonl (claude-loggar, < 2 MB per fil):

```
jsonl antal=415, bytes=386293854, MB=368.40
```

Storsta 20 textfiler:

```
    858565 /Users/max/StartKlart/output/natdiagnos/fore_netlog.json
    779587 /Users/max/StartKlart/output/natdiagnos/309_start_netlog.json
    775338 /Users/max/StartKlart/output/natdiagnos/efter_20_netlog.json
    774817 /Users/max/StartKlart/output/natdiagnos/efter_10_netlog.json
    773729 /Users/max/StartKlart/output/natdiagnos/under_1_netlog.json
    749706 /Users/max/StartKlart/output/natdiagnos/efter_0_netlog.json
    739404 /Users/max/StartKlart/output/natdiagnos/efter_rensning_netlog.json
    738629 /Users/max/StartKlart/output/natdiagnos/under_2_netlog.json
    518982 /Users/max/StartKlart/output/natdiagnos/309_quic_netlog_example.json
    515614 /Users/max/StartKlart/output/natdiagnos/309_quic_netlog_startklart.json
    381108 /Users/max/StartKlart/output/beslutslogg.md
    352971 /Users/max/StartKlart/output/backup_697/karantan/korningar_rapporter.md
    228349 /Users/max/StartKlart/output/e2e_419/forhand_mitt.json
    228121 /Users/max/StartKlart/output/arkiv/beslutslogg_2026-10.md
    223804 /Users/max/StartKlart/output/e2e_419/forhand_takfot.json
    199665 /Users/max/StartKlart/output/korningar/388/fore.json
    196801 /Users/max/StartKlart/output/korningar/392/fore.json
    194555 /Users/max/StartKlart/output/korningar/386/fore.json
    157231 /Users/max/StartKlart/output/korningar/606/manifest.json
    146459 /Users/max/StartKlart/output/produktinfo/manifest.json
```

Status: OK

### 4. Hemlighetskontroll (bara filnamn, exkl. logs/ *.log)

4 traffar, samtliga dokumentation som beskriver monstret (spec-filer och
en skill-fil). Inga faktiska hemligheter skrivs ut.

```
/Users/max/StartKlart/output/spec/413_sakerhetssparr_credential.md
/Users/max/StartKlart/output/spec/700_kartlaggning_backup_logg.md
/Users/max/StartKlart/output/spec/629_backup_startklart_logg.md
/Users/max/StartKlart/output/utkast_438/skills/hooks-referens/SKILL.md
TOTALT_TRAFF= 4
```

Status: OK

Nyckelord: nulage.

## BHJ - forslag

Plan skriven till `output/kartlaggning_700/plan.md` (4598 bytes). Innehaller:
(a) klonplats `/Users/max/startklart-logg` utanfor StartKlart,
(b) rsync-filter med `--max-size=2M`, textandelser i whitelist, `karantan/`
    och `lokal_hemligt/` samt `*.log`/`*.jsonl` i exclude,
(c) skiss `scripts/backup_logg.sh` (skrivs inte i session 700) med rsync +
    hemlighetskontroll + storleksrapport,
(d) rekommendation launchd (alternativ 2) framfor kojobb (alternativ 1)
    eftersom launchd kor oberoende av om kon startats,
(e) hemlighetskontroll `scripts/backup_logg_sakerhet.py` (forslag) med
    utokad monsterlista (Anthropic/AWS/Google/Slack) och sparrlista for
    de 4 kanda dokumentationstraffar fran BHI,
(f) baslinje 35,75 MB forsta natten, ca 1-5 MB/natt inkrementellt. Jsonl
    (368,40 MB) exkluderas som default; separat orphan-gren + Git LFS om
    behov uppstar.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/kartlaggning_700/plan.md
    4598 /Users/max/StartKlart/output/kartlaggning_700/plan.md
```

Status: OK

Nyckelord: SAMLAT.

## Forslag

- Innan Max startar backupen: skapa `startklart-logg`-repot lokalt med
  `git init` i `/Users/max/startklart-logg/` och lagg till en
  `.gitignore` som matchar rsync-filter ovan. Det ger ett andra lager av
  skydd om rsync-filtret glider.
- Hemlighetskontrollens sparrlista bor inte vara fil-vag utan hashbaserad
  (sha256 av det traffade segmentet), sa att nya spec-filer med samma
  monster inte kraver att sparrlistan uppdateras manuellt.
- Overvag att exkludera `output/natdiagnos/*netlog.json` (ca 7 MB av
  baslinjens 35 MB) separat - de ar engangs-diagnoser som inte behover
  speglas natt efter natt.

## HEAD / git status

```
$ bash scripts/k.sh git rev-parse HEAD
34a65e8877cf56b872ba82c1456f77904344e109

$ bash scripts/k.sh git rev-parse origin/main
34a65e8877cf56b872ba82c1456f77904344e109

$ bash scripts/k.sh git status --porcelain
(ren)

$ bash scripts/k.sh git rev-parse --abbrev-ref HEAD
main
```

VPS: ej kontrollerad (per spec).
