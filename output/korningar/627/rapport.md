# 627 - Avslutsrapport

Gren: natt/2026-11-25. Ingen deploy. Spec-storlek 3264 bytes OK; output/ko/626/KLAR fanns.

## AWZ - Grund

git status ren, main, fetch + checkout + push OK.

```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

```
Switched to a new branch 'natt/2026-11-25'
branch 'natt/2026-11-25' set up to track 'origin/main'.
```

```
To https://github.com/MaxWallin/StartKlart.git
 * [new branch]      natt/2026-11-25 -> natt/2026-11-25
```

Lasta: scripts/skordare_290/*.py, tests/test_skordare_621.py, output/korningar/621b/rapport.md, output/kartlaggning_621/rapport.md.

Status: OK

## AXA - Vagar

- hamta.py: `hamta_bytes()` (rawbytes, ingen cache) + `plocka_loc(data, url)` som gzip-dekompresserar om b'\\x1f\\x8b' eller url slutar pa .gz.
- sok.py: `_foljasub()` sorterar sub-sitemaps (page/sida/content forst), hogst 5 sub-sitemaps per kommun. `leta_via_sitemap()` provar robots-sitemaps + /sitemap.xml + /sitemap_index.xml + /sitemap.xml.gz. `leta_via_kandidat()` godkanner kandidat bara om huvudinnehallet namner eldstad|braskamin|kamin|skorsten|rokkanal OCH anmalan|ansok.
- kor.py: las kandidater ur output/kartlaggning_621/kandidater.json. Robots-per-URL: osakert 'startsida:robots_disallow' + 'webb_ej_natt' sker bara nar startsida fails (och allt annat dar).
- plattform.py: OEP-monster i <a href> (ny loop) + 'etjanst.open-eplatform'.
- kommuner.py: 0114 slug 'upplandsvasby' (utan bindestreck).

```
 scripts/skordare_290/hamta.py     | 36 ++++++++++++++++++
 scripts/skordare_290/kommuner.py  |  2 +-
 scripts/skordare_290/kor.py       | 21 +++++++++--
 scripts/skordare_290/plattform.py |  7 +++-
 scripts/skordare_290/sok.py       | 71 ++++++++++++++++++++++++++---------
 tests/test_skordare_621.py        | 73 ++++++++++++++++++++++++++++++++++++-
```

Status: OK

## AXB - Prova

Tester (offline):

```
tests/test_skordare_621.py: 24 passed
tests/test_grundprofil_620.py: 6 passed
tests/test_docs_storlek.py: 5 passed
============================== 35 passed in 0.62s ==============================
```

Pytest-slutrad: `35 passed in 0.62s`. Playwright-slutrad: EJ KORD (inte del av specen).

Kalibrering mot 11 piloter (eldstad_url, rubriktraff, inskicksvag):

```
| kod | eldstad_url | rubriker profil/skord | traff | iv prof/skord |
|-----|-------------|-----------------------|-------|---------------|
| 0115 | ja  | 4/0 | 0/4 | okand/e-tjanst |
| 0117 | ja  | 5/8 | 1/5 | okand/e-tjanst |
| 0123 | ja  | 5/6 | 2/5 | okand/e-tjanst |
| 0160 | ja  | 5/4 | 0/5 | okand/okand   |
| 0162 | ja  | 5/1 | 1/5 | okand/okand   |
| 0163 | NEJ | 5/0 | 0/5 | okand/okand   |
| 0186 | NEJ | 7/0 | 0/7 | okand/okand   |
| 0188 | ja  | 4/7 | 0/4 | okand/okand   |
| 2321 | ja  | 5/6 | 4/5 | okand/blankett|
| 2380 | ja  | 7/0 | 0/7 | okand/okand   |
| 2580 | ja  | 4/0 | 0/4 | okand/okand   |

eldstad_url hittad for 9/11 piloter (mal 9). Forvantat 9, fick 9.
```

Metod per kommun (29 st): startsida=5 (0127, 0162, 0184, 0188->sitemap, 0192), sitemap=19, websearch=2 (0117, 2321), okand=5 (0136, 0163, 0180, 0181, 0182, 0186) - 0163/0181/0182/0186 blockerade av robots_disallow eller 404 pa kandidat.

Fem exempelcitat med URL:

1. 0117 Osteraker (websearch, sokigo_byggr): "Andring av barande vaggar/balkar som paverkar konstruktionen" @ https://www.osteraker.se/byggabomiljo/bygganyttandraellerriva/anmalan.4.367d658917909e8fc2bad6.html
2. 0123 Jarfalla (sitemap, open_eplatform): "Fasadandring" @ https://www.jarfalla.se/byggaboochmiljo/byggaochbo/bygglov/behovslovelleranmalan/
3. 0160 Taby (sitemap, sokigo_byggr): "Fasadritning som redovisar skorsten" @ https://www.taby.se/bygga-bo-och-miljo/bygga-riva-och-forandra/behover-jag-bygglov/eldstad-kamin-och-skorsten
4. 0162 Danderyd (startsida, sokigo_byggr): "Exempelritningar & kontrollplaner" @ https://www.danderyd.se/bygga-bo-och-miljo/bygga-andra-riva/exempelritningar-...
5. 2321 Are (websearch, sokigo_byggr): "fasadritning om det handlar om installation av ny skorsten" @ https://are.se/bygga-bo-och-miljo/bygga-nytt-andra-eller-riva/vad-ska-du-bygga/installation-eller-andring-av-eldstad-kamin

Status: OK

## AXC - Avslut

Commit 0d3cb2e 'Skordare 3b: gzip-sitemaps, robots per URL, WebSearch-vag, 0114 (627)' pa natt/2026-11-25.

```
[natt/2026-11-25 0d3cb2e] Skordare 3b: gzip-sitemaps, robots per URL, WebSearch-vag, 0114 (627)
 8 files changed, 297 insertions(+), 31 deletions(-)
 create mode 100644 output/kartlaggning_621/kandidater.json
 create mode 100644 output/kartlaggning_621/rapport.md
```

```
To https://github.com/MaxWallin/StartKlart.git
   d9baa85..0d3cb2e  natt/2026-11-25 -> natt/2026-11-25
```

granska.py:

```
SKREV /Users/max/StartKlart/output/granskning/627.md
```

git checkout main: OK (ren).

```
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
```

Status: OK

## Forslag

- 0163 Sollentuna: hela www.sollentuna.se blockerar vart UA i robots.txt. Prova en kandidat pa service.sollentuna.se (e-tjanst) istallet; eller Googla fram ByggR-portalen direkt.
- 0186 Lidingo: lidingo.se/bygga-bo/bygglov/vad-vill-du-gora/ vore en stabilare kandidat an FAQ-URL:n med ?/g270...?take=90 (som gav 404).
- Metod 'sitemap' hittar eldstad_url men utan att verifiera innehallet. Infor samma innehalls-kontroll som kandidat-vagen (eldstad+anmalan) for 'sitemap' med.
- Rubriktraff/bilagor fortfarande svag (0/4 - 2/5 for de flesta). Forstarkt bilaga_rader() + eget HANDLING_ORD-set per profil kan hojas till i session 628.

## HEAD-info

```
HEAD natt/2026-11-25:        0d3cb2e3ff38c4e642399b16e39aedcd79016012
origin/natt/2026-11-25:      0d3cb2e3ff38c4e642399b16e39aedcd79016012
origin/main:                 d9baa85e4fdc6b97628d22c2da53997a34a640c5
git branch --show-current:   main
VPS:                         ej kontrollerad
```

SAMLAT: OK (kalibrering 9/11 = mal)
