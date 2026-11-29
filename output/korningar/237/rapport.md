# AVSLUTSRAPPORT Session 237 — Rivningsflödet: nytt steg Material i byggnaden

## NM — baslinje

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/237_rivning_materialsteg.md
    4850 /Users/max/StartKlart/output/spec/237_rivning_materialsteg.md

$ bash scripts/k.sh ls -la /Users/max/StartKlart/output/ko/236/KLAR
-rw-r--r--  1 max  staff  149 Oct 21 14:37 /Users/max/StartKlart/output/ko/236/KLAR

$ bash scripts/k.sh git switch main && bash scripts/k.sh git pull --ff-only
Already on 'main'
Already up to date.

$ bash scripts/k.sh git rev-parse HEAD && bash scripts/k.sh git rev-parse origin/main
8e5c7cdd478a110f9dadc03988010ad00f8520e0
8e5c7cdd478a110f9dadc03988010ad00f8520e0

$ bash scripts/k.sh python3 scripts/baslinje.py --head 8e5c7cdd478a110f9dadc03988010ad00f8520e0
BASLINJE OK
```

Kartläggning: Eldstadsflödets stegmall och validering ligger i `static/js/wizard.js:wizStep` (1..5-loop) och `static/js/eldstad.js:eldGenerate` (visar `eld-err` / `eld-fasad-err`). Rivningens stegmall är den egna `wizStep` (1..5). Formateringsfunktionen är `startklart/utils/beteckning.py:full_beteckning(trakt, block, enhet, kommunnamn='')` som eldstadsflödets handlingar använder (`routes/eldstad.py:717`). Rivningens tre handlingar använde direkt `'%s %s:%s' % (trakt, block, enhet)` (materialinventering.py:72, rivningsplan.py:121, kontrollplan_rivning.py:117, routes/rivning.py:229) → `MENJA 6:` när enhet saknas. Nyckelord: BASLINJE. Status: OK.

## NN — steget och PDF:en

Material-steget ligger som `wpm` i stegmätaren mellan Bedömning (wp3) och Bilder (wp4). Stegmätarens prick visar `4` för Material och `5` för Bilder, `6` för Handlingar; wizard.js behåller 1..5-loopen och synkar wpm/wdm/wlm/wlinem via `_rvSynkaMatSteg`. `btn-rv-next` i wp3 anropar `rvStartMaterial()` som sätter wpm aktiv + kör `rvMaterialInit`. Material-stegets 10 rader (Asbest, PCB, Bly, Kvicksilver, Köldmedier/freoner, Impregnerat trä, Tjärpapp/kreosot, Elektronik och ljuskällor, Oljetank/cistern, Övrigt) renderas i `rv-mat-list` med radio Ja/Nej/Vet ej; vid Ja öppnas 'Var i byggnaden' (obligatoriskt) + 'Hantering' med default 'Lämnas till godkänd mottagare'. Återbruk är valfri fritext. `rvMaterialNext()` validerar och går till wp4; felmeddelande visas i `rv-mat-err` (samma mönster som eldstadens `eld-err`).

Backend: `RivningRequest` tar `kommun_kod`; `MaterialinvRequest` tar `inventering: Dict[str, Dict]` + `aterbruk`. `_validera_inventering` kastar `HTTPException(422, ...)` när svaret saknas eller när Ja saknar plats. `generate_materialinventering` renderar Ja/Nej/`Vet ej — kontrolleras före rivningsstart` + plats + hantering per rad. Alla rivningshandlingar formateras med `full_beteckning(trakt, block, enhet, kommunnamn)` — materialinventering.py, rivningsplan.py, kontrollplan_rivning.py och situationsplan_rivning-routen får kommunnamnet via `KOMMUNNAMN[kommun_kod]`. `full_beteckning` fick stöd för tom enhet (`en in ('0', '')` ger `b = bl`) så `MENJA 6` renderas utan avslutande kolon.

Nya tester `tests/test_rivning_materialsteg_237.py` (12 st, 2 Playwright):

```
$ bash scripts/k.sh python3 -m pytest tests/test_rivning_materialsteg_237.py -v
tests/test_rivning_materialsteg_237.py::test_422_utan_svar_for_kategori PASSED
tests/test_rivning_materialsteg_237.py::test_422_nar_ja_saknar_plats PASSED
tests/test_rivning_materialsteg_237.py::test_pdf_visar_ja_nej_vet_ej_och_plats PASSED
tests/test_rivning_materialsteg_237.py::test_vet_ej_text_i_pdf PASSED
tests/test_rivning_materialsteg_237.py::test_hantering_forifylld_i_rivning_js PASSED
tests/test_rivning_materialsteg_237.py::test_formatering_utan_avslutande_kolon_i_materialinventering PASSED
tests/test_rivning_materialsteg_237.py::test_formatering_utan_avslutande_kolon_i_rivningsplan PASSED
tests/test_rivning_materialsteg_237.py::test_formatering_utan_avslutande_kolon_i_kontrollplan_rivning PASSED
tests/test_rivning_materialsteg_237.py::test_rivning_js_har_materialsteg_och_validering PASSED
tests/test_rivning_materialsteg_237.py::test_html_har_wpm_material_mellan_wp3_och_wp4 PASSED
tests/test_rivning_materialsteg_237.py::test_playwright_materialsteg_desktop SKIPPED
tests/test_rivning_materialsteg_237.py::test_playwright_materialsteg_mobil SKIPPED
```

Rivningsplanens farligt-avfall-del: inte ändrad i denna session. Spec säger "ändra inte innehållet i den här sessionen". Framtida utbyggnad kan läsa `inventering`-objektet och ersätta/komplettera schablonlistan i `rivningsplan.py:_material_rows` med de kategorier kunden markerat Ja på (med plats + hantering i stället för schablontext).

Nyckelord: Material i byggnaden. Status: OK.

## NO — kontroll i webbläsaren

```
$ bash scripts/k.sh bash scripts/server.sh start
SERVER OK

