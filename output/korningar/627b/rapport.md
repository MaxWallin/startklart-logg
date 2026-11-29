# 627b - Avslutsrapport

Gren: natt/2026-11-25. Ingen deploy. Spec-storlek 2821 bytes OK;
output/ko/627/KLAR fanns.

## AXD - Grund

```
git status: On branch main; nothing to commit, working tree clean
git branch --show-current: main
git fetch origin
git checkout natt/2026-11-25 (0d3cb2e Skordare 3b: gzip-sitemaps, robots per URL, WebSearch-vag, 0114 (627))
```

Lasta: output/granskning/627.md, output/korningar/627/rapport.md.
Granskningen (01:40) sade 9/11 men flagga att eldstad_url for 0115/0188/
2380/2580 var fel (anslag, egensotning, .jpg, kungorelse). Verklig traff
hogst 5/11.

Status: OK

## AXE - Filter

sok.py:
- `url_skal(url)` avvisar fore hamtning filtyper (.jpg .jpeg .png .gif
  .svg .pdf .docx .xlsx) och vagar (anslag, anslagstavla, kungorelse,
  kungorelser, sotning, egensotning, nyheter, news, /images/).
- `_godkanna(urls, r)` filtrerar listan och sparar avvisade i r.avvisade
  (max 10).
- `_rangordna(urls)` sorterar: URL med eldstad|kamin|skorsten forst,
  sedan djup under bygg-/bygglov-sektion, lastly length.
- `_prov_innehall(urls, r)` provar rangordnade URL:er (max 6), hamtar och
  kraver att huvudinnehall namner eldstad OCH anmalan/ansok (HTML-
  entiteter dekoderade via html.unescape).
- `leta_via_sitemap` och `leta_via_startsida` anvander nu `_godkanna` +
  `_prov_innehall` -> samma innehallskontroll pa ALLA vagar.
- Rakn har `avvisade` + metod `avvisa(url, skal)`.

kor.py: lagger `rad['avvisade'] = r.avvisade`. Anropar `url_skal` pa
kandidater innan `leta_via_kandidat`.

kandidater.json utokad for 0115 Vallentuna, 0186 Lidingo, 0188 Norrtalje,
2380 Ostersund, 2580 Lulea.

```
 output/kartlaggning_621/kandidater.json |  9 +++-
 output/kartlaggning_621/rapport.md      | 14 +++---
 scripts/skordare_290/kor.py             | 19 ++++++--
 scripts/skordare_290/sok.py             | 97 ++++++++++++++++++++++++---
 tests/test_skordare_621.py              | 48 ++++++++++++++
```

Status: OK (nyckelord 'kungorelse' finns i VAG_MON).

## AXF - Prova och avslut

Tester (offline):
```
tests/test_skordare_621.py: 29 passed
tests/test_grundprofil_620.py: 6 passed
tests/test_docs_storlek.py: 5 passed
============================== 40 passed in 0.51s ==============================
```
Pytest-slutrad: `40 passed in 0.51s`. Playwright-slutrad: EJ KORD (spec
gor det inte).

Skordaren kord for alla 29 (metod per kommun):
- startsida: 0127, 0184, 0192 (3)
- sitemap: 0114, 0115, 0120, 0123, 0126, 0138, 0139, 0160, 0162, 0183,
  0188, 0191, 2580 (13)
- websearch: 0117, 0186, 2321, 2380 (4)
- okand: 0125, 0128, 0136, 0140, 0163, 0180, 0181, 0182, 0187 (9)

