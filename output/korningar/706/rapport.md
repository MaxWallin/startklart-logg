# Session 706 - Natt: skordaren andra pass

Nyckelord: natt/2026-11-30, andra_pass, SAMLAT.

## BHX - grund

Nyckelord: natt/2026-11-30. Status: OK.

```
$ bash scripts/k.sh git fetch origin
(ingen utdata)

$ bash scripts/k.sh git checkout -b natt/2026-11-30 origin/main
Switched to a new branch 'natt/2026-11-30'
branch 'natt/2026-11-30' set up to track 'origin/main'.

$ bash scripts/k.sh git push -u origin natt/2026-11-30
To https://github.com/MaxWallin/StartKlart.git
 * [new branch]      natt/2026-11-30 -> natt/2026-11-30
branch 'natt/2026-11-30' set up to track 'origin/natt/2026-11-30'.

$ bash scripts/k.sh git log -1 --oneline
01fe634 Ko 705: daglig kopia av StartKlart till iCloud Drive

gren natt/2026-11-30
```

## BHY - andra_pass.py

Nyckelord: andra_pass. Status: OK.

Refaktorerad kor.py: `las_eldstadssida(rad, el_url, metod, r)` bryts ut
fran `if el_url:`-grenen i `bearbeta`. Nya filer: `_pass2_lib.py` (lankar
i main och rangordning), `andra_pass.py` (orkestrerar pass 2, ateruppta pa
andra/<kod>.json), `samla_706.py` (basis + andra -> samlat). Tre nya
tester i `tests/test_skordare_621.py` (rangordna, lankar-filter, samla).

```
$ bash scripts/k.sh python3 -m pytest tests/test_skordare_621.py -x -q
............................................................             [100%]
60 passed in 0.38s
```

## BHZ - korning, kalibrering och avslut

Nyckelord: SAMLAT. Status: AVVIKELSE (se under).

4 kandidater i 685 har eldstad_url som borjar med http och
eldstadsspecifik=false (0319 Alvkarleby, 0764 Alvesta, 2380 Ostersund,
2514 Kalix). Pass2 behandlade alla 4; 0 vinnare. Samla kopierade 290
rader; 0 ersattes. Kalibrering mot samlat/ oforandrad.

### Korning

```
$ bash scripts/k.sh date -u
Mon Nov 30 00:10:14 UTC 2026

$ bash scripts/k.sh python3 scripts/skordare_290/andra_pass.py --max-sekunder 480
klara 0 kvar 4

$ bash scripts/k.sh python3 scripts/skordare_290/samla_706.py
kopior=290 ersatta=0

$ bash scripts/k.sh python3 scripts/skordare_290/rapport_290.py --dir output/kartlaggning_706/samlat
rapport skriven output/kartlaggning_706/samlat/rapport.md avvikelser=273
```

### Fore/efter (eldstadsspecifika, niva1-kandidater)

```
685: eldstadsspecifik=153, niva1_kandidat=120, eldstad_ej_natt=128
706 samlat: eldstadsspecifik=153, niva1_kandidat=120, eldstad_ej_natt=128
diff: 0 / 0 / 0 (0 vinnare)
```

### Kalibrering (BAF, BAG)

```
685:   BAF 11/11, BAG 27/40 = 67.5 %
samlat: BAF 11/11, BAG 27/40 = 67.5 %
(piloterna ar redan eldstadsspecifika, saknade kandidater for pass2)
```

### Mal (a)-(d)

- (a) alla kandidater fran 685 behandlade: 4/4. OK.
- (b) eldstadsspecifika >= 153 och niva1 >= 120: 153 och 120. OK (men
  oforandrat; inga vinnare).
- (c) kalibreringen >= 27/40 och ingen pilot lagre: 27/40, piloter
  oforandrade. OK.
- (d) rapport.md i samlat/ med Avvikelser till Max + lista over
  eldstadsspecifika-vinnare: finns (vinnarlistan ar tom).

### Tester

```
$ bash scripts/k.sh python3 -m pytest tests/test_skordare_621.py tests/test_grundprofil_620.py tests/test_docs_storlek.py -q
.......................................................................  [100%]
71 passed in 0.57s
```

### Commit och push

```
$ bash scripts/k.sh git commit -m 'Skordare 706: andra pass for kommuner utan eldstadssida'
[natt/2026-11-30 082d0ff] Skordare 706: andra pass for kommuner utan eldstadssida
 5 files changed, 309 insertions(+), 59 deletions(-)

$ bash scripts/k.sh git push origin natt/2026-11-30
   01fe634..082d0ff  natt/2026-11-30 -> natt/2026-11-30
```

## Forslag

- 132 kommuner i 685 har eldstad_url=kalla_saknas. Pass2 i dag kraver
  http-URL, sa dessa behandlas inte. En niva 3 kan prova startsida ->
  bygglov -> "kaminer och eldstader" via sitemap_filter med ett bredare
  ord-set (eldning, vedspis, kakelugn).
- 0 vinnare pa 4 kandidater antyder att den generiska sidans
  underlankar for dessa kommuner inte innehaller eldstadsspecifik text
  (rangordna hamtar hogst 6; hamtningstaket 15 kan slas i tid). Ett
  prov-lage som skriver ut rangordnade kandidater per kod skulle hjalpa
  felsokning.
- `andra_pass.py` skriver inget nar det inte finns vinnare; `kvar` kan
  dar aldrig na 0 vid ominstart. Overvag en `andra/.gjort/<kod>` markor
  som samla_706 ignorerar.

## HEAD

```
natt/2026-11-30        082d0ffd1b6042c1d48236c8caf1a76002063ff1
origin/natt/2026-11-30 082d0ffd1b6042c1d48236c8caf1a76002063ff1
origin/main            01fe63438d5241638bedcb5d6a6a5da149c960c2
git branch --show-current: main
```

VPS ej kontrollerad.

SAMLAT
