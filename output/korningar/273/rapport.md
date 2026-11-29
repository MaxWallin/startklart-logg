# AVSLUTSRAPPORT Session 273

## TC — baslinje

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
dc6afa2c5eeab649a799099164d03b0793b4a48d
dc6afa2c5eeab649a799099164d03b0793b4a48d
BASLINJE anvander HEAD dc6afa2c5eeab649a799099164d03b0793b4a48d
BASLINJE OK
```

output/ko/272/KLAR finns. Spec: 6124 bytes (bekraftat med wc -c). 6 bilder FORE (dator 1280x900 + iPhone 390x844 x steg 2 varumarke, steg 2 rokkanal+entreprenor, steg 3 byggval) i output/korningar/273/fore_*.png (0162 MENJA 6, KUNDFLODE=1). Nyckelord: BASLINJE. Status: OK.

## TD — mindre symbol for komplementbyggnad

```
static/js/byggval.js:30: Komplement/Ekonomi/Ovrig byggnad -> width=24 height=24
static/js/byggval.js:34,37,39: Flerbostadshus/Industri/Smahus -> width=34 height=34
```

byggvalIcon ger nu 24x24 for Komplement-, Ekonomi- och Ovrig byggnad; alla andra kvar pa 34. Gaeller bade #rv-byggval (rivning) och #eld-byggval (eldstad) via gemensam byggvalRender. Rutans hojd och textrad oforandrade. Nyckelord: symbol. Status: OK.

## TE — rokrorsdiameter bara nar uppgift saknas

```
static/index.html:601: <div class='field' id='eld-rokror-wrap' style='margin-top:14px;display:none'>
static/js/eldstad.js: eldKundflodeApplyFalt satter rokror-wrap=false i bada floden
static/js/eldstad.js: eldKundflodeApplyRegister styr bada flodena
static/js/eldstad.js: _eldManualRokrorBind + _eldManualRokrorToggle lyssnar pa #eld-tillverkare/#eld-modell
```

#eld-rokror-wrap har nu display:none i statisk HTML. JS: eldKundflodeApplyFalt saetter wrap:false aven i montorflode, eldKundflodeApplyRegister gaeller bada floden, nya _eldManualRokrorBind/_eldManualRokrorToggle lyssnar pa #eld-tillverkare + #eld-modell input och visar wrap bara nar bada ifyllda. startEldstad nollstaller ocksa rokror-wrap. Validering i eldValideraSteg2 kraever diameter bara nar wrap synlig. Modell med registervarde: wrap doljd, varde skickas som idag. Nyckelord: rokror. Status: OK.

## TF — tilluftsintag hos grannar bort

```
static/index.html: #eld-tilluft-sec / #eld-tilluftsintag-grannhus borttagna
static/js/eldstad.js: eldUpdateTilluft borttagen, bada fd.append('tilluftsintag_grannhus', ...) borttagna
startklart/routes/eldstad.py: tilluftsintag_grannhus Form-param borttagen
startklart/routes/eldstad.py: 400-check 'Ange om det finns tilluftsintag...' borttagen
startklart/routes/eldstad.py: ny _tilluft_narmaste_text(avstand_m)
```

Serverlogiken bygger texten ur _narmaste_bostad_m:
- >= GRANNHUS_TILLUFT_M (10 m): befintlig _tilluft_auto_nej_tekst -> 'Nej - ingen bostadsbyggnad inom 10 m enligt Lantmateriets byggnadsdata (beraknat avstand X,X m)'
- < GRANNHUS_TILLUFT_M: ny _tilluft_narmaste_text -> 'Narmaste bostadshus pa annan fastighet ligger ca X m fran byggnaden.' (X heltal)
- okaent avstand: raden utelamnas helt

Texten syns i etjanst_underlag.pdf (via generate_etjanst_underlag), kundguide.pdf (via _gen_kundguide -> _fyll_i_tabell(etjanst_falt)) och mejlets etjanst-tabell (via _bygg_steg). Ett gammalt klientvarde ignoreras (parametern ar borta). Nyckelord: tilluft. Status: OK.

## TG — entreprenor bara foretagsnamn

```
static/index.html: #eld-montor-kontakt-wrap + #eld-montor-rensa-wrap tillagda som id
static/js/eldstad.js: eldKundflodeApplyFalt doljer orgnr/epost/kontakt/rensa i kundflode
static/js/eldstad.js: eldGenerate + _byggFormData skickar bara montor_firma nar _KUNDFLODE === true
startklart/routes/eldstad.py: nollstaller montor_namn/telefon/epost/orgnr i kundflode
```

I kundflodet syns och skickas bara Foretagsnamn (obligatoriskt). Section-labeln kvar som 'Entreprenor *'. Montorsflodet oforandrat (alla fyra 400:or kvar). Nyckelord: entreprenor. Status: OK.

## TH — avslut

Nya tester i tests/test_max_justeringar_273.py (13 tester, isolerat 13 passed): ikonstorlek 24/34; rokror dolt i HTML + manual-toggle + apply-falt-false-show >= 2; inget tilluft-faelt i HTML/JS + 200 utan tilluft-param + raden utelaemnas vid okaent avstand + narmaste-text vid litet avstand; kundflode bara firma + montorflode kraver namn + telefon.

Aendrade testfiler (allt via Edit):
- tests/test_frontend_sektioner.py: borttagen test_tilluftsintag_i_rokkanal_sektion (faeltet ar borta).
- tests/test_montor_tilluft.py: borttagna 8 tester som bara provade klientens tilluft-value eller 400 vid saknat varde; tva nya test_tilluft_ej_skickat_nar_avstand_okant_ger_200_utan_rad + test_tilluft_narmaste_text_nar_avstand_liten.
- tests/test_kundflode_installator.py: borttagen test_aq_kundflode_med_telefon_visar_fragor_rutan (klient-telefon ignoreras nu); test_aq_installator_label_i_js kraever eld-montor-kontakt-wrap + eld-montor-rensa-wrap istaellet for 'Installator' + 'Valfritt'.
- tests/test_frontend_eldstad_behavior.py: test_seg_rokror_klick_130_sedan_150 fyller #eld-tillverkare + #eld-modell innan segment-klick och kallar _eldManualRokrorToggle().

Aendrade produktfiler: static/index.html, static/js/byggval.js, static/js/eldstad.js, startklart/routes/eldstad.py, scripts/pilotklart.py (mockar on/off-bostad + skickar placement_x/y=10 i form).

Hela sviten mot nystartad server (standardmiljo, utan KUNDFLODE/MEJL_AKTIV):

```
2633 passed, 5 skipped, 57 warnings in 1838.36s (0:30:38)
```

Playwright-slutrad separat: tests/test_frontend_eldstad_behavior.py kordes isolerat (32 passed in 35.35s).

6 bilder EFTER i output/korningar/273/efter_*.png (dator + iPhone x varumaerke, rokkanal+entreprenor, byggval). Observerat: komplementbyggnad-symbolen aer tydligt mindre aen smahus-symbolen (24 vs 34), rokror-rutan osynlig i steg 2 innan modellval, rokkanal-kortet saknar tilluft-raden, entreprenor-kortet i kundflode visar bara 'Foretagsnamn'-input.

```
Commit: 2532c69 feat(session273): mindre komplementbyggnad-symbol + rokror bara nar uppgift saknas + tilluft bort + entreprenor bara foretagsnamn i kundflode
Push: dc6afa2..2532c69  main -> main
Spegla: Speglat 35 filer till /Users/max/StartKlart/output/docs
Granska: SKREV /Users/max/StartKlart/output/granskning/273.md
Gallra: Antal: 0 Raderade: 0
Server: stoppad, port 8000 ledig
```

Nyckelord: granska. Status: OK.

## Fallna kommandon

```
2026-10-25T06:14:19Z
2026-10-25T06:15:04Z
2026-10-25T06:20:39Z
2026-10-25T06:28:28Z
2026-10-25T07:09:15Z
2026-10-25T07:09:32Z
2026-10-25T07:09:42Z
2026-10-25T07:10:32Z
2026-10-25T07:12:44Z
2026-10-25T07:47:43Z
```

Alla fallna var sondering/testkorningar som avslojade orsaker och ledde till ratt rattningar; se output/granskning/273.md radvis.

## HEAD lokalt / origin / VPS

```
HEAD lokalt: 2532c6934a6092e12f04e77cfb81202caac082a0
origin/main: 2532c6934a6092e12f04e77cfb81202caac082a0
VPS: ej kontrollerad
```

## Forslag

- Playwright-smoke-test som gar hela eldstad-flodet (start -> steg 3) och verifierar att rokror-rutan visas/doljs enligt reglerna; skulle ha fangat test_seg_rokror_klick_130_sedan_150-regressionen tidigare.
- scripts/pilotklart.py har flera brittle beroenden pa mockade LM-returvarden; dokumentera i docs/ref/ vilken mock-setup som matrikens etjanst_falt_med_id hangar pa, eller flytta till en konfig-fil per kommun.
- Gemensam helper fdAppendMontor(fd, kundflode) sa att eldGenerate och _byggFormData delar logiken for vilka montor-falt som skickas; nu dubbleras if (_KUNDFLODE !== true) pa tva stallen.
