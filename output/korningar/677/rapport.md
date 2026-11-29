# Rapport 677 - Jamfor parkerat_647_648/651/666 mot main och arkivera

Spec: output/spec/677_parkerat_jamfor_arkivera.md (1878 bytes, OK).
Ko/676: KLAR finns (ingen PAGAR utan KLAR/AVBRUTEN).

## BEW - jamforelse

Nyckelord: jamforelse.

Metod: output/korningar/677/jamfor.py laser varje patch, extraherar rader som borjar med '+' (ej '+++'), strippar, hoppar over rader kortare an 8 tecken, grep -F mot filens nuvarande version pa main. Kopierade filer (ej patch) jamfors med cmp mot motsvarande sokvag pa main; vid skillnad grep -F pa 3 karakteristiska rader.

### parkerat_647_648

Tabell per patch (patch | fil | tillagda rader | finns pa main | saknas):

```
647_648.patch | static/index.html                         | 26 | 14 | 12
647_648.patch | static/js/eldstad.js                      |  4 |  4 |  0
647_648.patch | static/js/map.js                          |  1 |  1 |  0
658.patch     | static/index.html                         | 26 | 14 | 12
658.patch     | static/js/eldstad.js                      |  4 |  4 |  0
658.patch     | static/js/map.js                          |  1 |  1 |  0
658.patch     | tests/test_fastighetstyp_tilluft_469.py  |  4 |  4 |  0
658.patch     | tests/test_visa_hamtade_470.py           | 12 | 12 |  0
658.patch     | tests/test_visa_skorsten_472.py          |  1 |  1 |  0
660.patch     | static/index.html                         | 26 | 14 | 12
660.patch     | static/js/eldstad.js                      |  4 |  4 |  0
660.patch     | static/js/map.js                          |  1 |  1 |  0
660.patch     | tests/test_fastighetstyp_tilluft_469.py  |  4 |  4 |  0
660.patch     | tests/test_visa_hamtade_470.py           | 12 | 12 |  0
660.patch     | tests/test_visa_skorsten_472.py          |  1 |  1 |  0
662.patch     | static/index.html                         | 26 | 14 | 12
662.patch     | static/js/eldstad.js                      |  4 |  4 |  0
662.patch     | static/js/map.js                          |  1 |  1 |  0
662.patch     | tests/test_faktaruta_rokror_387.py       |  3 |  3 |  0
662.patch     | tests/test_fastighetstyp_tilluft_469.py  |  4 |  4 |  0
662.patch     | tests/test_frontend_kontrakt.py          |  2 |  2 |  0
662.patch     | tests/test_matt_ruta_189.py              |  2 |  2 |  0
662.patch     | tests/test_ordning_steg3_284.py          |  1 |  1 |  0
662.patch     | tests/test_paket_a_466.py                |  1 |  1 |  0
662.patch     | tests/test_rokror_alternativ_297.py      |  3 |  3 |  0
662.patch     | tests/test_rokror_forifyllning_211.py    |  4 |  4 |  0
662.patch     | tests/test_rokror_stos150_282.py         |  4 |  4 |  0
662.patch     | tests/test_stosledtext_219.py            |  1 |  1 |  0
662.patch     | tests/test_visa_hamtade_470.py           | 12 | 12 |  0
662.patch     | tests/test_visa_skorsten_472.py          |  3 |  3 |  0
```

Saknade rader (per patch, alla 12 i static/index.html): cache-busting versionsstrangar for CSS och 11 JS-filer med `?v=20261126b` (647_648/658/660) resp `?v=20261127f` (662). Nuvarande main har `?v=20261127k`. Grep -F-verifiering:

```
$ bash scripts/k.sh grep -E "\?v=" /Users/max/StartKlart/static/index.html | head -2
<link rel='stylesheet' href='css/main.css?v=20261127k'>
<script src='js/pilot.js?v=20261127k'></script>
```

Kopierade filer:

```
$ cmp output/parkerat_647_648/test_inget_register_648.py tests/test_inget_register_648.py; echo $?
0
$ cmp output/parkerat_647_648/test_vald_byggnad_647.py tests/test_vald_byggnad_647.py; echo $?
0
```

Slutsats parkerat_647_648: **INNE**. Tillagda rader i de 4 patcherna finns ordagrant i main, utom cache-busting-raderna i static/index.html som ersatts av nyare version (20261127k) via senare cacheversion-commits. Kopierade testfiler ar bit-for-bit identiska med main.

Status: OK

### parkerat_651

Tabell per patch:

```
651.patch     | startklart/routes/eldstad.py              |  9 |  9 |  0
651.patch     | static/index.html                         | 12 |  0 | 12
651.patch     | static/js/eldstad.js                      | 18 | 17 |  1
659/659.patch | startklart/routes/eldstad.py              |  9 |  9 |  0
659/659.patch | static/index.html                         | 12 |  0 | 12
659/659.patch | static/js/eldstad.js                      | 28 | 28 |  0
659/659.patch | tests/test_frontend_eldstad_behavior.py  | 19 | 19 |  0
659/659.patch | tests/test_frontend_sektioner.py         | 12 | 12 |  0
659/659.patch | tests/test_kh_kundflode_522.py           |  6 |  6 |  0
661/661.patch | static/index.html                         | 12 |  0 | 12
661/661.patch | tests/test_frontend_eldstad_behavior.py  |  2 |  2 |  0
```

