# 709 Natt: andra pass via startsidan

## BIC - grund

Status: OK. Gren natt/2026-11-30 checkoutad och up-to-date mot origin.
output/ko/708/ har bade PAGAR och KLAR -> inte stopp.

```
$ bash scripts/k.sh git fetch origin && git checkout natt/2026-11-30 && git pull --ff-only
Switched to branch 'natt/2026-11-30'
Your branch is up to date with 'origin/natt/2026-11-30'.
Already up to date.

$ git log -1 --oneline
082d0ff Skordare 706: andra pass for kommuner utan eldstadssida
```

## BID - startsidelage

Status: OK. Nyckelord pass2_start. Lage B i andra_pass.py: hamtar webb,
valjer hogst 3 navsidor (bygga|bygglov|bo-och-bygga|bygg-och-miljo|anmalan|
eldstad; eldstad forst) pa samma vard, samlar lankar fran startsidan och
navsidorna, rangordnar med befintlig _pass2_lib.rangordna och provar hogst
6 kandidater. Forsta kandidat eller navsida dar ar_eldstadsspecifik ar
sann vinner -> rad via las_eldstadssida med metod 'pass2_start' i
output/kartlaggning_706/andra/<kod>.json. Markor
output/kartlaggning_706/andra/.gjort/<kod> for behandlad kod utan vinnare;
kand_kvar hoppar over bade json och markor. samla_706.py laser bara
<kod>.json i ANDRA_DIR, sa .gjort/ ignoreras naturligt. Max 15 hamtningar
per kommun (Rakn-tak oforandrat); hamta.py oforandrad.

Nya tester i tests/test_skordare_621.py (natt/2026-11-30-gren):
- test_pass2_navsidor_eldstad_fore_bygglov_och_annan_vard
- test_pass2_gjort_markor_hoppar_over
- test_samla_706_ignorerar_gjort_katalog

```
$ bash scripts/k.sh python3 -m pytest tests/test_skordare_621.py tests/test_grundprofil_620.py tests/test_docs_storlek.py
collected 74 items
tests/test_skordare_621.py ............................................. [ 60%]
..................                                                       [ 85%]
tests/test_grundprofil_620.py ......                                     [ 93%]
tests/test_docs_storlek.py .....                                         [100%]
============================== 74 passed in 0.60s ==============================
```

## BIE - korning, kalibrering och avslut

Status: OK. Nyckelord SAMLAT. Alla 114 kandidater (4 lage A + 110 lage B)
behandlade i forsta anropet (manga fick cachetraff via output/kartlaggning_621/
cache fran 621/706). 6 vinnare, 108 markor. samla_706 kopierade 284 och
ersatte 6; rapport.md skriven i samlat/ med nya eldstadsspecifika och
stickprov; kalibreringen traffar mal.

### Korning

```
$ bash scripts/k.sh python3 scripts/skordare_290/andra_pass.py --max-sekunder 480
klara 6 kvar 0

$ ls output/kartlaggning_706/andra/*.json
.../0562.json
.../0885.json
.../1277.json
.../1287.json
.../2023.json
.../2560.json

$ ls output/kartlaggning_706/andra/.gjort | wc -l
108
```

### Samla

```
$ bash scripts/k.sh python3 scripts/skordare_290/samla_706.py
kopior=284 ersatta=6
```

### Rapport

```
$ bash scripts/k.sh python3 scripts/skordare_290/rapport_290.py --dir output/kartlaggning_706/samlat
rapport skriven output/kartlaggning_706/samlat/rapport.md avvikelser=273
```

### Kalibrering

```
BAF-traff: 11/11 (mal 11/11)
BAG-traff totalt: 27/40 = 67.5 % (mal 70)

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
```

### Mal

Alla fyra mal natta.

```
(a) Alla kommuner med http-webb och utan eldstadssida: 114 (lage A 4 + lage B 110) behandlade. kvar 0.
(b) Fore -> Efter (samlat/):
    eldstadsspecifik: 153 -> 159  (mal >= 153)
    niva1_kandidat : 120 -> 122  (mal >= 120)
(c) Kalibrering: 27/40 (mal >= 27/40); ingen pilot lagre an fore (piloter ororda, kommunerna 709 lag utanfor piloturvalet).
(d) rapport.md i samlat/ har 'Fore/Efter', 'Nya eldstadsspecifika (via pass2_start)' (kod, namn, url) och 'Stickprov (5 vinnare): titel + forsta 200 tecken av sektion'.
```

### Stickprov (for Claudes falska traffar-bedomning)

```
0562 Finspang   titel: 'Eldning - Finspangs kommun'           sektion: (ingen h2/h3)
0885 Borgholm   titel: 'Eldstader - Borgholms kommun'         sektion: (ingen h2/h3)
1277 Astorp     titel: 'Vedeldning - Astorp'                  sektion: 'Ska du installera en kamin eller genomfora ...'
1287 Trelleborg titel: 'Vedeldning - Trelleborgs kommun'      sektion: (ingen h2/h3)
2023 Malung-Salen titel: 'Bygg och plan   Malung-Salen'       sektion: (ingen h2/h3)
```

### Tester

```
$ bash scripts/k.sh python3 -m pytest tests/test_skordare_621.py tests/test_grundprofil_620.py tests/test_docs_storlek.py
============================== 74 passed in 0.60s ==============================
```

Playwright: EJ KORD (specen begar inget UI-test; ingen Playwright for skordare).

### Commit och push

```
$ git add scripts/skordare_290/_pass2_lib.py scripts/skordare_290/andra_pass.py tests/test_skordare_621.py
$ git commit -m 'Skordare 709: andra pass via startsidan'
[natt/2026-11-30 8648e8f] Skordare 709: andra pass via startsidan
 3 files changed, 198 insertions(+), 20 deletions(-)

$ git push origin natt/2026-11-30
To https://github.com/MaxWallin/StartKlart.git
   082d0ff..8648e8f  natt/2026-11-30 -> natt/2026-11-30

$ git checkout main
Switched to branch 'main'
```

## Forslag

- 2 av 6 vinnare ser ut som falska traffar vid stickprov: 0562 Finspang
  (raddningstjanst/eldning, handlar om saker eldning hemma, inte anmalan)
  och 2023 Malung-Salen ('bygg-och-plan', for generiskt). Ovriga 4 pekar
  pa vedeldning/eldstad-sidor. ar_eldstadsspecifik godtar h1 med
  eldstadsord eller tidig text, vilket tillater sidor som handlar om
  eldning men inte anmalan. En framtida session kan skarpa narhetsregeln
  (innehall_ar_eldstad_anmalan finns redan och ar strangare) for
  pass2_start innan en vinnare registreras, och darmed hoja precisionen.
- Pilot 0163 har 0/4 traffar (inga bilaga_rader pa sidan) - orord av 709
  men vard att titta pa.
- 108 kommuner har nu markor 'behandlad utan vinnare'. Ett senare pass
  (t.ex. via webbsokmotor eller en platform-specifik gatare) kan ta
  dessa vidare utan att konkurrera med 709.

## HEAD

```
natt/2026-11-30        : 8648e8fedc35095e4bd797b7f1c72b96582e5713
origin/natt/2026-11-30 : 8648e8fedc35095e4bd797b7f1c72b96582e5713
origin/main            : 01fe63438d5241638bedcb5d6a6a5da149c960c2
git branch --show-current: main
```

VPS ej kontrollerad.

SAMLAT
