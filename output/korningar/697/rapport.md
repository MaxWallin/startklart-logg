# Session 697 - BACKUP-forberedelse

Specfil: output/spec/697_backup_forberedelse.md, 2347 bytes (OK).
ko/696: KLAR finns (PAGAR + KOR ocksa narvarande, men KLAR gor att spec-sparren inte utloser).

## BHA - inventering

Nyckelord: inventering

### 1. git log + git status

```
$ git log --oneline origin/main..HEAD
b7752e0 Ko 696: testfastigheter for 7 kommuner (norra Stockholm + Uppsala)
a3e3439 Ko 695: pilotkontrollen MATRIS for alla 11
28aafad Ko 689: A-matt mats fran oklampad placering

$ git status --short | head -50
(tomt)
```

Status: OK

### 2. Storlek per toppmapp i output/ + totalt

```
$ du -sh output/* | sort -h | tail -40
... (foregaende kommando)
 14M  output/ko
 55M  output/mock_mejl
183M  output/kartlaggning_391
231M  output/kartlaggning_621
1.1G  output/produktinfo
1.4G  output/korningar

$ du -sh output
3.9G  output
```

Noterbart: produktinfo (1.1G) och korningar (1.4G) utgor merparten. Totalt 3.9 GB.

Status: OK

### 3. Otrackade/ignorerade filer utanfor output/ (ej cache) + hemliga filer

```
$ git status --ignored --short | grep -v -E '__pycache__|\.pyc|\.log$|^!! output/' | head -80
!! .DS_Store
!! .env
!! .playwright/
!! .pytest_cache/
!! .venv/
!! Logga_in_Claude_Code.applescript
!! config/.playwright/
!! config/playwright_mcp.json
!! data/.DS_Store
!! data/byggnad_0115/
!! data/byggnad_0117/
!! data/byggnad_0160/
!! data/byggnad_0162/
!! data/byggnad_0188/
!! data/fi_0115/
!! data/fi_0117/
!! data/fi_0160/
!! data/fi_0162/
!! data/fi_0180/
!! data/fi_0188/
!! data/produkt_modeller_lokal.json
!! docs/screenshots/... (12 PNG)
!! inbox/.DS_Store
!! inbox/anvisning_granskning.jsonl
!! inbox/dop/... (jotul, contura, nordpeis, schiedel, nobb, m.fl.)
!! inbox/e2e/
!! inbox/kommun/
!! inbox/regler/
!! inbox/vikt/
!! logs/arkiv/
!! logs/server.log.8765
!! logs/server.log.8767
!! lokal_hemligt/
!! src/
```

Hemliga filer (bara sokvag + storlek, inte innehall):

```
$ ls -la .env lokal_hemligt/
-rw-r--r--@ 1 max staff 575 Oct 4 15:12 .env
lokal_hemligt/:
-rw-r--r--   1 max staff 131 Oct 26 13:13 cookies.txt
-rw-------@  1 max staff  13 Oct 26 16:51 pilotkod_e2e.txt
```

Inga *.key eller *.pem hittades under maxdepth 3.

Status: OK

### 4. launchd

```
$ ls ~/Library/LaunchAgents | grep -i -E 'startklart|ko|vakt|bevak'
ai.startklart.ko.plist
ai.startklart.vaken.plist
ai.startklart.vakt.plist

$ grep -rl 'LaunchAgents' scripts/ docs/ 2>/dev/null | grep -v __pycache__
docs/os/delprojekt-ko-och-natt.md
docs/os/delprojekt-oberoende-av-macen.md
docs/status_arkiv.md
```

AVVIKELSE: spec kravde `grep -rl 'LaunchAgents' scripts/` men ingen plist-kalla finns under scripts/. Hittades bara i docs/. Fortfarande redovisat. Plist-filerna i ~/Library/LaunchAgents/ saknar motsvarighet i repot (ej versionerade).

### 5. Andra mappar utanfor repot