Saknade rader:
- static/index.html i de tre patcherna: samtliga 12 saknade rader ar cache-busting-strangar med `?v=20261126a` (651), `?v=20261127c` (659), `?v=20261127e` (661). Alla ersatta av `?v=20261127k` i main (senare cacheversion-bump).
- static/js/eldstad.js (651.patch): 1 rad `var _trosk = 400;`. Denna fanns i intermediate-versionen men ersattes nar C2a-skyddet flyttades till servern.

```
$ bash scripts/k.sh git log -S "_trosk" --oneline -- static/js/eldstad.js
d74fe11 Ko 663: Skydd C2a konstruktionshandling pa servern
6ce00bd 522: konstruktionshandling i kundflodet (dold uppladdning + gul paminnelse nar vikt saknas)
$ bash scripts/k.sh grep -n "_trosk" /Users/max/StartKlart/static/js/eldstad.js
(inget - exit 1)
```

Kommentar: 651.patch (fran 651-sessionen) laggger `var _trosk = parseInt(ELD_TUNG_ELDSTAD_KG || 400, 10);`. Commit d74fe11 (Ko 663, kanonisk 651) ersatter detta med server-driven text via `_eldKhBannerTextOkand` som faller tillbaka pa en konstant 400 kg-text. Beteendet ar bevarat; variabelraden ar borttagen till forman for server-regeln.

Kopierade filer:

```
$ cmp output/parkerat_651/konstruktionshandling.py startklart/rules/konstruktionshandling.py; echo $?
cmp: EOF on output/parkerat_651/konstruktionshandling.py
1
$ cmp output/parkerat_651/659/konstruktionshandling.py startklart/rules/konstruktionshandling.py; echo $?
0
$ cmp output/parkerat_651/661/konstruktionshandling.py startklart/rules/konstruktionshandling.py; echo $?
0
$ cmp output/parkerat_651/konstruktionshandling_651.json tests/fixtures/konstruktionshandling_651.json; echo $?
0
$ cmp output/parkerat_651/659/konstruktionshandling_651.json tests/fixtures/konstruktionshandling_651.json; echo $?
0
$ cmp output/parkerat_651/661/konstruktionshandling_651.json tests/fixtures/konstruktionshandling_651.json; echo $?
0
$ cmp output/parkerat_651/659/test_konstruktionshandling_651.py tests/test_konstruktionshandling_651.py; echo $?
0
$ cmp output/parkerat_651/661/test_konstruktionshandling_651.py tests/test_konstruktionshandling_651.py; echo $?
0
```

Tva filer differ:
- `output/parkerat_651/konstruktionshandling.py` (85 rader) ar ett tidigare utkast. Main (`startklart/rules/konstruktionshandling.py`) har extra kod (BANNER_TEXT_OKAND_VIKT m.m.). Tre karakteristiska rader fran parkerat finns i main:

```
$ grep -F "_ar_tung(vikt_kg, tung_eldstad)" startklart/rules/konstruktionshandling.py
def _ar_tung(vikt_kg, tung_eldstad):
    tung = _ar_tung(vikt_kg, tung_eldstad)
$ grep -F "UTANPALIGGANDE_TEXT" startklart/rules/konstruktionshandling.py
UTANPALIGGANDE_TEXT = (
    svar['text'] = UTANPALIGGANDE_TEXT if utan else TUNG_TEXT
$ grep -F "def berakna(vikt_kg, rokkanal_typ, tung_eldstad=None):" startklart/rules/konstruktionshandling.py
def berakna(vikt_kg, rokkanal_typ, tung_eldstad=None):
```

- `output/parkerat_651/test_konstruktionshandling_651.py` (85 rader) ar strikt delmangd av `tests/test_konstruktionshandling_651.py` (109 rader) som laggger tester for `_trosk = 400 not in js`, `banner_text_okand_vikt` och `test_berakna_alltid_banner_text`:

```
$ diff output/parkerat_651/test_konstruktionshandling_651.py tests/test_konstruktionshandling_651.py | head -4
85a86,109
>     assert '_trosk = 400' not in js, '_trosk = 400 finns kvar i eldstad.js'
>     assert 'parseInt(ELD_TUNG_ELDSTAD_KG' not in js, 'ELD_TUNG_ELDSTAD_KG anvands fortfarande'
```

Slutsats parkerat_651: **INNE**. Tillagda rader i patcherna finns i main utom (a) cache-busting-strangar (ersatta) och (b) `var _trosk = 400;` (borttagen till forman for server-regeln i commit d74fe11 Ko 663). Kopierade filer antingen identiska eller strikt delmangd av main.

Status: OK

### parkerat_666

Tabell per patch:

