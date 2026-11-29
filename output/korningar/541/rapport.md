# Rapport session 541 — Kundflodet: skicka handlingarna till kunden

Spec: `output/spec/541_mejl_kund.md` (5092 B, kontrollerad).

HEAD vid start lokalt = origin/main = `3bcad0e782d7117738940fad1e428995868056f1`.

## AFP — kartlaggning (nyckelord: KUNDFLODE)

Status: OK.

KUNDFLODE-spar:

```
startklart/config/__init__.py:74  KUNDFLODE = os.environ.get('KUNDFLODE','0')=='1'
startklart/routes/mejl.py:52      /api/mejl/status => {'aktiv':false,'kundflode':true}
startklart/routes/mejl.py:89      /api/mejl/forhandsvisa  -> 404 i KUNDFLODE
startklart/routes/mejl.py:173     /api/mejl/skicka        -> 404 i KUNDFLODE
static/js/eldstad.js:3192         eldMejlInit -> doljer #eld-mejl-sec
```

Krav fran existerande `/api/mejl/skicka`: `run_id, kommun_kod, kund_namn, kund_epost, montor_firma, montor_epost, bekraftat, villkor_version, meddelande` (samt `bekraftat_saknas`, `montor_namn`, `montor_telefon`). Kundflodet saknar inloggning/BankID/montor-falt -> i AFQ byggs enklaste vagen (avsandare `StartKlart`, Reply-To `info@startklart.ai`, rate-limit in-memory, ingen Neon-logg).

Mejltextbyggare: `startklart/mejl/byggare.py:bygg_mejl` (plain + HTML). Standardmall `MEDDELANDE_MALL`: "Hej {fornamn}, Har kommer underlaget till din anmalan om eldstad tillsammans med en steg-for-steg-guide. Du lamnar in anmalan sjalv i {kommunnamn} kommuns e-tjanst med BankID. Det tar ungefar 10-15 minuter. Hor av dig om du undrar over nagot. {montor}, {firma}".

Storleksgrans: `MEJL_MAX_BYTES=4800000` (`config/__init__.py:76`); over -> `leveranssatt='lank'`. `MEJL_LANK_DAGAR=30`. Giltighetstid 30 dagar, ingen gallring utover utgang.

Env-namn (inga varden): `MEJL_FRAN` (default `handlingar@startklart.ai`), `MEJL_TRANSPORT` (default `rest`), `CF_EMAIL_TOKEN`, `CF_ACCOUNT_ID`. Nytt tillagd: `MEJL_KUND_MAX_PER_TIMME` (default 5), `MEJL_MOCK_DIR`.

Befintliga mejl-tester (18 filer):

```
test_mejl_d1, d2, d3, d4, d5, g4, h4, h5, h8, j3, l6, ui,
v2v3, facit, text_plain, observera_vs_mejl, mejl_vs_guide_x2,
zip_i_guide_och_mejl
```

STATUS.md Kanda rester bekraftar: "Nedladdningslänken (reservvägen när mejlet blir större än 4,8 MB) är aldrig testad skarpt."

## AFQ — bygg (nyckelord: Skicka handlingarna till kunden)

Status: OK.

Mock-transport (`startklart/mejl/utskick.py`): ny `skicka_mejl_mock(token, kund_msg, kopia_msg=None, timeout=30)` som skriver `.eml` till `MEJL_MOCK_DIR` (default `output/mock_mejl/`) och returnerar samma svarsform som SMTP/REST. `skicka_mejl` valjer mock nar `MEJL_TRANSPORT=='mock'` (annars oforandrat).

