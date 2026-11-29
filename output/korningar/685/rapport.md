# 685 - Natt: niva 1 for alla 290 + 0117-regel

## BFX - grund

Status: OK

```
$ bash scripts/k.sh git status
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean

$ bash scripts/k.sh git fetch
(ok)

$ bash scripts/k.sh git checkout -b natt/2026-11-29 origin/main
Switched to a new branch 'natt/2026-11-29'
branch 'natt/2026-11-29' set up to track 'origin/main'.

$ bash scripts/k.sh git push -u origin natt/2026-11-29
remote:      https://github.com/MaxWallin/StartKlart/pull/new/natt/2026-11-29
To https://github.com/MaxWallin/StartKlart.git
 * [new branch]      natt/2026-11-29 -> natt/2026-11-29
branch 'natt/2026-11-29' set up to track 'origin/natt/2026-11-29'.

$ bash scripts/k.sh git log -1 (efter commit)
commit aab4184121bd2b7c533c32635bc58dbe6d39a831
Author: Max Wallin <max@Maxs-MBP.lan>
Date:   Sun Nov 29 01:18:05 2026 +0100

    Skordare 685: niva 1 for 290 + 0117-regel
```

gren natt/2026-11-29

## BFY - 0117-regel och kor_290.py

Status: OK

```
Nyckelord: kor_290
```

- `scripts/skordare_290/kalibrera.py`: `skord_ord` lagger `sektionsritning` nar `fasadritning` plockas (profil_ord oforandrad). `--dir` tar annan katalog.
- `scripts/skordare_290/kor.py`: `bearbeta(..., start=None)` behaller dagens standard nar start inte anges.
- Nya filer under `scripts/skordare_290/`: `_290_lib.py`, `_290_rapport_lib.py`, `_290_rapport_tabell.py`, `kor_290.py`, `rapport_290.py`.
- Nya tester i `tests/test_skordare_621.py`: `test_skord_ord_fasad_ger_sektionsritning`, `test_skord_ord_profil_rors_inte`, `test_kor_290_csv_utan_webb_inget_natverk`, `test_kor_290_hoppar_over_befintlig`.

```
$ bash scripts/k.sh python3 -c "import sys; sys.path.insert(0,'scripts/skordare_290'); import kalibrera; print(kalibrera.skord_ord([{'rubrik':'Fasadritning','citat':''}]))"
{'sektionsritning', 'fasadritning'}
```

## BFZ - korning, kalibrering och avslut

Status: OK

Nyckelord: SAMLAT

Mal a: 290 json-filer skapade (ett anrop, 480 s, klara 290 kvar 0).
Mal b: 0117-traff 4/4 i 621-kalibreringen (var 3/4 i 673).
Mal c: ingen pilotkommun lagre bilagetraff i 685 an i 673 (tva hojer: 0117 3/4 to 4/4, 0160 2/4 to 3/4, ovriga lika).
Mal d: rapport.md med avsnittet Avvikelser till Max.

### Korning

```
$ bash scripts/k.sh python3 scripts/skordare_290/kor_290.py --max-sekunder 480
...
2313 klar klara=290
klara 290 kvar 0
```

### Kalibrera 621 (default) - efter 0117-regel

```
BAF-traff: 11/11 (mal 11/11)

| kod | profil (Y) | skord | traff X/Y | not |
| 0115 | 3 | 6 | 3/3 |  |
| 0117 | 4 | 5 | 4/4 |  |
| 0123 | 4 | 4 | 2/4 |  |
| 0160 | 4 | 3 | 3/4 |  |
| 0162 | 3 | 3 | 2/3 |  |
| 0163 | 4 | 0 | 0/4 | inga bilaga_rader pa sidan |
| 0186 | 5 | 5 | 3/5 |  |
| 0188 | 3 | 4 | 3/3 |  |
| 2321 | 5 | 6 | 4/5 |  |
| 2380 | 2 | 1 | 0/2 |  |
| 2580 | 3 | 7 | 3/3 |  |

BAG-traff totalt: 27/40 = 67.5 % (mal 70)
```

Jamforelse mot 673 (X/Y): 0115 3/3 = 3/3, 0117 4/4 > 3/4, 0123 2/4 = 2/4, 0160 3/4 > 2/4, 0162 2/3 = 2/3, 0163 0/4 = 0/4, 0186 3/5 = 3/5, 0188 3/3 = 3/3, 2321 4/5 = 4/5, 2380 0/2 = 0/2, 2580 3/3 = 3/3. Ingen piloter lagre.

### Kalibrera 685

```
$ bash scripts/k.sh python3 scripts/skordare_290/kalibrera.py --dir output/kartlaggning_685
BAF-traff: 11/11 (mal 11/11)
BAG-traff totalt: 27/40 = 67.5 % (mal 70)
```

### Rapport

```
$ bash scripts/k.sh python3 scripts/skordare_290/rapport_290.py
rapport skriven /Users/max/StartKlart/output/kartlaggning_685/rapport.md avvikelser=273
```