$ bash scripts/k.sh python3 output/korningar/237/kontroll_browser.py
Desktop: /Users/max/StartKlart/output/korningar/237/material_desktop.png
Mobil: /Users/max/StartKlart/output/korningar/237/material_mobil.png

$ bash scripts/k.sh python3 output/korningar/237/pdf_png.py
POST status: 200 file: rivning_menja_6__s237mi/materialinventering.pdf
ZIP status: 200 zip: rivning_menja_6__s237mi/rivning_menja_6_.zip count: 3
files:
 - 1_Kontrollplan_rivning.pdf
 - 2_Rivningsplan.pdf
 - 3_Materialinventering.pdf
PNG: /Users/max/StartKlart/output/korningar/237/materialinventering_sida1.png 68077 bytes

$ bash scripts/k.sh bash scripts/server.sh stop
```

`material_desktop.png` (1280x900, 115 063 bytes): stegmätaren visar sex prickar med dot 4 (Material) aktiv (grön). Section-rubriken "Material i byggnaden" följs av 10 kategorikort i en kolumn: Asbest har Ja markerad + "Eternitplattor på fasad" + "Lämnas till godkänd mottagare"; Bly har Vet ej markerad; PCB/Kvicksilver/Köldmedier/freoner/Impregnerat trä/Tjärpapp/kreosot/Elektronik och ljuskällor/Oljetank/cistern/Övrigt har alla Nej. Återbruk-fältet innehåller "Takpannor säljs". Knapparna: Tillbaka + Nästa.

`material_mobil.png` (390x844, 99 851 bytes): samma vy i mobil-viewport; raderna staplas i full bredd, Ja/Nej/Vet ej är läsliga, Asbest-radens fält är synliga under valet.

`materialinventering_sida1.png` (68 077 bytes): rubriken "Materialinventering" överst, raderna `Fastighet: Danderyd Menja 6` (ingen avslutande kolon — spec-rättningen genomförd), `Kommun: Danderyd`, `Byggnad som rivs: Komplementbyggnad`, `Datum: 2026-10-21`, förklarande text. Tabellen med fyra kolumner (Kategori / Förekommer / Var i byggnaden / Hantering) och 10 rader: Asbest Ja / Eternitplattor på fasad / Lämnas till godkänd mottagare; PCB Nej / – / –; Bly `Vet ej — kontrolleras före rivningsstart` / – / –; övriga Nej / – / –. Underst: "Återbruk" med "Takpannor säljs" och "Upprättad: 2026-10-21".

Zip-innehåll (anmälan 0162): 3 filer, `['1_Kontrollplan_rivning.pdf', '2_Rivningsplan.pdf', '3_Materialinventering.pdf']` — samma ordning som session 235.

Nyckelord: skärmbild. Status: OK.

## NP — avslut

```
$ bash scripts/k.sh bash scripts/server.sh start
SERVER OK

$ bash scripts/k.sh bash -c 'nohup python3 -m pytest tests/ -q > /tmp/svit_237b.log 2>&1 & echo PID=$!'
PID=37782

