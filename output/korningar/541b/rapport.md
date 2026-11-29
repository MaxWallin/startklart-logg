# Rapport session 541b — Kundmejlet: rattning av text + riktig flodesbild

Spec: `output/spec/541b_mejl_kund_ratt.md` (3308 B, kontrollerad).

HEAD vid start lokalt = origin/main = `3d2458b92bd8be691ab879f995dc6b67fdcd80bd`.

## AFT — mejltext (nyckelord: Skickat via StartKlart)

Status: OK.

Ny bool `kundlage` pa `bygg_mejl(...)` i `startklart/mejl/byggare.py`. Nar `kundlage=True`:
- Signatur: `Skickat via StartKlart.` (ingen `pa uppdrag av`).
- Saknade-rader: `<fil>: saknas \u2014 kontakta den som skickade handlingarna` (ingen `kontakta din montor`).

`kund_skicka` i `startklart/routes/mejl.py` skickar `kundlage=True` och `montor_namn=''`. FRAGOR? visar da `StartKlart` en gang + `info@startklart.ai`. Integritetsraden kvar oforandrat. Montorflodet oforandrat (firma + montor_namn i bygg_mejl utan `kundlage`).

Nytt test i `tests/test_mejl_kund_541.py` (6 nya testfunktioner):
- `test_kundmejl_ingen_startklart_dubblering`
- `test_kundmejl_ingen_pa_uppdrag_av`
- `test_kundmejl_integritetsrad_kvar`
- `test_kundmejl_saknas_hanvisar_inte_till_montor`
- `test_montorflodets_mejl_oforandrat`
- `test_skriv_mejl_fil_541b` (skriver `output/e2e_541b/mejl.txt`)

```
$ bash scripts/k.sh python3 -m pytest tests/test_mejl_kund_541.py --tb=short -q
19 passed, 1 warning in 3.94s
```

Berorda befintliga mejltester + cacheversion (fran 541-rapporten):

```
$ bash scripts/k.sh python3 -m pytest tests/test_mejl_d1.py tests/test_mejl_d2.py \
    tests/test_mejl_d3.py tests/test_mejl_d4.py tests/test_mejl_d5.py tests/test_mejl_g4.py \
    tests/test_mejl_h4.py tests/test_mejl_h5.py tests/test_mejl_h8.py tests/test_mejl_j3.py \
    tests/test_mejl_l6.py tests/test_mejl_ui.py tests/test_mejl_v2v3.py tests/test_mejl_facit.py \
    tests/test_mejl_text_plain.py tests/test_observera_vs_mejl.py tests/test_mejl_vs_guide_x2.py \
    tests/test_zip_i_guide_och_mejl.py tests/test_cacheversion_519.py --tb=short
271 passed, 11 skipped, 1 warning in 10.16s
```

Jamforelse med 541-rapporten: samma siffra (271 passed, 11 skipped). 0 failed, inga nya skipped.

Ny `output/e2e_541b/mejl.txt` (mock, fasadritning saknad) ordagrant:

```
From: StartKlart <handlingar@startklart.ai>
To: kund@example.se
Reply-To: info@startklart.ai
Subject: Handlingar for anmalan \u2014 LAHALL 12:9
Bilagor: 3 st
  - kundguide.pdf (86 bytes)
  - 1_Situationsplan.pdf (86 bytes)
  - 2_Planritning.pdf (86 bytes)

--- Text (plain) ---
Hej, har kommer handlingarna.

Oppna kundguide.pdf forst och folj stegen dar.

Oppna e-tjansten: https://service.taby.se/TAB-BYGG-PBL

BILAGOR
1_Situationsplan.pdf: laddas upp i faltet Situationsplan
2_Planritning.pdf: laddas upp i faltet Planritning
Fasadritning: saknas \u2014 kontakta den som skickade handlingarna
Ovriga filtyper: saknas \u2014 kontakta den som skickade handlingarna
kundguide.pdf: steg-for-steg-guiden, laddas inte upp

FRAGOR?
StartKlart
info@startklart.ai

Skickat via StartKlart.
Sa hanterar vi dina uppgifter: https://startklart.ai/integritet
```

