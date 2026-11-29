# AVSLUTSRAPPORT - Session 282

## UN - baslinje
Status: OK. Nyckelord: BASLINJE.

```
a9f5b4a docs(session281): contura invandigt rokrorsmatt, provlista (ej inlast)
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
BASLINJE anvander HEAD a9f5b4a980dfb047ffcfee71c82059e614892d80
BASLINJE OK
a9f5b4a980dfb047ffcfee71c82059e614892d80
a9f5b4a980dfb047ffcfee71c82059e614892d80
```

Spec-fil 4742 bytes verifierad (`bash scripts/k.sh wc -c output/spec/282_contura_stos150_forifyllning.md`):
```
    4742 /Users/max/StartKlart/output/spec/282_contura_stos150_forifyllning.md
```

273-villkoren hittade i `static/js/eldstad.js`:
```
249:    eldKundflodeApplyFalt(kodVal);
1655:function eldKundflodeApplyFalt(kommun_kod) {
1677:function eldKundflodeApplyRegister(modelFranRegister, harRokrorIRegister) {
2038:  eldKundflodeApplyRegister(false, false);
2076:  if (!mod) { eldByggMattRuta(null); eldKundflodeApplyRegister(false, false); return; }
2087:  eldKundflodeApplyRegister(true, mod.rokror_diameter_mm != null);
```

SELECT i Neon (Contura 510 Style + Jotul F 305 B):
```
{'varumarke': 'Contura', 'modell': '510 Style', 'flaggor': ['endast_ytterdiameter'], 'rok': 150}
Jotul F 305 B: rokror_diameter_mm=150, flaggor=null (riktigt registervarde)
```

FORE-bilder genererade (iPhone 390x844 + dator 1280x900, KUNDFLODE=1, 0162):
```
-rw-r--r--    1 max  staff   77667 fore_dator_510.png
-rw-r--r--    1 max  staff   76747 fore_dator_jotul.png
-rw-r--r--    1 max  staff   63630 fore_iphone_510.png
-rw-r--r--    1 max  staff   61595 fore_iphone_jotul.png
```
Visar att eld-rokror-wrap doldes helt for Contura 510 Style per 273.

## UO - forifyllning och klartext
Status: OK. Nyckelord: stos.

Server-API, `startklart/routes/produkter.py:_bygg_eldstad_post` exponerar flaggan via nytt falt `rokror_endast_ytterdiameter`:
```
{
  "rokror": 150,
  "endast": true
}
```

JS: `eldRokrorForifyll(mm, kalla, endastYtter)` i `static/js/eldstad.js` - ny gren vid `endastYtter`:
```
raden = 'R\u00f6kr\u00f6rsdiameter ' + strVal + ' mm (anslutningsstos ' + strVal + ' mm utv\u00e4ndigt enligt tillverkaren)';
```

`eldKundflodeApplyRegister(modelFranRegister, harRokrorIRegister, endastYtter)` visar wrap vid `(!harRokrorIRegister || endastYtter)`. `eldModChange` skickar `!!mod.rokror_endast_ytterdiameter` till bada.

Playwright-verifiering direkt mot localhost efter restart:
```
syns: True
txt: 'Rökrörsdiameter 150 mm (anslutningsstos 150 mm utvändigt enligt tillverkaren)'
diam: 150
```

Siffran kommer ur registret (`strVal = String(mm)`), inte hardkodad. Validering i `eldValideraSteg2` oforandrad - kraver inget varde nar redigering doldes (`rrSynlig && redSynlig && !_eldRokrorDiam()`).

## UP - tester och kontroll
Status: AVVIKELSE. Nyckelord: rokror.