Ny route `POST /api/mejl/kund/skicka` (`startklart/routes/mejl.py`):
- Oppnas endast nar `KUNDFLODE=1` (annars 404).
- Body: `{run_id, kund_epost, meddelande?}`.
- Validerar `kund_epost` (format, inga mellanslag, max 254 tecken) och `meddelande` (max 1000 tecken, inga lankar).
- Laser `arende.json` + zip ur `_hittа_run_dir(run_id)`.
- Over `MEJL_MAX_BYTES` -> `leveranssatt='lank'` med token i `output/kund_lankar/{sha}.json` + lank `https://startklart.ai/h/kund/<token>` giltig `MEJL_LANK_DAGAR` dagar.
- Rate-limit `_KUND_MAX_PER_TIMME` (default 5, env `MEJL_KUND_MAX_PER_TIMME`) per run_id. 6:e inom timmen -> 429 med svensk text "Max 5 utskick per arende och timme. Vanta en stund och forsok igen."
- Bygger kund_msg via `bygg_mejl` med `firma='StartKlart'`, `montor_namn='StartKlart'`, `montor_epost='info@startklart.ai'`. Replace-ar `From` till `StartKlart <handlingar@startklart.ai>` och `Reply-To` till `info@startklart.ai`.
- Vid `bilagor`: lagger zip:ens filer som attachments med arcname-matchning.

Ny route `GET /h/kund/{token}`: hashar token, laser `output/kund_lankar/{sha}.json`, renderar HTML med stor nedladdningslank till zip-filen + innehallslista. 410 vid utgang, 404 vid okand token.

UI (`static/index.html`):
- Ny `<div id=eld-slut-actions>` i hogerkolumnen med zip-lanken (oforandrad URL/filer) och ny `<button id=eld-kund-btn>` 'Skicka handlingarna till kunden'.
- Formular `#eld-kf-form`: `#eld-kf-epost` (type=email, required, maxlength=254) + `#eld-kf-msg` (textarea maxlength=1000) + teckenraknare `#eld-kf-msg-rakn` + `#eld-kf-err` + Avbryt/Skicka. Alla knappar/inputs min-height 44 px.
- Kvitto `#eld-kf-kvitto` med 'Skickat till <e-post>' + info om att zip finns kvar.

JS (`static/js/eldstad.js`):
- `eldKundOppna/Avbryt/Skicka` + `_eldKundValideraEpost` (klient-sida: inga mellanslag, format, max 254) + `_eldKundBindMsg` (teckenraknare).
- Knapp visas endast nar `_KUNDFLODE === true && genRes.run_id` (i `_eldRenderaResultat`).

Cacheversion: `?v=20261114d` -> `?v=20261115a` pa 12 forekomster (alla js/css).

Mejltexten ordagrant (ur `output/e2e_541/mejl.txt`, mock-transport):

```
From: StartKlart <handlingar@startklart.ai>
To: kund@example.se
Reply-To: info@startklart.ai
Subject: Handlingar för anmälan — LAHALL 12:9
Bilagor: 3 st
  - kundguide.pdf (86 bytes)
  - 1_Situationsplan.pdf (86 bytes)
  - 2_Planritning.pdf (86 bytes)

Hej, här kommer handlingarna. / Sven

Öppna kundguide.pdf först och följ stegen där.

Öppna e-tjänsten: https://service.taby.se/TAB-BYGG-PBL

BILAGOR
1_Situationsplan.pdf: laddas upp i fältet Situationsplan
2_Planritning.pdf: laddas upp i fältet Planritning
kundguide.pdf: steg-för-steg-guiden, laddas inte upp

FRÅGOR?
StartKlart, StartKlart
info@startklart.ai

Skickat av StartKlart på uppdrag av StartKlart.
Så hanterar vi dina uppgifter: https://startklart.ai/integritet
```

Tester:

```
$ bash scripts/k.sh python3 -m pytest tests/test_mejl_kund_541.py --tb=short
13 passed, 1 warning in 3.54s
```

```
$ bash scripts/k.sh python3 -m pytest tests/test_mejl_kund_541_playwright.py --tb=short
4 passed in 56.44s
```

Berorda befintliga tester:

```
$ bash scripts/k.sh python3 -m pytest tests/test_mejl_d*.py tests/test_mejl_g4.py \
    tests/test_mejl_h*.py tests/test_mejl_j3.py tests/test_mejl_l6.py \
    tests/test_mejl_ui.py tests/test_mejl_v2v3.py tests/test_mejl_facit.py \
    tests/test_mejl_text_plain.py tests/test_observera_vs_mejl.py \
    tests/test_mejl_vs_guide_x2.py tests/test_zip_i_guide_och_mejl.py \
    tests/test_cacheversion_519.py --tb=short
271 passed, 11 skipped, 1 warning in 9.13s
```