$ bash scripts/k.sh tail -3 /tmp/svit_237b.log
2483 passed, 1 skipped, 54 warnings in 2026.64s (0:33:46)
```

Delta mot HEAD från NM (session 236: 2471 passed): +12 nya tester (`test_rivning_materialsteg_237.py`). 0 fel.

```
$ bash scripts/k.sh wc -c STATUS.md
   19586 STATUS.md

$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -v
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED
============================== 5 passed in 0.10s ===============================

$ bash scripts/k.sh git commit -m "feat(session237): nytt steg Material i byggnaden ..."
[main 109c826] feat(session237): nytt steg Material i byggnaden fyller Materialinventeringen i rivningsflodet
 11 files changed, 461 insertions(+), 40 deletions(-)

$ bash scripts/k.sh git push origin main
   8e5c7cd..109c826  main -> main

$ bash scripts/k.sh python3 scripts/spegla_docs.py | tail -1
Speglat 34 filer till /Users/max/StartKlart/output/docs

$ bash scripts/k.sh bash scripts/server.sh stop
$ bash scripts/k.sh bash scripts/server.sh status
stoppad

$ bash scripts/k.sh python3 scripts/granska.py --session 237 --bas 8e5c7cdd478a110f9dadc03988010ad00f8520e0
SKREV /Users/max/StartKlart/output/granskning/237.md
```

**Fallna kommandon ur `output/granskning/237.md`:**

- 2026-10-21T12:38:40Z `python3 scripts/baslinje.py` (saknade `--head`, kördes om direkt med rätt flagga)
- 2026-10-21T12:47:02Z `pytest tests/test_rivning_materialsteg_237.py tests/test_materialinventering_235.py tests/test_beteckning_format.py -v` (de nya `test_formatering_utan_avslutande_kolon_i_*`-testerna föll först för att `full_beteckning('MENJA', '6', '')` fortfarande gav `6:`; samma körning passerade efter att `en in ('0', '')` lades till i `full_beteckning`)
- 2026-10-21T12:49:03Z `pytest tests/test_rivning_fasad_foto.py tests/test_rivning_karta_236.py tests/test_rivning_zip_229.py tests/test_rivning_nedladdning_229.py tests/test_rivning_fotosteg_230.py -v` (session 230:s tre strukturtester föll när Material-steget inledningsvis la sig som wp5; omplacering till wpm mellan wp3 och wp4 löste det)
- 2026-10-21T13:31:31Z `ps -p 34617 -o pid,etime` (pytest-processen avslutad precis innan `ps` kördes — signalen att sviten är klar)
- 2026-10-21T13:36:41Z `pytest tests/test_rivning_fotosteg_230.py tests/test_rivning_materialsteg_237.py ...` (`test_doGenerate_vizar_wp5` föll för att `rvMaterialNext` låg mellan `function doGenerate` och `function _rvHamtaZip` och innehöll `wizStep(4)`; funktionen flyttades sist i filen efter `_rvHamtaZip`)
- 2026-10-21T14:11:46Z `ps -p 37782 -o pid,etime` (slutförd svit, pytest-processen hunnit avsluta)

VPS: ej kontrollerad.

Nyckelord: granska. Status: OK.

## HEAD lokalt / origin/main / VPS

```
HEAD lokalt : 109c82682b49fd65705900a7d5be78a92bf6668d
origin/main : 109c82682b49fd65705900a7d5be78a92bf6668d
VPS         : ej kontrollerad
```

## Förslag

1. **Rivningsplanens farligt-avfall-del läser kundens inventering** (M, Claude): byt `startklart/generators/rivningsplan.py:_material_rows` så att kategorier kunden angett Ja på kompletterar/ersätter schablonerna, och Vet ej lägger till en "verifieras på plats"-rad. Nytta: planen speglar faktiska uppgifter, inte bara schabloner. Risk: schabloner för okända kategorier är fortfarande informativa.
2. **Validering av Återbruk-fältet mot farliga ämnen** (S, Max avgör): varna i UI om kunden skriver "återbrukas" på material som markerats Ja (asbest/PCB/bly). Nytta: skyddar kunden från olaglig återförsäljning. Risk: falsklarm vid tyst Ja + återbruk av annat material.
3. **Zip-ordning + numreringen återspeglar legal_type** (S, Claude): Materialinventering är nu alltid sist. För lov (kulturhist/inom) är det `4_Materialinventering.pdf`, för anmälan `3_Materialinventering.pdf`. En sammanfattning per flöde i `zip_handlingar.py`-rubriken underlättar granskning. Nytta: bättre dokumentationsstruktur. Risk: ändrar filnamn kunden sett tidigare.