(originalbyte: UTF-8 med a/a/o. Visas har med ASCII-translitterering.)

Jamfort med 541-versionen: raden `StartKlart, StartKlart` ar nu `StartKlart`; `Skickat av StartKlart pa uppdrag av StartKlart.` ar nu `Skickat via StartKlart.`; `saknas, kontakta din montor` ar nu `saknas \u2014 kontakta den som skickade handlingarna`.

## AFU — riktig flodesbild (nyckelord: steg 5)

Status: OK.

Server startad lokalt:

```
$ bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1 MEJL_TRANSPORT=mock
SERVER OK

$ bash scripts/k.sh curl -s http://localhost:8000/api/mejl/status
{"aktiv":false,"meddelande_mall":"...","kundflode":true}
```

Tva nya tester i `tests/test_mejl_kund_541_playwright.py`:
- `test_iphone_steg5_via_riktigt_flode` (390x844): driver flodet via riktiga knappar — kommun Taby (preset), trakt `LAH\u00c4LL`, nummer `12:9`, klick `#eld-btn-sok`, val av byggnad ur `eldData.byggnader`, `#eld-steg1-nasta`, varumarke + modell ur registret, rokkanal `befintlig`, montor-firma `StartKlart`, barande `betongplatta`, forbranningsluft `rumsluft`, rokror 150 mm, placering i polygonens centrum, `#eld-btn-gen`, fasadsteget med vagghojd 2,5 m / lutning 27\u00b0 / befintlig skorsten 1,5 m, `#eld-btn-fasad-next`, vantar `#eldp4.active`. Sedan `#eld-kund-btn`, ifyller formular, klickar `#eld-kf-skicka` (verkligt `POST /api/mejl/kund/skicka` mot mock-transport), vantar `#eld-kf-kvitto`.
- `test_dator_steg5_via_riktigt_flode` (1440x900): samma flode.

```
$ bash scripts/k.sh python3 -m pytest tests/test_mejl_kund_541_playwright.py --tb=short -q
6 passed in 99.71s (0:01:39)
```

Bilder (`output/e2e_541b/`):

```
$ bash scripts/k.sh ls -la output/e2e_541b/
-rw-r--r--  dator_steg5.png        (1440x900, full_page=True)
-rw-r--r--  iphone_formular.png    (390x844)
-rw-r--r--  iphone_kvitto.png      (390x844)
-rw-r--r--  iphone_steg5.png       (390x844, full_page=True)
-rw-r--r--  mejl.txt
```

Beskrivning av bilderna:
- `iphone_steg5.png`: Overst visas stegraden `1 Fastighet` (gron/done) \u2014 `2 Uppgifter` (gron/done) \u2014 `3 Planritning` (gron/done) \u2014 `4 Fasad` (gron/done) \u2014 `5 Handlingar` (bla/active). Under den `Anmalan kravs`-info + badge `5 handlingar klara` + orange rad `Om eldstaden vager mer an 400 kg maste du bifoga en konstruktionshandling...`. Darunder kortet GENERERADE HANDLINGAR med raderna Situationsplan, Planritning (Skala 1:100), Fasadritning, Prestandadeklaration eldstad (Contura i10 \u00b7 EN 13229 \u00b7 2013-06-14), Kontrollplan (Forslag till kontrollplan), Kundguide (Steg for steg for dig), alla med gron bock + PDF-knapp. Underst de tva knapparna `Ladda ner allt (zip) \u2193` (vit med bla text) och `Skicka handlingarna till kunden` (primar bla).
- `iphone_formular.png`: Samma handlingslista; under den har zip-lanken visas formularet med etiketten `KUNDENS E-POST *` (ifyllt `kund@example.se`, bla ram) + `MEDDELANDE (VALFRITT)` (ifyllt `Hej! Har kommer handlingarna till din anmalan.`).
- `iphone_kvitto.png`: Handlingslistan kvar; under zip-lanken ett gront kvitto med texten `Skickat till kund@example.se` + underrubrik `Zip-filen kan fortfarande laddas ned.`; formular dolt. Underst `Tillbaka` + `Ny ansokan`.
- `dator_steg5.png`: Samma vy men 1440x900 med stegraden hela vagen horisontellt (prickarna 1-4 gron/done och 5 bla/active); handlingslistan tar hela mittkolumnen, zip- och kund-knappen ligger bredvid varandra i 'Generated handlingar'-kortet.