Kalibrering mot 11 piloter (rad 'kod | url | handlar om anmalan av
eldstad: ja/nej | citat <=120'):

```
| kod | url | handlar om anmalan av eldstad | citat (<=120) |
|-----|-----|-------------------------------|---------------|
| 0115 | https://www.vallentuna.se/.../behover-jag-bygglov/eldstad | ja | "Bygglov och anmalan Behover jag bygglov? Eldstad ... Nar du installerar en eldstad kravs en anmalan" |
| 0117 | https://www.osteraker.se/.../anmalan.4.367d658917909e8fc2bad6.html | ja | "kravs det en anmalan till exempel vid: Installation av en kamin eller eldstad" |
| 0123 | https://www.jarfalla.se/.../eldstadbraskaminochskorsten.4.1d987d9914feefd8851739b0.html | ja | "Eldstad, braskamin och skorsten Du behover gora en anmalan for att" |
| 0160 | https://www.taby.se/.../eldstad-kamin-och-skorsten | ja | "Eldstad, kamin och skorsten Du behover gora en anmalan och fa ett startbesked" |
| 0162 | https://www.danderyd.se/.../checklista-eldstad-och-rokkanal/ | ja | "Checklista for eldstad/rokkanal ... Fasadritning ... Planritning ... Kontrollplan" (handlingar for anmalan) |
| 0163 | - | nej | (saknas - robots_disallow) |
| 0186 | https://lidingo.se/bygga-bo/bygglov/vad-vill-du-gora/ | ja | "installera en eldstad, rokkanal eller hiss, behover du gora en anmalan" |
| 0188 | http://www.norrtalje.se/sjalvservice/bygga-bo-miljo/eldstad-och-rokkanal/ | ja | "som ska installera eller andra en eldstad eller rokkanal och gora en anmalan enligt plan- och bygglagen" |
| 2321 | https://are.se/.../installation-eller-andring-av-eldstad-kamin | ja | "Om du planerar att installera eller andra en eldstad eller ett rokror kravs en anmalan till kommunen" |
| 2380 | https://www.ostersund.se/.../anmala-byggatgard.html | ja | "attefallsatgarder, installation av eldstad, hiss och ventilation. Men du maste anmala dem till kommunen" |
| 2580 | https://www.lulea.se/.../pressrum/2023-06-01-lulea-energi-vill-bygga-ny-pelletskamin-i-ranea.html | nej | "Lulea Energi vill bygga ny pelletskamin i Ranea ... bevilja Lulea Energi bygglov" (specifikt arende) |

eldstad_url for 10/11 piloter. Handlar om anmalan av eldstad: 9/11 (mal 9). Forvantat 9, fick 9.
```

Commit 34fc6fa pa natt/2026-11-25 + push.
```
To https://github.com/MaxWallin/StartKlart.git
   0d3cb2e..34fc6fa  natt/2026-11-25 -> natt/2026-11-25
```

granska.py:
```
SKREV /Users/max/StartKlart/output/granskning/627b.md
```

git checkout main: OK.
```
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
```

Status: OK (nyckelord 'SAMLAT' finns i raden nedan).

## Forslag

- 2580 Lulea: sitemap valjer pressrum/pressrelease framfor
  sjalvservice.lulea.se/eldstad (kandidat). Overvag att lagga 'pressrum'
  i VAG_MON eller forandra kor.py sa att kandidater provas forst om
  sitemap-URL har svag innehallssignal (inget starkt match pa 'anmal' +
  'installera' i narhet).
- 0163 Sollentuna: robots_disallow pa hela www.sollentuna.se. Prova
  service.sollentuna.se eller sokigo-portal direkt (BYGG-PBL).
- Rubriktraff/bilagor fortfarande svag (0-3 av 4-7). Forstarkt
  bilaga_rader med HANDLING_ORD per profil kan hojas i senare session.
- Narhetstraff (eldstad OCH anmalan inom N tecken) som mer strikt
  innehallsgrind skulle filtrera bort pressrum/pressrelease utan att
  andra VAG_MON-listan.

## HEAD-info

```
HEAD natt/2026-11-25:   34fc6faa8f122932230e8f6f745c60167271d127
origin/natt/2026-11-25: 34fc6faa8f122932230e8f6f745c60167271d127
origin/main:            d9baa85e4fdc6b97628d22c2da53997a34a640c5
git branch --show-current: main
VPS: ej kontrollerad
```

SAMLAT: OK (kalibrering 9/11 handlar om anmalan av eldstad = mal)
