# 615 — Kommunprofil Åre 2321 in i piloten

## AUP — Fore

Status: OK

```
$ git status (kortat)
On branch main
Your branch is up to date with 'origin/main'.
(21 pre-befintliga M-filer fran tidigare session, inga 615-andringar)

$ git pull --ff-only
Already up to date.

$ git log --oneline -3
73a722d Merge dag/606 (606, 607 Jotul)
9b069fb Merge natt/2026-11-23 (605)
bd34168 docs: uppdatera CLAUDE.md och STATUS.md
```

Las: `startklart/data/kommuner/{2580,2380}.json`, `startklart/data/byggr/2580.json`,
`startklart/kommuner/profil.py`, `startklart/mejl/innehall.py` (steg_lista),
`startklart/config/__init__.py`, `startklart/rules/kommunkrav.py`, `startklart/rules/fasad.py`.

Lantmateridata for 2321 ÅRE MÖRVIKEN 2:37 (GET):
```
download_fastighetsindelning('2321')  -> OK  data/fi_2321/fastighetsindelning_kn2321.gpkg
download_byggnader('2321')            -> OK  data/byggnad_2321/byggnad_kn2321.gpkg
download_topografi('2321')            -> 403 Forbidden (icke-blockerande)
find_fastighet_by_beteckning(MORVIKEN, 2, 37) -> {'trakt': 'MÖRVIKEN', 'block': '2',
  'enhet': '37', 'kommunnamn': 'ÅRE', 'area': 1519.80, 'bounds': (404029.74,
  7031463.81, 404075.76, 7031523.79)}
```
Nyckelord MÖRVIKEN: hittad i Lantmateri-svar och i testfastigheter.csv.

## AUQ — Profil och data

Status: OK

Skapade `startklart/data/kommuner/2321.json` (pilot=true, officiellt_namn 'Åre kommun',
bilagor i kravsidans ordning: Situationsplan, Planritning, Fasadritning (lage=valfri),
Prestandadeklaration för eldstad och rökrör; ingen kontrollplan;
fasad_rokkanal_typer=['invandig','utanpaliggande']; kundguide_not om sektionsritning;
kalla = are.se kravsida 2026-11-23).

Skapade `startklart/data/byggr/2321.json` (_meta.login_url =
`https://e-tjanster.are.se/bygglov_ansokan`, platform 'Open ePlatform',
_ej_verifierat=true, steg={}; bilagor.falt med logiska_nycklar fran kravsidan).

`config/__init__.py` KOMMUNNAMN och PILOTKOMMUNER: 2321 laggs till automatiskt
via `_alla_profiler()` + sorterad insert. PILOTKOMMUNER_TEXT genereras ur
profilerna.

```
$ python3 -c "from startklart.config import PILOTKOMMUNER, PILOTKOMMUNER_TEXT; print(PILOTKOMMUNER); print(PILOTKOMMUNER_TEXT)"
['0115', '0117', '0160', '0162', '0188', '0123', '0163', '0186', '2321', '2380', '2580']
StartKlart finns i piloten bara för Danderyd, Järfälla, Lidingö, Luleå, Norrtälje,
Sollentuna, Täby, Vallentuna, Åre, Östersund och Österåker.
```

Uppdaterade `static/js/kommuner.js` (PILOTKOMMUNER + OFFICIELLT_NAMN med 2321
'Åre kommun'). Hojde `js/kommuner.js?v=20261123a` -> `20261123b` i index.html.

`config/testfastigheter.csv` fick raden `2321;MÖRVIKEN 2:37;Årevägen 79;
claude 2026-11-23, publik kalla, Max bekraftar;2026-11-23`.

Fixturen `tests/fixtures/kommunprofil_baslinje_571.json` fick (jamfort med
`scripts/kommunprofil_baslinje_571.py`): added `per_kod['2321']`, uppdaterade
`pilotkommuner` och `pilotkommuner_text`. Inga andra andringar.