Kvittotext ur testet (`text_content`): `Skickat till ***@example.se\nZip-filen kan fortfarande laddas ned.` (maskad e-post ur mocksvaret).

STATUS.md uppdaterad:

```
$ bash scripts/k.sh wc -c STATUS.md
19438 STATUS.md

$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py --tb=short
5 passed in 0.13s
```

Ny rad under Session 541: `- 541b: kundmejlets text + riktig flodesbild (`kundlage` i byggare.py; Playwright-test till steg 5 via Lahall 12:9 Taby).`. Senast uppdaterad-datumet oforandrat (`2026-11-15`).

Commit + push:

```
$ bash scripts/k.sh git commit -m "541b: ratta kundmejlets text + verifiera via riktigt flode"
[main 2580de5] 541b: ratta kundmejlets text + verifiera via riktigt flode
 5 files changed, 498 insertions(+), 35 deletions(-)

$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   3d2458b..2580de5  main -> main
```

## AFV — avslut (nyckelord: granska)

Status: OK.

```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

```
$ bash scripts/k.sh bash scripts/server.sh stop
(ingen utdata)
```

```
$ bash scripts/k.sh python3 scripts/granska.py --session 541b --bas 3d2458b92bd8be691ab879f995dc6b67fdcd80bd
SKREV /Users/max/StartKlart/output/granskning/541b.md
```

granska

## Forslag

- Hardkodade `_OUTPUT_DIR` i `routes/mejl.py` (`os.path.join(..., '..', '..', 'output')`) pekar pa `/Users/max/StartKlart/output/` medan `config.OUTPUT_DIR` pekar pa `/Users/max/StartKlart/startklart/output/`. 541b lade till en fallback-lookup `_kund_hitta_run_dir` som provar bada; samma skillnad kan slå i `/api/mejl/forhandsvisa`, `/api/mejl/skicka` och `_KUND_LANK_DIR`. Overvag att byta ut `_OUTPUT_DIR` mot `from ..config import OUTPUT_DIR` i hela filen for att undanroja framtida 404 om MEJL_AKTIV satts pa igen eller om kundlanken prvas skarpt.
- Playwright-testet satter in vagghojd 2,5 m + lutning 27 grader via `evaluate` for att komma forbi fasadstegets validering. Pa en riktig iPhone skulle anvandaren mata via range-reglagen. Overvag att driva reglagen via `p.locator('#eld-vagghojd-slider').fill('2.5')` el.dyl. om det blir aktuellt att gora bildserien till ett demomaterial.
- Rate-limit `_KUND_TIDER` ar fortfarande in-memory (varning fran 541 kvarstar).
- Pre-piloten bor en testprenumerant pa `info@startklart.ai` fa ett riktigt mejl (MEJL_TRANSPORT=rest) \u2014 bara efter Maxs godkannande och bara en gang \u2014 for att verifiera att den nya texten renderas ratt i vanliga mejlklienter (Gmail, iOS Mail).

## HEAD

```
HEAD lokalt:    2580de5159ff8b9bdfc9a1c516d72f24de3adbf9
HEAD origin/main: 2580de5159ff8b9bdfc9a1c516d72f24de3adbf9
VPS: ej kontrollerad.
```
