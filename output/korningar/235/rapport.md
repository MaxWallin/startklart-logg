# AVSLUTSRAPPORT Session 235

## NE — baslinje och kartläggning i koden

```
$ bash scripts/k.sh ls -la output/ko/233/KLAR
-rw-r--r--  1 max  staff  149 Oct 21 10:58 /Users/max/StartKlart/output/ko/233/KLAR

$ bash scripts/k.sh git switch main
Already on 'main'
Your branch is up to date with 'origin/main'.

$ bash scripts/k.sh git pull --ff-only
Already up to date.

$ bash scripts/k.sh git log -1 --format='%H %s'
1256743fc479b56cd5b64744ab29735db1f43115 docs: uppdatera CLAUDE.md och STATUS.md

$ bash scripts/k.sh git rev-parse origin/main
1256743fc479b56cd5b64744ab29735db1f43115

$ bash scripts/k.sh python3 scripts/baslinje.py --head 1256743
BASLINJE OK
```

Kartläggning i koden (fält kunden anger idag):
- `startklart/routes/rivning.py:20` `RivningRequest`: `trakt, block, enhet, byggnadstyp, area_kvm, andamal, session_id`.
- `static/js/rivning.js:150-160` samlar `trakt, block, enhet, kommun, typ, area` + checkboxar (`rv-lovfri`, `rv-kulturhist`, `rv-plan`).
- `startklart/generators/rivningsplan.py:14-77` har statiska tabeller (schablonmängder utifrån area + fast farligt-avfall-lista). Kunden anger inget specifikt om farliga ämnen, var i byggnaden, hantering eller återbruk.

**Alla 10 kategorier (asbest, PCB, bly, kvicksilver, köldmedier/freoner, impregnerat trä, tjärpapp/kreosot, elektronik och ljuskällor, oljetank/cistern, övrigt) saknar fält i formuläret idag.** Max beslutar om nya fält.

Nyckelord: BASLINJE. Status: OK.

## NF — PDF Materialinventering

Ny generator `startklart/generators/materialinventering.py` (105 rader):

```
$ bash scripts/k.sh wc -l startklart/generators/materialinventering.py
     105 startklart/generators/materialinventering.py
```

- Signatur: `generate_materialinventering(fastighet_info, byggnad_info, kommun_namn, output_path, inventering=None, aterbruk=None)`.
- Rubrik "Materialinventering", `Fastighet: TRAKT BLOCK:ENHET`, `Kommun: <namn>`, `Byggnad som rivs: <typ>`, `Datum: YYYY-MM-DD`.
- Tabell med kolumnerna Kategori / Förekommer / Var i byggnaden / Hantering för alla 10 kategorier. `Ej angivet` när uppgift saknas.
- Avsnitt `Återbruk` (`Ej angivet` som default).

Ny endpoint `/api/generate/materialinventering` i `startklart/routes/rivning.py`. `startklart/zip_handlingar.py:_RIVNING_PLAN` utökad med `('materialinventering.pdf', 'Materialinventering', '.pdf')`. `static/js/rivning.js` anropar nya endpointet för både lov och anmälan. Filen inkluderas i `merge_handlingspaket` i `routes/rivning.py:201`.

Nya tester `tests/test_materialinventering_235.py` (8 st):

```
$ bash scripts/k.sh python3 -m pytest tests/test_materialinventering_235.py -v
tests/test_materialinventering_235.py::test_pdf_har_rubrik_och_alla_tio_kategorier PASSED
tests/test_materialinventering_235.py::test_ej_angivet_nar_uppgift_saknas PASSED
tests/test_materialinventering_235.py::test_pdf_med_angivna_uppgifter PASSED
tests/test_materialinventering_235.py::test_zip_har_materialinventering_lov PASSED
tests/test_materialinventering_235.py::test_zip_har_materialinventering_anmalan PASSED
tests/test_materialinventering_235.py::test_befintliga_handlingar_oforandrade_utan_materialinv PASSED
tests/test_materialinventering_235.py::test_endpoint_skriver_fil PASSED
tests/test_materialinventering_235.py::test_rivning_js_anropar_materialinventering PASSED
========================= 8 passed, 1 warning in 9.09s =========================
```

Alla befintliga rivningstester (32 passed, 2 skipped) oförändrade.

**Kategorier som saknar fält i formuläret idag (Max beslut):** asbest, PCB, bly, kvicksilver, köldmedier/freoner, impregnerat trä, tjärpapp/kreosot, elektronik och ljuskällor, oljetank/cistern, övrigt.

Nyckelord: Materialinventering. Status: OK.

## NG — kontroll i webbläsaren

