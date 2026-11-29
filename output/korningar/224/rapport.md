# AVSLUTSRAPPORT session 224 - Utredning: skillnader mellan rivningsflodet och eldstadsflodet

## LK - baslinje

Nyckelord: BASLINJE. Status: OK.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/224_utredning_rivning_vs_eldstad.md
    2859 /Users/max/StartKlart/output/spec/224_utredning_rivning_vs_eldstad.md

$ git switch main && git pull --ff-only
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.

$ git rev-parse HEAD
c80c62337653f0124469c8106c84ac7585c3f04d
$ git rev-parse origin/main
c80c62337653f0124469c8106c84ac7585c3f04d

$ ls output/ko/223/KLAR
output/ko/223/KLAR

$ git status --short
?? scripts/kontroll_rokror_213.py
```

HEAD lokalt = origin/main = `c80c623`. `output/ko/223/KLAR` finns. Specfilen ar 2859 byte (exakt enligt prompten).

## LL - jamforelse

Nyckelord: rivning_vs_eldstad. Status: OK.

Server startad med `KUNDFLODE=1`:

```
$ bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1
SERVER OK

$ curl -s http://127.0.0.1:8000/api/mejl/status
{"aktiv":false,"meddelande_mall":"...","kundflode":true}
```

Skarmbildsskripten `scripts/skarmbilder_eldstad_224.py` och `scripts/skarmbilder_rivning_224.py` (nya) tog 8+8 skarmbilder till `output/utredning_224/eldstad/` och `output/utredning_224/rivning/`:

```
$ ls output/utredning_224/eldstad/
00_startsida.png
01_steg1_fastighet.png
02_steg1_ifylld.png
03_steg2_uppgifter.png
04_steg2_arende.png
05_steg2_varumarke.png
06_steg2_modell.png
07_steg3_planritning.png

$ ls output/utredning_224/rivning/
00_startsida.png
01_steg1_fastighet.png
02_steg1_ifylld.png
03_steg2_karta.png
04_steg3_bedomning_default.png
05_steg3_lovfri.png
06_steg3_kulturhist.png
07_steg3_utanfor_plan.png
```

En tidig kontroll (innan katalogen skapats) foll - loggad fran granska.py:

```
2026-10-20T15:54:39Z  exit=1  cmd: ls output/utredning_224
sista: ls: output/utredning_224: No such file or directory
```

Katalogen skapades direkt efter med `mkdir -p output/utredning_224/eldstad output/utredning_224/rivning` och alla efterfoljande korningar lyckades.

Dokumentet `docs/ref/rivning_vs_eldstad_224.md` (13339 byte) jamfor flodena per omrade (stegindelning, startsida, pilotruta, fastighetssok/kommunval, faltordning, standardvarden och Justera-monstret, validering, Handlingar-knappen, resultatsida, zip och filnamn, guide, mejl/nedladdningslank, mobil, sprak/stavning, montorsflodet, tester). Varje rad har Eldstad | Rivning | Skillnad | Forslag | Vem beslutar.

```
$ wc -c docs/ref/rivning_vs_eldstad_224.md
   13339 docs/ref/rivning_vs_eldstad_224.md
```

Nyckelobservationer (ur dokumentet):
- Rivningsflodet (routes/rivning.py, 182 rader) returnerar en merged PDF (`handlingspaket`), eldstadsflodet (routes/eldstad.py, 1347 rader) returnerar en zip + kundguide + nedladdningssida.
- Rivningsflodet har varken pilotruta, zip, kundguide, mejl, e-tjanstlank per kommun eller fieldDefId-mappning.
- Eldstad fragar "Inom detaljplan" pa steg 1; rivning pa steg 3.
- Eldstad filtrerar Block/Enhet till heltal, rivning tillater text.
- Eldstad har wiz-spinner pa Handlingar-knappen, rivning har ingen.
- 28 eldstad/mejl-tester vs 4 rivningtester.

## LM - forslag och avslut

Nyckelord: granska. Status: OK.

`Forslag i prioordning` finns sist i `docs/ref/rivning_vs_eldstad_224.md` (10 punkter med S/M/L och vem som beslutar; punkt 1-3 ar sma Claude-ratningar som gor rivningen likvardig med eldstaden pa UI-niva, 4-5 kraver Max-beslut om texter, 6-9 kraver Max-beslut om storre arkitekturvagval, 10 ar en regressionssvit).

STATUS.md uppdaterad: session 224 ovesrst, session 220 flyttad till `docs/status_arkiv.md`. `Senast uppdaterad: 2026-10-20 (session 224)`.

```
$ wc -c STATUS.md
   16658 STATUS.md

$ python3 -m pytest tests/test_docs_storlek.py -q
.....                                                                    [100%]
5 passed in 0.08s
```

Commit och push:

```
$ git add STATUS.md docs/status_arkiv.md docs/ref/rivning_vs_eldstad_224.md scripts/skarmbilder_eldstad_224.py scripts/skarmbilder_rivning_224.py
$ git commit -m "docs(session224): jamforelse rivningsflodet vs eldstadsflodet"
[main 6e1a10c] docs(session224): jamforelse rivningsflodet vs eldstadsflodet
 5 files changed, 241 insertions(+), 11 deletions(-)
 create mode 100644 docs/ref/rivning_vs_eldstad_224.md
 create mode 100644 scripts/skarmbilder_eldstad_224.py
 create mode 100644 scripts/skarmbilder_rivning_224.py

$ git push origin main
To https://github.com/MaxWallin/StartKlart.git
   c80c623..6e1a10c  main -> main
```

Spegling:

```
$ python3 scripts/spegla_docs.py
Speglat 33 filer till /Users/max/StartKlart/output/docs
```

Server stoppad:

```
$ bash scripts/server.sh stop
```

Granska:

```
$ python3 scripts/granska.py --session 224 --bas c80c623 --inga-arkiv
SKREV /Users/max/StartKlart/output/granskning/224.md
```

VPS: ej kontrollerad (inga serverkommandon).

## Forslag

1. Pilotruta i rivningsflodet (`#rv-pilot-info`) - samma kundkontrakt som eldstad. S, Claude.
2. Heltalfilter pa Block/Enhet i rivning - flytta `_eldFiltreraHeltal` till delad modul. S, Claude.
3. Spinner pa Handlingar-knappen i rivning. S, Claude.
4. `scripts/kontroll_rokror_213.py` fortfarande ospararad (sedan session 213, pamind i 214, 220, 223 och 224).

## HEAD lokalt och origin/main

```
$ git rev-parse HEAD
6e1a10c886ea8a16c06e07ba4d7a1d1e589ffbfd
$ git rev-parse origin/main
6e1a10c886ea8a16c06e07ba4d7a1d1e589ffbfd
```

HEAD lokalt = origin/main = `6e1a10c`. VPS: ej kontrollerad.