Ny testfil `tests/test_rokror_stos150_282.py` (9 tester). Resultat:
```
tests/test_rokror_stos150_282.py::test_1_510_style_visar_raden_och_doljer_redigering_och_skickar_150 PASSED [ 11%]
tests/test_rokror_stos150_282.py::test_2_justera_oppnar_faltet_med_150_och_andrat_varde_skickas PASSED [ 22%]
tests/test_rokror_stos150_282.py::test_3_jotul_f305b_doljer_raden_och_faltet_i_kundflodet PASSED [ 33%]
tests/test_rokror_stos150_282.py::test_4_i51_utan_registervarde_visar_tomt_falt PASSED [ 44%]
tests/test_rokror_stos150_282.py::test_5_manuellt_lage_oforandrat PASSED [ 55%]
tests/test_rokror_stos150_282.py::test_6_montorsflodet_visar_samma_rad PASSED [ 66%]
tests/test_rokror_stos150_282.py::test_api_endast_ytterdiameter_flaggan_speglas PASSED [ 77%]
tests/test_rokror_stos150_282.py::test_api_utan_flaggan_ger_false PASSED [ 88%]
tests/test_rokror_stos150_282.py::test_riktig_generering_contura_510_i_0162_accepterar_150 PASSED [100%]

=================== 9 passed, 1 warning in 81.69s (0:01:21) ====================
```

Andrade befintliga tester (Tillatna testandringar), redovisade med gammal och ny forvantan:

- `tests/test_rokror_forifyllning_211.py::test_forifyllning_och_justera` rad 148:
  - Gammal: `assert txt == 'R\u00f6kr\u00f6rsdiameter 150 mm (enligt installationsanvisningen)', txt`
  - Ny: `assert txt == 'R\u00f6kr\u00f6rsdiameter 150 mm (anslutningsstos 150 mm utv\u00e4ndigt enligt tillverkaren)', txt`
- `tests/test_stosledtext_219.py::test_510_style_visar_anvisningstext_och_doljer_ledtext` rad 112:
  - Gammal: `assert txt == 'R\u00f6kr\u00f6rsdiameter 150 mm (enligt installationsanvisningen)', txt`
  - Ny: `assert txt == 'R\u00f6kr\u00f6rsdiameter 150 mm (anslutningsstos 150 mm utv\u00e4ndigt enligt tillverkaren)', txt`

Dessa testfall hanterar en produkt med bara utvandigt stosmatt (Contura 510 Style). Redigeringen ar fortfarande dold (`red_dold`-asserten galler) och Justera-flodet oforandrat; bara textstrangen behovdes byta.

Riktig generering `POST /api/generate/eldstad` for Contura 510 Style i 0162 - inkluderat i `test_riktig_generering_contura_510_i_0162_accepterar_150`:
```
- loggraden: 'rokror_diameter_mm fran registret (150)' bekraftar att servern anvander 150.
- HTTP status: 200
```

AVVIKELSE mot spec "rokrorsdiametern 150 mm star i handlingen (visa raden ur PDF-texten)": `startklart/data/byggr/0162.json` har `etjanst_falt` bara med nyckeln atgard/byggnadstyp/fasad_paverkas/tilluftsintag; ingen av dem ar rokror. Kundguidens falt-tabell och etjanst-underlaget bygger pa dessa, sa 150 mm hamnar inte i text-utdraget ur handlingen. Att lagga rokror i 0162.json ligger utanfor tillatna andringar ("Kommunernas krav (data/byggr/*.json) ... oforandrade"). Server-sidan tar emot och validerar 150; frontend och handlingen i ovrigt oforandrade.

Forvantat (spec): PDF-text med "150 mm". Fick: PDF-text saknar den raden (not i 0162:s etjanst-falt).

## UQ - avslut
Status: OK. Nyckelord: granska.

EFTER-bilder genererade (iPhone + dator, KUNDFLODE=1, 0162):
```
-rw-r--r--    1 max  staff   73843 efter_dator_510.png
-rw-r--r--    1 max  staff   76856 efter_dator_jotul.png
-rw-r--r--    1 max  staff   74041 efter_iphone_510.png
-rw-r--r--    1 max  staff   58680 efter_iphone_jotul.png
```
Pa Contura 510 Style syns nu "R\u00f6kr\u00f6rsdiameter 150 mm (anslutningsstos 150 mm utv\u00e4ndigt enligt tillverkaren)" + Justera-knapp i bade iPhone- och dator-vy. Pa Jotul F 305 B (riktigt registervarde, ingen flagga) ar wrap-en fortsatt dold - 273 oforandrat.