```
$ grep -rhoE --binary-files=without-match '/Users/max/[A-Za-z0-9_./-]+' scripts/ startklart/ CLAUDE.md | sort -u | head -40
/Users/max/StartKlart/gallrat_142/
/Users/max/startklart
```

Status: OK

## BHB - textpaket

Nyckelord: SAMLAT

### a) Patchar

```
$ git format-patch origin/main..HEAD -o output/backup_697/patchar/
output/backup_697/patchar/0001-Ko-689-A-matt-mats-fran-oklampad-placering.patch
output/backup_697/patchar/0002-Ko-695-pilotkontrollen-MATRIS-for-alla-11.patch
output/backup_697/patchar/0003-Ko-696-testfastigheter-for-7-kommuner-norra-Stockhol.patch
```

Antal: 3 (forvantat). Status: OK.

### b-f) Textpaket + storlekar

```
$ wc -c output/backup_697/*.md output/backup_697/karantan/*.md
32475 output/backup_697/kartlaggningar.md
352971 output/backup_697/karantan/korningar_rapporter.md
48545 output/backup_697/karantan/natt.md
41755 output/backup_697/karantan/ovrigt.md
62668 output/backup_697/karantan/specar_index.md
112683 output/backup_697/karantan/specar_senaste.md
```

Patch-storlekar:

```
0001-Ko-689-...patch   6316 B
0002-Ko-695-...patch   4198 B
0003-Ko-696-...patch   1101 B
```

### Hemlighetscanning

Grep `token|password|losenord|api_key|secret|BEGIN .*PRIVATE` mot output/backup_697/ gav traffar:

| Fil | Antal | Radnummer |
|-----|-------|-----------|
| kartlaggningar.md | 0 | — |
| korningar_rapporter.md | 23 | 238, 835, 4050, 4055, 4591, 4595, 6011, 6015, 6645, 6649, 7010, 7026, 7138, 7181, 7273, 7275, 7812, 7815, 8044, 8046, 8192, 8202, 8283 |
| natt.md | 4 | 179, 180, 198, 201 |
| ovrigt.md | 10 | 44, 113, 162, 199, 208, 210, 218, 224, 238, 252 |
| specar_index.md | 3 | 13, 15, 426 |
| specar_senaste.md | 21 | 8, 26, 61, 101, 106, 147, 302, 345, 356, 367, 423, 434, 531, 542, 675, 720, 731, 818, 829, 950, 961 |
| patchar/*.patch | 0 | — |

Alla filer med traffar har enligt spec flyttats till `output/backup_697/karantan/`. Innehallet har inte lasts eller citerats.

Status: OK (STOPP per fil enligt spec = flytt till karantan, utford).

## HEAD och origin

```
HEAD lokalt (main):  b7752e0da9ecf876f53415aecdfa80f71677a121
origin/main:         f75f165fbed2208eb0e0b7ff8bf022be0d9258eb
git status:          clean
```

VPS: ej kontrollerad (spec forbjuder serverkontakt).

## Forslag

- Manga av traffarna i karantan-filerna ar sannolikt ofarliga ord (t.ex. "secret" i engelsk text, "token" i allmanna diskussioner om CSRF-tokens). Innan bryggning till claude.ai kan Max manuellt oga igenom radnummerlistan och vitlista harmlosa forekomster, alternativt masksera de rader det galler och flytta tillbaka filen fran karantan/.
- `grep -rl 'LaunchAgents' scripts/` gav inga traffar — overvag att lagga in plist-mallarna i repot (versionerade), sa de inte bara ligger under ~/Library/LaunchAgents/ pa en enda Mac. Relevant for backup-syftet eftersom hela ko/vakt/vaken-cronen annars forsvinner om Macen gar sonder.
- Totalt output/ ar 3.9 GB, varav produktinfo (1.1G) och korningar (1.4G) dominerar. Ingen atgard nu, men bra att veta vid framtida gallring.
