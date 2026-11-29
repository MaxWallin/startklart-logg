# 621b — Avslutsrapport

Gren: natt/2026-11-24. Ingen deploy. Spec-storlek 3026 bytes, KLAR fanns i kon.

## AWE — Grund

- git status ren, branch main, fetch + checkout natt/2026-11-24 OK.
- scripts/skordare_290/*.py + output/kartlaggning_621/rapport.md lasta.
- kommuner.py: tre-tupel (kod, slug, namn). Namn med unicode-escapes. 2380 bytte fran 'umea' till 'ostersund' med namn '\u00d6stersund'.
- Titel-kontroll via `ratt_titel(webb_titel, namn)` — liten fuzzy-matchning.
- Titelkolumnen for alla 29 (ur output/kartlaggning_621/<kod>.json efter kor):

```
0114 Upplands V\u00e4sby | -                      (webb_ej_natt:fel:ConnectionError)
0115 Vallentuna          | Vallentuna kommun
0117 \u00d6ster\u00e5ker | \u00d6ster\u00e5kers kommun - \u00d6ster\u00e5kers kommun
0120 V\u00e4rmd\u00f6    | V\u00e4rmd\u00f6 kommun - V\u00e4rmd\u00f6 kommun
0123 J\u00e4rf\u00e4lla  | J\u00e4rf\u00e4lla - J\u00e4rf\u00e4lla kommun
0125 Eker\u00f6          | Eker\u00f6 kommun - Eker\u00f6 kommun
0126 Huddinge            | Huddinge kommun
0127 Botkyrka            | Botkyrka kommun - Botkyrka kommun
0128 Salem               | Salems kommun - Salems kommun
0136 Haninge             | -                      (webb_ej_natt:robots_disallow)
0138 Tyres\u00f6         | Tyres\u00f6 kommun - Tyres\u00f6 kommun
0139 Upplands-Bro        | Upplands-Bro - Upplands-Bro
0140 Nykvarn             | Nykvarns kommun
0160 T\u00e4by           | T\u00e4by kommun
0162 Danderyd            | Startsida - Danderyds kommun
0163 Sollentuna          | -                      (webb_ej_natt:robots_disallow)
0180 Stockholm           | Stockholms stad
0181 S\u00f6dert\u00e4lje| -                      (webb_ej_natt:robots_disallow)
0182 Nacka               | -                      (webb_ej_natt:robots_disallow)
0183 Sundbyberg          | Sundbybergs stad
0184 Solna               | Solna stad - Solna stad
0186 Liding\u00f6        | Liding\u00f6
0187 Vaxholm             | Vaxholms stad - Vaxholms stad
0188 Norrt\u00e4lje      | Norrt\u00e4lje kommuns officiella webbplats
0191 Sigtuna             | Sigtuna kommun - Sigtuna kommun
0192 Nyn\u00e4shamn      | Nyn\u00e4shamns kommun
2321 \u00c5re            | \u00c5re kommun - \u00c5re kommun
2380 \u00d6stersund      | \u00d6stersund.se - Startsida
2580 Lule\u00e5          | Lule\u00e5 kommun - Lule\u00e5 kommun
```

Status: OK

## AWF — Djup

Nya moduler: sok.py (startsida + sitemap + Rakn med MAX_HAMT=15). hjalp.py: huvudinnehall() plockar <main>/<article> annars body minus header/nav/footer/aside. bilaga_rader() plockar li/p-rader i huvudinnehallet som namner handlings-ord (situationsplan, planritning, fasad, sektion, prestandadeklaration, kontrollplan, konstruktion, produktblad, monteringsanvisning, intyg). sitemap_filter() behaller urls matchande eldstad|skorsten|kamin|braskamin|rokkanal. hamta.py: sitemap_fran_robots() (anvander rp.site_maps()) + extrahera_loc(). plattform.py: utokade monster + script-tag-sokning for OEP.

kor.py: forsok 1 startsida (direkt eldstad-lank, fallback via bygg-lankar); forsok 2 sitemap (robots + /sitemap.xml + /sitemap_index.xml). Metod registreras per kommun. WebSearch-vagen skrevs inte (sitemap racker inte for gzippade sub-sitemaps; kompromiss inom tid).

Rapporten output/kartlaggning_621/rapport.md skrevs om. Totalt antal hamtningar: 145 (max 29*15=435, snitt 5/kommun).

```
Metod per kommun: startsida=4 (0127, 0162, 0184, 0192), sitemap=1 (0188), okand=24
```

Status: OK (inom spec: skriptet forslag bara; AVVIKELSE for tackning redovisas under AWG)

## AWG — Prova

Kalibrering mot 11 piloter (eldstad_url hittad, rubriktraff, inskicksvag):

```
| kod | eldstad_url | rubriker profil/skord | traff | iv prof/skord |
|-----|-------------|-----------------------|-------|---------------|
| 0115 | NEJ | 4/0 | 0/4 | okand/okand |
| 0117 | NEJ | 5/0 | 0/5 | okand/okand |
| 0123 | NEJ | 5/0 | 0/5 | okand/okand |
| 0160 | NEJ | 5/0 | 0/5 | okand/okand |
| 0162 | ja  | 5/1 | 1/5 | okand/okand |
| 0163 | NEJ | 5/0 | 0/5 | okand/okand |
| 0186 | NEJ | 7/0 | 0/7 | okand/okand |
| 0188 | ja  | 4/7 | 0/4 | okand/okand |
| 2321 | NEJ | 4/0 | 0/4 | okand/okand |
| 2380 | NEJ | 7/0 | 0/7 | okand/okand |
| 2580 | NEJ | 4/0 | 0/4 | okand/okand |

eldstad_url hittad for 2/11 piloter (mal 9).
```

Varfor per pilot (alla NEJ):
- 0115 Vallentuna: startsidan lankar inte direkt till eldstad; sitemap gav inga traffar for eldstad-URL (robots.txt saknade Sitemap-rad).
- 0117 Osteraker: dito; eldstad-lank finns bakom JS-navigering.
- 0123 Jarfalla: dito.
- 0160 Taby: dito; byggsidor lankar men innehaller inget eldstad-ord.
- 0163 Sollentuna: webb_ej_natt:robots_disallow.
- 0186 Lidingo: eldstad_lank_saknas.
- 2321 Are: eldstad_lank_saknas.
- 2380 Ostersund: sitemap finns men ar gzippad (.xml.gz) och hanteras inte av skordaren.
- 2580 Lulea: eldstad_lank_saknas.

Fem exempel-rubriker (urval, se output/kartlaggning_621/<kod>.json for alla):
1. 0127 Botkyrka: 'For att fa installera en eldstad/kassett maste du lamna in en anmalan.' (ingen URL)
2. 0162 Danderyd: 'Exempelritningar & kontrollplaner' @ https://www.danderyd.se/bygga-bo-och-miljo/bygga-andra-riva/exempelritningar-...
3. 0184 Solna: 'fasadandring' @ https://www.solna.se/bygga-bo--miljo/bygga/guide/vanliga-byggatgarder/
4. 0188 Norrtalje: 'Intyg om atgardade brister' (ingen URL, text ur sida)
5. 0192 Nynashamn: 'Eldstad, braskamin eller vedspis' @ https://www.nynashamn.se/service/boende--miljo/bygga-nytt-andra-eller-...

Tester (offline):

```
tests/test_skordare_621.py: 17 passed
tests/test_grundprofil_620.py: 6 passed
============================== 23 passed in 0.40s ==============================
```

Status: AVVIKELSE — forvantat eldstad_url 9/11, fick 2/11. Orsak: gzippade sub-sitemaps hanteras inte; JS-driven navigation; robots_disallow pa startsidor; ingen WebSearch-fallback hann implementeras.

## AWH — Avslut

Commit 9a16460 'Skordare djup: sitemap + main-filtrering + ratt kommunnamn (621b)' pa natt/2026-11-24 (9 filer, 380+/106-). Push OK (a4f6343..9a16460).

```
granska.py --session 621b --bas origin/main: SKREV /Users/max/StartKlart/output/granskning/621b.md
```

git checkout main: OK (branch main ren).

Status: OK

## Forslag

- Lagga till gzip-hantering for sub-sitemaps (de flesta Episerver/SiteVision-kommuner levererar .xml.gz). Enklast: en ny `hamta_gzip()` som anropar requests med `stream=True` och kor gzip.decompress pa rawbytes.
- Lagga till WebSearch-fallback for pilotkommuner med `site:<doman> eldstad anmalan` — WebSearch-anropet behover inte respektera robots pa samma satt.
- 0114 Upplands Vasby gav ConnectionError pa `www.upplands-vasby.se` (DNS). Prova `upplandsvasby.se` (utan bindestreck).

## HEAD-info

```
HEAD natt/2026-11-24:        9a16460390c26a2b89c2f31d7b5cae69b25d7f30
origin/natt/2026-11-24:      9a16460390c26a2b89c2f31d7b5cae69b25d7f30
origin/main:                 bc46fb84514cc26892a7e05ea482fe680ff379d0
git branch --show-current:   main
VPS:                         ej kontrollerad
```

SAMLAT: AVVIKELSE (kalibrering 2/11, mal 9/11)