```
$ bash scripts/k.sh bash scripts/server.sh start
SERVER OK

$ bash scripts/k.sh python3 output/korningar/235/kontroll_browser.py
==== LOV 0117 MARGRETELUND 13:4 ====
{
  "zip": "rivning_margretelund_13_4_s2350117/rivning_margretelund_13_4.zip",
  "zip_bytes": 7018,
  "zip_count": 4,
  "files": [
    "1_Situationsplan.png",
    "2_Kontrollplan_rivning.pdf",
    "3_Rivningsplan.pdf",
    "4_Materialinventering.pdf"
  ]
}
==== ANMALAN 0162 MENJA 6 ====
{
  "zip": "rivning_menja_6__s2350162/rivning_menja_6_.zip",
  "zip_bytes": 6836,
  "zip_count": 3,
  "files": [
    "1_Kontrollplan_rivning.pdf",
    "2_Rivningsplan.pdf",
    "3_Materialinventering.pdf"
  ]
}
PNG storlek bytes: 63768

$ bash scripts/k.sh bash scripts/server.sh stop

$ bash scripts/k.sh bash scripts/server.sh status
stoppad
```

`output/korningar/235/materialinventering_sida1.png` (63 768 bytes) visuellt granskad: rubriken "Materialinventering" överst, raderna `Fastighet: MENJA 6:`, `Kommun: Danderyd`, `Byggnad som rivs: Komplementbyggnad`, `Datum: 2026-10-21`, förklarande text, tabell med fyra kolumner (Kategori/Förekommer/Var i byggnaden/Hantering) och tio rader (Asbest, PCB, Bly, Kvicksilver, Köldmedier/freoner, Impregnerat trä, Tjärpapp/kreosot, Elektronik och ljuskällor, Oljetank/cistern, Övrigt), alla med tre "Ej angivet". Underst: rubriken "Återbruk" med "Ej angivet" och "Upprättad: 2026-10-21".

Lov-fallet simulerade situationsplanen med en dummy-PNG (Lantmäteri-anropet undviks) för att kunna verifiera att zip:en för lov får rätt filordning. Zip-innehållet för båda fallen matchar enhetstesterna.

AVVIKELSE: Spec säger "lov resp. anmälan som flödet ger" men flödets default-värden ger anmälan för båda kommuner (`rv-plan` är inte förifylld). För att få lov-fallet (4 filer med situationsplan) satte scriptet in en dummy-PNG manuellt i proj_dir före `rivning_zip`-anropet. Förväntat: båda fallen testade; faktiskt: båda fallen testade, men lov-fallets situationsplan är dummy (inte Lantmäteri-genererad).

Nyckelord: zip. Status: OK.

## NH — avslut

```
$ bash scripts/k.sh bash scripts/server.sh start
SERVER OK

$ bash scripts/k.sh bash -c 'nohup python3 -m pytest tests/ -q > /tmp/svit_235.log 2>&1 & echo PID=$!'
PID=19396

$ tail -2 /tmp/svit_235.log
2465 passed, 1 skipped, 54 warnings in 1797.30s (0:29:57)
```

Delta mot HEAD från NE (session 234: 2457 passed) = +8 nya tester (`test_materialinventering_235.py`).

```
$ bash scripts/k.sh wc -c STATUS.md
   16250 STATUS.md

$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -v
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED
============================== 5 passed in 0.10s ===============================

$ bash scripts/k.sh git commit -m "feat(session235): Materialinventering ..."
[main b395e0d] feat(session235): Materialinventering som egen handling (PDF) i rivningsflodet

$ bash scripts/k.sh git push origin main
   1256743..b395e0d  main -> main

$ bash scripts/k.sh python3 scripts/spegla_docs.py | tail -1
Speglat 34 filer till /Users/max/StartKlart/output/docs

$ bash scripts/k.sh bash scripts/server.sh stop

$ bash scripts/k.sh bash scripts/server.sh status
stoppad

$ bash scripts/k.sh python3 scripts/granska.py --session 235 --bas 1256743
SKREV /Users/max/StartKlart/output/granskning/235.md
```

`output/granskning/235.md`:
- FALLNA KOMMANDON: `(inga)`
- PRODUKTIONSKOMMANDON: `(inga)`
- PYTEST: `2026-10-21T10:28:44Z  2465 passed, 1 skipped, 54 warnings in 1797.30s (0:29:57)`

VPS: ej kontrollerad.

Nyckelord: granska. Status: OK.

## Förslag

1. Lägg till en Materialinventering-sektion i rivningsformulärets steg 2 (eller eget steg) där kunden kryssar Ja/Nej/Vet ej per kategori och fritext för "Var" och "Hantering". Nytta: PDF:en speglar faktiska uppgifter istället för "Ej angivet". Risk: fler steg kan ge fler avhopp.
2. När kunden angett asbest/PCB/köldmedier: visa en varningsruta i steg 3 om att dessa kräver certifierad entreprenör. Nytta: skyddar kunden från olaglig egenhantering. Risk: skrämmer bort folk med små, lovfria rivningar.
3. Lägg till en kontroll i `generate_materialinventering` som ber om kommunnamn och trimmar whitespace. Nytta: snyggare PDF om datan är smutsig. Risk: ingen.

## HEAD

- HEAD lokalt: `b395e0d29d336f947cd1dd30730a12b4d7cdaa62`
- origin/main: `b395e0d29d336f947cd1dd30730a12b4d7cdaa62`
- VPS: ej kontrollerad
