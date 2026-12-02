# Session 725 - Natt: rattning av 722 (pass2_godkand)

## BJX - nytt villkor

Status: OK
Nyckelord: STARK_MON

Kontroll av spec-fil och ko:

```
    3121 output/spec/725_natt_pass2_ratt.md
output/ko/725/
```

Endast 725 PAGAR utan KLAR/AVBRUTEN (ingen annan parallell PAGAR).

Gren och HEAD:

```
gren natt/2026-12-01
Switched to branch 'natt/2026-12-01'
Your branch is up to date with 'origin/natt/2026-12-01'.
Already up to date.
f8172fba653c78642ed71fb0008346f5ff387c90
```

Andringar i scripts/skordare_290/_pass2_lib.py:
- SCRIPT-strip (SKRIPT_MON) via rensa_script(html) tar bort <script>, <style>, <noscript> med re.I | re.S.
- STARK_MON = r'eldstad|kamin|skorsten|r\u00f6kkanal|rokkanal|braskamin|kakelugn|vedeldning' (re.I).
- ar_stark(html, url): traff i title, h1 eller urlsplit(url).path.
- pass2_godkand(html, url): ren = rensa_script(html). RADDNING_MON mot url och titel(ren). ar_eldstadsspecifik(ren) kravs. Sant om ar_stark(ren, url); annars sant bara om innehall_ar_eldstad_anmalan(ren) OCH eldstadssektion(ren) inte ar None.

Nya tester i tests/test_skordare_621.py:
- test_pass2_godkand_script_tung_titel_url_sant: script-tung sida, title 'Eldstad', url /eldstad/ -> True.
- test_pass2_godkand_hubbsida_utan_eldstadssektion_falsk: title 'Bygg och plan', text 'anmalan om eldstad', ingen eldstadssektion -> False.
- test_pass2_godkand_titel_eldstader_utan_anmalan_sant: title 'Eldstader' utan anmalansord -> True.

pytest tests/test_skordare_621.py:

```
......................................................................   [100%]
70 passed in 0.71s
```

## BJY - omprovning och avslut

Status: OK
Nyckelord: SAMLAT

omprova_pass2.py uppdaterad till att prova bade andra/*.json och andra/.avvisad/*.json, flytta godkand fran .avvisad tillbaka till andra/<kod>.json och ta bort .gjort/<kod>, logga 'kod, url, title, godkand ja/nej, stark ja/nej'.

python3 scripts/skordare_290/omprova_pass2.py:

```
kod=1277 url=https://www.astorp.se/bygga-bo-miljo-och-trafik/miljo-och-halsoskydd/vedeldning.html title=Vedeldning - \u00c5storp godkand=ja stark=ja
kod=1287 url=https://www.trelleborg.se/bygga-bo-miljo/energi-och-varme/vedeldning/ title=Vedeldning - Trelleborgs kommun godkand=ja stark=ja
kod=2023 url=https://www.malung-salen.se/bygga-bo-och-miljo/bygg-och-plan title=Bygg och plan | Malung-S\u00e4len godkand=nej stark=nej
kod=0562 url=https://www.finspang.se/omsorgochtrygghet/beredskap-och-raddningstjanst/raddningstjanst/hem-och-fritid/eldning title=Eldning - Finsp\u00e5ngs kommun godkand=nej stark=nej
kod=0885 url=https://www.borgholm.se/eldstader/ title=Eldst\u00e4der - Borgholms kommun godkand=ja stark=ja
kod=2023 url=https://www.malung-salen.se/bygga-bo-och-miljo/bygg-och-plan title=Bygg och plan | Malung-S\u00e4len godkand=nej stark=nej
kod=2560 url=https://www.alvsbyn.se/bygga-bo-och-miljo/bygga-andra-eller-riva/bygganmalan/eldstad/ title=Eldstad | \u00c4lvsbyns kommun godkand=ja stark=ja
omprovade=7 avvisade=3
```

Resultat efter flyttar:
- andra/: 0885.json, 1277.json, 1287.json, 2560.json (alla godkanda)
- andra/.avvisad/: 0562.json, 2023.json (avvisade, markorer i .gjort/)

python3 scripts/skordare_290/samla_706.py:

```
kopior=286 ersatta=4
```

python3 scripts/skordare_290/rapport_290.py --dir output/kartlaggning_706/samlat (fore omprova):

```
- eldstad_ej_natt: 128
- eldstadsspecifik: 156
- json: 290
- niva1_kandidat: 121
- robots: 1
- webb_ej_natt: 23
```

python3 scripts/skordare_290/rapport_290.py --dir output/kartlaggning_706/samlat (efter omprova + samla):

```
- eldstad_ej_natt: 128
- eldstadsspecifik: 157
- json: 290
- niva1_kandidat: 122
- robots: 1
- webb_ej_natt: 23
```

python3 scripts/skordare_290/kalibrera.py --dir output/kartlaggning_706/samlat (slutraderna):

```
BAF-traff: 11/11 (mal 11/11)
BAG-traff totalt: 27/40 = 67.5 % (mal 70)
```

Pilotpoang per kod:

```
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

Mal:
- (a) 0562 och 2023 avvisade: OK.
- (b) 0885, 1277, 1287, 2560 godkanda: OK.
- (c) Kalibrering 27/40 (inte lagre); ingen pilot lagre an fore (pilotgruppen ror inga filer i andra/): OK.
- (d) eldstadsspecifik/niva1_kandidat: fore 156/121, efter 157/122: OK.

pytest tests/test_skordare_621.py tests/test_grundprofil_620.py tests/test_docs_storlek.py:

```
........................................................................ [ 88%]
.........                                                                [100%]
81 passed in 0.60s
```

Commit och push:

```
[natt/2026-12-01 e07793a] Skordare 725: pass2_godkand med stark signal och script bort
 3 files changed, 108 insertions(+), 31 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   f8172fb..e07793a  natt/2026-12-01 -> natt/2026-12-01
```

## Forslag

- Omprova_pass2 processar en kod tva ganger om den flyttas fran andra/ till .avvisad/ under samma kornings forsta loop; bygg en sedda-mangd pa kod sa att andra passet (over .avvisad/) hoppar over just-flyttade filer.
- 2321 Are och 2380 Ostersund ligger nara granserna i kalibreringen (3/5 resp 1/5 BAG-ord); overvag en kortlista med profilbaserade bilagerubriker som ej fangas av HANDLING_ORD i dag.
- 0163 Taby/Sollefte ger inga bilaga_rader pa sidan (robots_disallow); bevaka om det blockerar mer an en kalibreringsmatris framover.

## Avslut

```
HEAD natt/2026-12-01: e07793ad401aea7f6a24f9faae8696b3e161bb05
origin/natt/2026-12-01: e07793ad401aea7f6a24f9faae8696b3e161bb05
origin/main:          422daa29651562b684d945c0e5d2217a1782a69c
git branch --show-current: main
```

VPS ej kontrollerad.

SAMLAT
