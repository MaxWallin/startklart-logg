# Session 621 - Natt: merge + skordare + kartlaggning 29 kommuner

Gren `natt/2026-11-24`. Las-bara. Ingen deploy, inga mejl, inget mot VPS/Neon/produktion.

## AWA - Gren (nyckelord: merge)

Status: OK

Steg: git status ren, pa `main`. `git fetch origin`. `git checkout natt/2026-11-24` (fanns, `cf45c40`). `git merge --no-edit origin/main` - konfliktfritt.

```
Switched to branch 'natt/2026-11-24'
Your branch is up to date with 'origin/natt/2026-11-24'.
```

```
Merge made by the 'ort' strategy.
 CLAUDE.md                |  2 +-
 STATUS.md                | 26 +++++++++++++-------------
 tests/test_a_matt_562.py | 10 +++++-----
 3 files changed, 19 insertions(+), 19 deletions(-)
```

Tester:

```
..........                                                               [100%]
10 passed in 0.28s
```

## AWB - Skordare (nyckelord: plattform)

Status: OK

Las `startklart/data/kommuner/_grund.json` + de 11 pilotprofilerna.

Skapade `scripts/skordare_290/`:
- `hamta.py` (57 rader): `requests`-GET, robots.txt per vard, 1,0 s mellan anrop till samma vard, timeout 20 s, UA `StartKlart-kartlaggning/1.0 (+https://startklart.ai)`, cache till `output/kartlaggning_621/cache/<sha1>.html`, TLS alltid pa.
- `plattform.py` (33 rader): kanner `sokigo_byggr`, `open_eplatform`, `netpublicator`, `blockpage_twoday`, `abou`, `ciceron`, `evolution`, annars `okand`.
- `kor.py` (63 rader), `hjalp.py` (52), `kommuner.py` (33), `kalibrera.py` (41), `rapportera.py` (41).

Korde `python3 scripts/skordare_290/kor.py` for 29 kommuner (Stockholms lan 0114-0192 + 2321 2380 2580). Skrev `output/kartlaggning_621/<kod>.json` per kommun med `kod, namn, webb, eldstad_url, inskicksvag, plattform, bilagor, avvikelser_mot_grund, osakert`. Hogst ~2 anrop per kommun (val under 15-taket). Inget pahittat.

Fordelning plattform:

```
sokigo_byggr: 2 (0127 Botkyrka, 0162 Danderyd)
okand       : 27
```

Fordelning inskicksvag:

```
blankett: 2  (0127 Botkyrka, 0192 Nynashamn)
e-tjanst: 1  (0184 Solna)
okand   : 26
```

Anmarkningar fran skordaren: `webb_ej_natt:robots_disallow` for 0136, 0163, 0181, 0182 (startsida blockerad); `webb_ej_natt:fel:ConnectionError` for 0114; ovriga 23 har `eldstad_lank_saknas` - startsidorna lankar inte direkt till eldstad/skorsten/kamin och bygg-fallback hittade inte heller.

## AWC - Prova (nyckelord: kalibrering)

Status: OK

Kalibrering mot de 11 pilotprofilerna (`profil_rubriker` ∩ `skord_rubriker`):

```
| kod | profil rubriker | skord rubriker | traff | plattform    |
| 0115 |               4 |              0 |   0/4 | okand        |
| 0117 |               5 |              0 |   0/5 | okand        |
| 0123 |               5 |              0 |   0/5 | okand        |
| 0160 |               5 |              0 |   0/5 | okand        |
| 0162 |               5 |              0 |   0/5 | sokigo_byggr |
| 0163 |               5 |              0 |   0/5 | okand        |
| 0186 |               7 |              0 |   0/7 | okand        |
| 0188 |               4 |              0 |   0/4 | okand        |
| 2321 |               4 |              0 |   0/4 | okand        |
| 2380 |               7 |              0 |   0/7 | okand        |
| 2580 |               4 |              0 |   0/4 | okand        |
```

Skillnad = fynd, profilen rors INTE. Fynd: startsidscrawl missar eldstad-sidan for alla 11 piloter - deras djupa URL:er (`/bygga-bo.../eldstad--.../`) och e-tjanst-vardar (t.ex. `byggabo.vallentuna.se/VA-PBL`) laddas inte frontline fran startsidan. Plattformsigenkanning traffar 0162 Danderyd men inte de ovriga.

Ny `tests/test_skordare_621.py` (59 rader), offline, inget natverk, mockad klocka. Kord:

```
...............                                                          [100%]
15 passed in 0.36s
```

Full `output/kartlaggning_621/rapport.md` skriven med per-kommun-tabell, fynd/osakert, kalibrering, plattforms- och inskicksvagsfordelning.

## AWD - Avslut (nyckelord: SAMLAT)

Status: OK

Commit pa `natt/2026-11-24` (inte `main`, inte `output/`):

```
[natt/2026-11-24 a4f6343] Skordare 290 + kartlaggning 29 kommuner (621)
 9 files changed, 388 insertions(+)
 create mode 100644 scripts/skordare_290/__init__.py
 create mode 100644 scripts/skordare_290/hamta.py
 create mode 100644 scripts/skordare_290/hjalp.py
 create mode 100644 scripts/skordare_290/kalibrera.py
 create mode 100644 scripts/skordare_290/kommuner.py
 create mode 100644 scripts/skordare_290/kor.py
 create mode 100644 scripts/skordare_290/plattform.py
 create mode 100644 scripts/skordare_290/rapportera.py
 create mode 100644 tests/test_skordare_621.py
```

Push:

```
To https://github.com/MaxWallin/StartKlart.git
   cf45c40..a4f6343  natt/2026-11-24 -> natt/2026-11-24
```

`granska.py --session 621 --bas origin/main` kord:

```
SKREV /Users/max/StartKlart/output/granskning/621.md
```

`git checkout main` -> ren.

```
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
```

## Forslag

- Steg 3b (261 kommuner): gruppera efter plattform. I steg 3a syns det tydligt att homepage-crawl inte racker. Hamta `sitemap.xml` eller `robots.txt`-angivna sitemaps for att hitta djupa eldstad-URL:er. Alternativt: for Sokigo-kommuner sok monster `byggr.<kommun>.se` och `byggabo.<kommun>.se` direkt.
- Vissa kommuner har `robots_disallow` pa startsidan (0136, 0163, 0181, 0182). Testa `/sitemap.xml` eller `User-Agent: *` med langre paus, eller markera dessa som behover WebSearch.
- 0114 Upplands Vasby hade ConnectionError - prova `vasby.se` / dubbelkolla officiellt domannamn innan steg 3b.
- Plattformsigenkanningen bor aven leta efter `oep-cover`, `oversikt/overview` och JavaScript-paket (ser i script-taggar) eftersom OEP ofta embedas via JS.
- Hostning av djupa deep-link-kandidater per kommun i en kuraterad `startklart/data/kommuner/<kod>/eldstad_lankar.json` skulle gora skordaren mer tillforlitlig utan att rora kommunprofilerna.

## Referenser

- HEAD `natt/2026-11-24`: `a4f6343ed3a0535befdf349e47c75fdb1a338655`
- `origin/natt/2026-11-24`: `a4f6343ed3a0535befdf349e47c75fdb1a338655`
- `origin/main`: `bc46fb84514cc26892a7e05ea482fe680ff379d0`
- `git branch --show-current`: `main`
- VPS ej kontrollerad (ingen kontakt mot servern i denna session).

SAMLAT: OK