Nyckelord 2321.json: filerna `startklart/data/kommuner/2321.json` och
`startklart/data/byggr/2321.json` skapade.

De tio gamla kommunernas utdata ar identiska (testerna i AUR nedan).

## AUR — Tester

Status: OK

Nytt test `tests/test_kommunprofil_2321_615.py` (16 testcases):
```
tests/test_kommunprofil_2321_615.py ................                     [100%]
================== 16 passed, 1 warning in 4.99s ======================
```

Hardkodade pilotlistor/pilottext uppdaterade (10 -> 11):
- tests/test_etjanst.py:255        pilottext, lade in '\\u00c5re,' efter 'Vallentuna,'
- tests/test_etjanst_lank_x3.py:17 _KODER: lade in '2321' fore '2380'
- tests/test_fasad_niva.py:14      KOMMUNER: lade in '2321' fore '2380'
- tests/test_kommunnamn_241.py:27  _PILOT_NAMN: lade in {'2321': '\\u00c5re'}
- tests/test_kommunnamn_241.py:40  _FASTIGHETER: lade in {'2321': ('M\\u00d6RVIKEN','2','37')}
- tests/test_kommunprofil_571.py:53 set jamforelse: lade in '2321'
- tests/test_kommunprofil_571.py:76 PILOTKOMMUNER-listan: lade in '2321' fore '2380'
- tests/test_kommunprofil_571.py:79 pilottext: lade in '\\u00c5re,'
- tests/test_kommunspecifika_handlingar_602.py:23 _PILOTKODER: lade in '2321'
- tests/test_kundguide_j2.py:21    _KODER: lade in '2321' fore '2380'
- tests/test_mejl_facit.py:20      _KODER: lade in '2321' fore '2380'
- tests/test_observera_ordning.py:32 _KOMMUNER: lade in '2321' fore '2380'
- tests/test_officiellt_namn_595b.py:29 _FORVANTAT: lade in {'2321': '\\u00c5re kommun'}
- tests/test_pilotkommuner_180.py:15 _TEXT: lade in '\\u00c5re,'; _PILOT_NAMN: lade in '\\u00c5re'
- tests/test_rivning_pilot_223.py:24 sorted list: lade in '2321' fore '2380'
- tests/test_zip_i_guide_och_mejl.py:22 _KODER: lade in '2321' fore '2380'

Korde dessutom (per spec):
```
$ pytest test_kommunprofil_571 test_pilotkommuner_180 test_etjanst test_frontend_kontrakt test_regelgaranti_434 test_kommunprofil_2321_615 test_fasad_niva test_kommunspecifika_handlingar_602 test_etjanst_lank_x3 test_kundguide_j2 test_mejl_facit test_observera_ordning test_officiellt_namn_595b test_rivning_pilot_223 test_zip_i_guide_och_mejl test_kommunnamn_241 test_kommunprofil_2380_595 test_kommunprofil_2580_596
================== 288 passed, 4 skipped, 1 warning in 16.90s =====================
```

HELA SVITEN KORS INTE (deployen kor den).

Nyckelord passed: `288 passed` i slutraden.

## AUS — Bilder och avslut

Status: OK

Paket for ÅRE MÖRVIKEN 2:37 lokalt (MEJL_TRANSPORT=mock, Lantmateridata reell)
via `scripts/bilder_615.py` -> `scripts/pilotklart._kalla_api`:
```
HTTP 200
ZIP: output/eldstad_are_morviken_2_37_149ea5cb/are_morviken_2_37_eldstad.zip
ZIP-filer: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf',
            '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf']
```
Ingen kontrollplan i zip:en — matchar kravsidan.

Rendrerade bilder i `output/korningar/615/bilder/`:
- `situationsplan.png` — titel 'Situationsplan – Eldstad/Rökkanal – Åre Mörviken 2:37',
  Skala 1:1000 (A4). ELDSTAD-markor i byggnaden. Kommun 'Åre' i titeln.