Sammanfattning i rapport.md: json 290, eldstadsspecifik 153, niva1_kandidat 120, robots 1, webb_ej_natt 23, eldstad_ej_natt 128. Plattform: sokigo_byggr 91, open_eplatform 30, okand 169. Inskicksvag: e-tjanst 78, blankett 38, okand 174.

### 20 forsta avvikelser

```
| 0160 | Taby | saknar:kontrollplan|prestandadeklaration|situationsplan |
| 0188 | Norrtalje | saknar:kontrollplan|prestandadeklaration |
| 0114 | Upplands Vasby | inte_eldstadsspecifik; saknar:fasadritning|kontrollplan|planritning|prestandadeklaration|situationsplan; osakert:webbplats_saknas |
| 0117 | Osteraker | saknar:situationsplan |
| 0123 | Jarfalla | saknar:kontrollplan|situationsplan |
| 0125 | Ekero | inte_eldstadsspecifik; saknar:fasadritning|kontrollplan|planritning|prestandadeklaration|situationsplan; osakert:eldstad_lank_saknas |
| 0126 | Huddinge | saknar:kontrollplan|prestandadeklaration |
| 0127 | Botkyrka | saknar:prestandadeklaration |
| 0128 | Salem | inte_eldstadsspecifik; saknar:fasadritning|kontrollplan|planritning|prestandadeklaration|situationsplan; osakert:eldstad_lank_saknas |
| 0136 | Haninge | inte_eldstadsspecifik; saknar:fasadritning|kontrollplan|planritning|prestandadeklaration|situationsplan; osakert:startsida:robots_disallow|webb_ej_natt:robots_disallow|eldstad_lank_saknas |
| 0138 | Tyreso | utover:sektionsritning |
| 0140 | Nykvarn | inte_eldstadsspecifik; saknar:fasadritning|kontrollplan|planritning|prestandadeklaration|situationsplan; osakert:eldstad_lank_saknas |
| 0162 | Danderyd | saknar:planritning|prestandadeklaration|situationsplan |
| 0163 | Sollentuna | inte_eldstadsspecifik; saknar:fasadritning|kontrollplan|planritning|prestandadeklaration|situationsplan; osakert:startsida:robots_disallow|kandidat:robots|webb_ej_natt:robots_disallow|eldstad_l |
| 0180 | Stockholm | inte_eldstadsspecifik; saknar:fasadritning|kontrollplan|planritning|prestandadeklaration|situationsplan; osakert:eldstad_lank_saknas |
| 0181 | Sodertalje | inte_eldstadsspecifik; saknar:fasadritning|kontrollplan|planritning|prestandadeklaration|situationsplan; osakert:startsida:robots_disallow|webb_ej_natt:robots_disallow|eldstad_lank_saknas |
| 0182 | Nacka | inte_eldstadsspecifik; saknar:fasadritning|kontrollplan|planritning|prestandadeklaration|situationsplan; osakert:startsida:robots_disallow|webb_ej_natt:robots_disallow|eldstad_lank_saknas |
| 0183 | Sundbyberg | saknar:prestandadeklaration|situationsplan; utover:konstruktionshandling |
| 0184 | Solna | saknar:prestandadeklaration|situationsplan; utover:konstruktionshandling |
| 0186 | Lidingo | saknar:planritning|situationsplan; utover:konstruktionshandling |
```

### Tester

```
$ bash scripts/k.sh python3 -m pytest tests/test_skordare_621.py tests/test_grundprofil_620.py tests/test_docs_storlek.py
============================== 68 passed in 0.57s ==============================
```

Playwright: EJ KORD (inget UI i denna session).

### Git och HEAD

```
$ bash scripts/k.sh git log -1
commit aab4184121bd2b7c533c32635bc58dbe6d39a831
Author: Max Wallin <max@Maxs-MBP.lan>
Date:   Sun Nov 29 01:18:05 2026 +0100

    Skordare 685: niva 1 for 290 + 0117-regel

$ bash scripts/k.sh git push
To https://github.com/MaxWallin/StartKlart.git
   da6f0af..aab4184  natt/2026-11-29 -> natt/2026-11-29

$ bash scripts/k.sh git checkout main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.

$ bash scripts/k.sh git branch --show-current
main
```

- HEAD natt/2026-11-29: aab4184121bd2b7c533c32635bc58dbe6d39a831
- origin/natt/2026-11-29: aab4184121bd2b7c533c32635bc58dbe6d39a831
- origin/main: da6f0afd09f2e1bc3dfcfce5d66f0146db4d359b
- git branch --show-current: main

VPS ej kontrollerad.

SAMLAT

## Forslag

- Flera avvikelser pekar pa generiska bygglovssidor utan sektion for eldstad; en andra pass som foljer mest-handling-ord-lanken fran sida med bara "eldstad" i rubrik skulle sanka "inte_eldstadsspecifik" i 128 kommuner.
- 23 kommuner saknar webbplats i config/kommun_register.csv; en spec som fyller i de 23 fran kommun-DB/SKR-registret skulle hoja a-malet mot niva 1.
- 0186 Lidingo och 0183/0184 ger 'utover:konstruktionshandling' - verifiera med regelexpert om vi vill ha den som grund for de kommunerna, eller forvanta det som normal avvikelse.