```
666.patch | startklart/routes/eldstad.py              | 12 | 12 |  0
666.patch | static/index.html                         | 12 |  0 | 12
666.patch | static/js/eldstad.js                      | 22 | 22 |  0
666.patch | tests/test_befintlig_skorsten_424.py     | 10 | 10 |  0
666.patch | tests/test_fasad_nvi3000_408.py          | 17 | 17 |  0
666.patch | tests/test_fasadvarning_varfor_589.py    |  8 |  8 |  0
667.patch | startklart/routes/eldstad.py              | 12 | 12 |  0
667.patch | static/index.html                         | 12 |  0 | 12
667.patch | static/js/eldstad.js                      | 22 | 22 |  0
667.patch | tests/test_befintlig_skorsten_424.py     | 10 | 10 |  0
667.patch | tests/test_fasad_nvi3000_408.py          | 17 | 17 |  0
667.patch | tests/test_fasadvarning_varfor_589.py    |  8 |  8 |  0
667.patch | tests/test_not_under_nock_618.py         |  8 |  8 |  0
667.patch | tests/test_visa_skorsten_472.py          |  6 |  6 |  0
```

Saknade rader: 12 per patch, alla cache-busting-strangar `?v=20261127i` (bada patcherna). Main har `?v=20261127k`.

Kopierade filer:

```
$ cmp output/parkerat_666/fasad_text.py startklart/rules/fasad_text.py; echo $?
0
$ cmp output/parkerat_666/fasad_text_666.json tests/fixtures/fasad_text_666.json; echo $?
0
$ cmp output/parkerat_666/test_fasad_text_666.py tests/test_fasad_text_666.py; echo $?
0
$ cmp output/parkerat_666/test_not_under_nock_618_667.py tests/test_not_under_nock_618.py; echo $?
0
$ cmp output/parkerat_666/test_visa_skorsten_472_667.py tests/test_visa_skorsten_472.py; echo $?
0
$ cmp output/parkerat_666/test_js_regellogik.py tests/test_js_regellogik.py; echo $?
1 (differ: char 416, line 16)
```

Enda differensen: `test_js_regellogik.py` har i main fatt 4 extra nyckelord i en lista:

```
$ diff output/parkerat_666/test_js_regellogik.py tests/test_js_regellogik.py
15a16,19
>     'fasadritning_niva_per_rokkanal',
>     'niva_per_rokkanal',
>     'fasadritning_niva',
>     'Kommunen beg',
```

Parkerat-versionens innehall ar strikt delmangd av main-versionen.

Slutsats parkerat_666: **INNE**. Tillagda rader i patcherna finns i main utom cache-busting-strangar (ersatta av nyare version). Kopierade filer antingen identiska eller strikt delmangd av main.

Status: OK

## BEX - arkivering

Nyckelord: SAMLAT.

Antal filer fore mv:

```
$ find output/parkerat_647_648 output/parkerat_651 output/parkerat_666 -type f | wc -l
26
$ find output/arkiv/parkerat_2026-11-28 -type f | wc -l
0
```

mv-kommandon:

```
$ bash scripts/k.sh mv output/parkerat_647_648 output/arkiv/parkerat_2026-11-28/parkerat_647_648
$ bash scripts/k.sh mv output/parkerat_651 output/arkiv/parkerat_2026-11-28/parkerat_651
$ bash scripts/k.sh mv output/parkerat_666 output/arkiv/parkerat_2026-11-28/parkerat_666
```

Antal filer efter mv:

```
$ find output/arkiv/parkerat_2026-11-28 -type f | wc -l
26
```

26 fore + 0 i arkiv = 26 efter i arkiv. Summan bevarad.

ls output/ (parkerat_*): tomt - inga kvar.
ls output/arkiv/parkerat_2026-11-28/: parkerat_647_648, parkerat_651, parkerat_666 (parkerat_670 och parkerat_671 fanns sedan 674).

Status: OK

## Forslag

- Alla tre mapparna (647_648, 651, 666) ar nu bevisade INNE i main och arkiverade. Beslutsloggen i docs/arkiv/beslutslogg_2026-10.md kan uppdateras med referens till denna rapport.
- Det kvarvarande skillnaden i parkerat_651/konstruktionshandling.py (saknar BANNER_TEXT_OKAND_VIKT) och i tests ar artefakter av iterativ utveckling - alla relevanta rader ar inne i main.
- `var _trosk = 400;` ar enda icke-cache-busting-rad som saknas, och det ar en medveten borttagning i d74fe11 (Ko 663) till forman for server-regeln.
- Hjalpscriptet output/korningar/677/jamfor.py kan aterovanvandas i framtida arkiveringssessioner.

## Slut

```
$ bash scripts/k.sh git log --oneline -1
4f4bf8c Skordare 673: PDF-filnamn som bilageindikation
$ bash scripts/k.sh git rev-parse origin/main
4f4bf8c084c2a584edfecb4b5db99320cdad1e4e
$ bash scripts/k.sh git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
$ bash scripts/k.sh ls output/ | grep -E "parkerat_"
(inget)
$ bash scripts/k.sh ls output/arkiv/parkerat_2026-11-28/
parkerat_647_648
parkerat_651
parkerat_666
parkerat_670
parkerat_671
```

VPS ej kontrollerad.

SAMLAT