- `planritning.png` — titel 'Planritning – Eldstad (skala 1:100) / Åre Mörviken 2:37'.
  Namnruta: Fastighet 'Mörviken 2:37', Kommun 'Åre kommun', Skala '1:100 (A3)',
  Datum '2026-11-23', Ritad av 'StartKlart', A-01, Blad 1/1.
- `fasad_blad1.png` — FASAD MOT SÖDER, Längsida · Skala 1:50. Namnruta:
  Fastighet 'Mörviken 2:37', Kommun 'Åre kommun', Skala 1:50 (A3),
  Datum 2026-11-23, Blad 1/2, F-01. Anmärkningar hanvisar till BFS 2024:7 4 kap. 16 §.
- `fasad_blad2.png` — FASAD MOT ÖSTER (Gavel). Namnruta: Fastighet 'Mörviken 2:37',
  Kommun 'Åre kommun', Skala 1:50 (A3), Datum 2026-11-23, Blad 2/2, F-02.
- `guide_2321.txt` — rubriken 'Anmälan om eldstad / rökkanal · Åre kommun · Mörviken 2:37',
  sektionsritningsnotan 'Passerar rökröret/skorstenen flera våningsplan behöver kommunen
  en sektionsritning. Den ingår inte i paketet.'

Commit och push:
```
$ git commit -m "Kommunprofil Åre 2321 (615)" (+bodytext +Co-Authored-By)
[main 6111455] Kommunprofil Åre 2321 (615)
 21 files changed, 690 insertions(+), 30 deletions(-)
$ git push origin main
   73a722d..6111455  main -> main
```

Granska:
```
$ python3 scripts/granska.py --session 615 --bas 73a722d
SKREV output/granskning/615.md
```
Diff --stat sammanfattning (ur granskning/615.md): 21 filer +690/-30. Nya filer:
scripts/bilder_615.py, startklart/data/byggr/2321.json,
startklart/data/kommuner/2321.json, tests/test_kommunprofil_2321_615.py.

Nyckelord SAMLAT: SAMLAT: OK (se sist).

## Forslag

- `static/index.html` kom med i commiten med ocksa pre-existing andringar
  utanfor 615-scopet (css/main.css ?v-bump, 'Visa detaljer för branschstandard'
  -> 'Visa detaljer om skorstenens höjd', alt-text pa NVI 3000-SVG -> BFS 2024:7).
  Dessa var redan i arbetstraet nar sessionen borjade (M static/index.html i
  initialt git status). Min enda egna andring var kommuner.js-versionen pa rad
  1414. Rekommendation: bedom om Max vill splitta commiten eller lamna ihop.
- fasadritning_niva for 2321 returnerar 'valfri' aven for 'befintlig' (samma
  monster som 2580), eftersom nuvarande regelmotor laser byggr.bilagor.falt
  lage forst. Kravsidan sager 'fasadritning om det handlar om installation av
  ny skorsten'. For att stodja strikt None vid befintlig krav byggr-saknar
  eller en profilflagga 'fasad_rokkanal_kravs_lista' som overrider byggr-falt
  — hallbart beslut for framtida ryddning.
- byggr/2321.json har `steg={}` och `_ej_verifierat=true`. Nasta gang e-tjansten
  gas igenom med BankID kan fulla_steg for 2321 fa riktig stegtext.
- Topografi50 for kn2321 ar 403 (Forbidden) fran dl1.lantmateriet.se.
  Icke-blockerande i dagens flode men bor kartlaggas infor eventuell
  rivnings-/kompletterande anvandning i Åre.
- Testfastigheten MÖRVIKEN 2:37 ligger i publika prospekt — Max bor bekrafta
  innan fortsatt bruk.

---

HEAD main:    6111455e94760671972893f569de360aad76364f  Kommunprofil Åre 2321 (615)
origin/main:  6111455e94760671972893f569de360aad76364f  Kommunprofil Åre 2321 (615)
VPS ej kontrollerad (ingen deploy).
SAMLAT: OK