Hela sviten mot nystartad standardserver (`bash scripts/k.sh bash scripts/server.sh start` utan KUNDFLODE):
```
2666 passed, 5 skipped, 57 warnings in 1931.25s (0:32:11)
```

Serverstopp:
```
stoppad
```

Commit och push:
```
[main 5cf1443] feat(session282): forifyll 150 mm for 48 Contura med klartext + Justera
 7 files changed, 436 insertions(+), 21 deletions(-)
 create mode 100644 tests/test_rokror_stos150_282.py
To https://github.com/MaxWallin/StartKlart.git
   a9f5b4a..5cf1443  main -> main
```

Spegling:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Granskning (`scripts/granska.py --session 282 --bas a9f5b4a`):
```
SKREV /Users/max/StartKlart/output/granskning/282.md
```

Fallna kommandon (ur `output/granskning/282.md`):
```
2026-10-26T06:29:40Z  exit=2  grep -rn flaggor scripts/skorda_anvisningar.py scripts/importera_anvisningar.py (filer finns inte - felaktig path, information fanns dar jag letade istallet).
2026-10-26T06:31:04Z  exit=1  python3 -c SELECT ... PythonFinalizationError vid cleanup (resultat skrevs ut korrekt dessforinnan - SELECT lyckades).
2026-10-26T06:36:21Z  exit=2  grep rokror data/byggr/0162.json (fel katalog - ratt path ar startklart/data/byggr).
2026-10-26T06:36:24Z  exit=1  ls data/byggr/ (samma fel katalog).
2026-10-26T06:47:26Z  exit=1  pytest ... 11 failed - 2 textforvantan i 211/219 + 9 c3-tester (sistnamnda pga server stod med KUNDFLODE=1; fixades med server-restart utan KUNDFLODE).
2026-10-26T06:50:23Z  exit=1  pytest subset: 2 failed (211+219) - fixades genom tillatna textuppdateringar.
2026-10-26T06:54:01Z  exit=1  Playwright screenshot som timade pa goto - fixades genom args=['--no-proxy-server'].
2026-10-26T06:54:51Z  exit=0  (var ingen fel - borttagning av wait $PID som gav tomt).
2026-10-26T07:30:03Z  exit=0  (venteskript utan effekt - bevakare-timeout).
2026-10-26T07:40:08Z  exit=1  pgrep efter pytest - inget fel, bara 0 traffar nar pytest redan klart.
2026-10-26T07:40:18Z  exit=0  (bakgrundstask som avslutades normalt).
```

Alla fallna kommandon ar diagnostiska forsok eller tomrymder i waiter-loopar - inga paverkade kod eller tester. Produktkoden testades och den nystartade standard-sviten slutade med 0 fel.

VPS: ej kontrollerad.

HEAD lokalt: `5cf144360a92b58cb27a2f0e804fe1959c81994e`
origin/main: `5cf144360a92b58cb27a2f0e804fe1959c81994e`

## Förslag

- Lagga till `rokror`-nyckel i `startklart/data/byggr/0162.json:etjanst_falt` sa att forifyllt 150 mm hamnar i e-tjanst-underlaget/kundguiden. Nytta: handlingarna visar da vad kunden fyller i; risk: andringar i data/byggr kraver separat spec och Max OK (foll utanfor sessionens tillatna andringar).
- Lagga ett staende frontend-test som verifierar `rokror_endast_ytterdiameter`-flaggan speglas till DOM for alla 48 Contura. Nytta: upptacker om admin-godkannande maskar flaggan; risk: pass-liknande JSON-test kraver DB-fixtur som fryser 48 rader.
- Overvag att dolja Justera-knappen i KUNDFLODE=1 om stod for andrat varde inte onskas i kundflodet (idag ar bada flodena identiska enligt spec). Nytta: enklare kundflod; risk: forandring av UX kraver Max OK.