```
$ bash scripts/k.sh python3 -m pytest tests/test_kundflode*.py \
    tests/test_kh_kundflode_522.py tests/test_handlingar_spinner_kundflode_186.py \
    --tb=short
24 passed, 7 skipped in 7.27s
```

```
$ bash scripts/k.sh python3 -m pytest tests/test_steg4_rader_414.py \
    tests/test_zip_filnamn.py tests/test_rivning_zip_229.py --tb=short
25 passed, 5 skipped in 5.95s
```

Alla skipped = baslinjen (chrome-beroende utan `_SKIP`-skip). 0 failed, inga nya skipped.

Bilder (`output/e2e_541/`):
- `iphone_sista_steget.png` (390x844): Ladda ner allt + 'Skicka handlingarna till kunden'-knappen staplade i 'Generated handlingar'-kortet. Zip-lanken vit kontur, kund-knappen primar bla. Ingen krock mot ovriga element.
- `iphone_formular.png` (390x844): formular visat under zip-lanken, falten 'Kundens e-post *' + 'Meddelande (valfritt)' + teckenraknare '0 / 1000' + Avbryt/Skicka. Allt synligt utan scroll.
- `iphone_kvitto.png` (390x844): grontonat kvitto 'Skickat till kund@example.se' + 'Zip-filen kan fortfarande laddas ned.' under Ladda ner allt. Formularet dolt.
- `dator_sista_steget.png` (1440x900): bada knapparna side-by-side i 'Generated handlingar'-kortet, ingen krock. Resultatet renderat i `eldp4`.

Mock-transportens eml + bilagor-lista i `output/e2e_541/mejl.txt`.

## AFR — dokument (nyckelord: STATUS)

Status: OK.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/STATUS.md
19993
```

```
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py --tb=short
5 passed in 0.13s
```

Ny `## Session 541` overst; session 538 flyttad till `docs/status_arkiv.md`. 'Senast uppdaterad: 2026-11-15 (session 541)'. Nya env listas: `MEJL_TRANSPORT=mock` (lokalt/test, prod forblir `rest`), `MEJL_KUND_MAX_PER_TIMME` (default 5), `MEJL_MOCK_DIR` (default `output/mock_mejl/`).

## AFS — avslut (nyckelord: granska)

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
$ bash scripts/k.sh python3 scripts/granska.py --session 541 --bas 3bcad0e782d7117738940fad1e428995868056f1
SKREV /Users/max/StartKlart/output/granskning/541.md
```

granska

## Forslag

- Deploy 536c maste kontrollera pa VPS innan deploy: `MEJL_TRANSPORT` sta kvar som `rest` (ALDRIG `mock` i produktion), `MEJL_FRAN=handlingar@startklart.ai`, `CF_EMAIL_TOKEN` finns i `/opt/startklart-secrets/mejl.env`, `CF_ACCOUNT_ID` korrekt. `MEJL_KUND_MAX_PER_TIMME` behover inte sattas (default 5). Testmejl till `info@startklart.ai` efter Maxs godkannande — INTE innan.
- Reservvagen `/h/kund/{token}` lagrar nu lank-mappningen pa fil i `output/kund_lankar/`. Pa VPS maste den katalogen ligga pa en volym som overlever omstart, och gallring (t.ex. via `gallra_cron.sh`) bor rensa lankar med utgang > idag.
- JS-valideringen `_eldKundValideraEpost` speglar serverns `validera_epost` men ar inte en delad kalla. Aven om reglerna ar identiska idag kan de glida isar — overvag en separat test som kor bada mot samma inputs-lista.
- Rate-limit `_KUND_TIDER` ar in-memory och nollstalls vid serverstart. Pa VPS med en enda uvicorn-process racker det, men vid flera workers eller vid omstart under ett angrepp slipper angriparen bort 429. Overvag att flytta till db eller en liten kv-fil om detta blir ett problem.

## HEAD

```
HEAD lokalt:    3d2458b92bd8be691ab879f995dc6b67fdcd80bd
HEAD origin/main: 3d2458b92bd8be691ab879f995dc6b67fdcd80bd
VPS: ej kontrollerad.
```
