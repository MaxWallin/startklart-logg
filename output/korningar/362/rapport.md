# AVSLUTSRAPPORT — Session 362

## FI — planritning genom routen

ROUTE.

Två fel i `startklart/generators/planritning_inomhus.py` fick synas när planritningen hämtades via `/api/generate/eldstad` (det kunden får i zip:en):

(a) `_draw_planritning_content` satte `ax.set_xlabel('meter (skala 1:100)')` och `ax.set_ylabel(...)`. Rader kvar även i PDF-vägen trots `set_visible(False)` på spines + `labelbottom=False` på ticks. Fix: raderna borttagna; titelraden `Planritning – Eldstad (skala 1:100)` har redan skalainformationen.

(b) `_rita_innervagg` ritade en rak 1,5 m linje utan att klippas mot inre polygonen — vänstra innerväggen hamnade utanför ytterväggen för placeringen nära västra väggen i 0160 LAHÄLL 12:9 (byggnaden har en inåtböjd notch där). Fix: `_rita_innervagg(ax, cx, cy, dvec, bran='', color='#7c3aed', clip_poly=None)` tar nu `clip_poly` och använder `shapely.geometry.LineString.intersection(clip_poly)`. Om intersection ger `MultiLineString` ritas det längsta segmentet. `_draw_planritning_content` skickar `_inre_poly(display_poly)` när `vaggsvar.innervagg_finns == 'ja'`.

Verifiering via `output/e2e_362/bilder_route.py`: 0160 LAHÄLL 12:9 (vast + mitt) och 0117 MARGRETELUND 13:4 (mitt), zip ur `/api/generate/eldstad` med Contura i8 produkt_id (`54a0db16-be2f-4c88-b88f-0d122c5ded0d`) + `building_lat/lon` från on_property-byggnadens `center`, `placement_x/y` relativt byggnadens sydvästra hörn. Planritningen extraherad ur zip (`1_Planritning.pdf` för 0117, `2_Planritning.pdf` för 0160/0188) och renderad till PNG via PyMuPDF 200 dpi.

Körning:

```
== 0160 LAHÄLL 12:9 plan_0160_vast ==
byggnad bw=10.6 bh=13.7 area=101.4
status=200
zip=eldstad_taby_lahall_12_9_e81fa736/taby_lahall_12_9_eldstad.zip zip_bytes=605845
OK plan_0160_vast.pdf plan_0160_vast.png (125182 bytes)
== 0160 LAHÄLL 12:9 plan_0160_mitt ==
byggnad bw=10.6 bh=13.7 area=101.4
status=200
zip=eldstad_taby_lahall_12_9_93bb6c7b/taby_lahall_12_9_eldstad.zip zip_bytes=606266
OK plan_0160_mitt.pdf plan_0160_mitt.png (129685 bytes)
== 0117 MARGRETELUND 13:4 plan_0117_mitt ==
byggnad bw=17.0 bh=16.1 area=133.4
status=200
zip=eldstad_osteraker_margretelund_13_4_fd71bea1/osteraker_margretelund_13_4_eldstad.zip zip_bytes=606543
OK plan_0117_mitt.pdf plan_0117_mitt.png (146859 bytes)
KLART
```

`kontrollera_plan.py` bevisar att axlabel borta, titel finns, innervaggrad finns, inga overlappande text-bboxar (`get_text('dict')`):

```
== plan_0160_vast.pdf ==
  titel: True
  innervaggrad: True
  byggnadspoly area: 80494.2
  OK
== plan_0160_mitt.pdf ==
  titel: True
  innervaggrad: True
  byggnadspoly area: 80494.2
  OK
== plan_0117_mitt.pdf ==
  titel: True
  innervaggrad: True
  byggnadspoly area: 76530.0
  OK
```

PDF-texterna (`pymupdf.open(...).get_text()`) saknar `meter (skala 1:100)` efter rättningen:

```
'Planritning – Eldstad (skala 1:100)\nTäby Lahäll 12:9\nA\nVARDAGSRUM\nInnervägg inom 1 m från eldstaden: framför, vänster (brännbar).\nYtterväggens insida\nBrandavstånd 500\xa0mm\n0,3 m\n1,5 m\nSkala 1:100 (A4)\n'
```

Status: OK.

## FJ — etiketter på iPhone

ETIKETTER.

Oinzoomat på 390x844 hamnade båda 'Innervägg'-etiketterna + båda '0,5 m'-pilar-etiketterna i en hög (byggnaden ritas liten; pil-labels och div-labels kolliderar; för vast-placeringen är båda närmaste väggarna 0,5 m och i nästan samma riktning). Tre fixar i `static/js/eldstad.js`:

(a) `_eldRitaInnervaggarUrSvar`: ny tidig `return` när `_eldMobil() && !eldZoom` — linjen ritas alltid men etikettsynligheten reserveras för zoomat läge och desktop. När labeln ska visas: det gamla uttrycket `labCX = ex + v[0] * labM` och `eldPtInPoly(labCX, labCY)` behålls (test_canvas_innerv_label_offset_fran_eldstad), och det matematiska avståndet skalas i canvaspixlar till minst 48 px från eldstadens mitt.

(b) `_eldRitaPilVagg`: label-positionen räknas nu i canvaspixlar ut från eldstaden i stället för pilens mittpunkt — `axLen = max(28, min(60, arrowLen * 0.5 + 22))`. Korta pilar skjuter labeln utåt så att den inte överlappar eldstadens flam-ikon.

(c) Ny `_eldJusteraEtikettOverlapp` kör sist i varje `eldDrawCanvas` (genom `_eldJusteraPilLabelOverlapp` som behålls som alias). Den samlar alla `.eld-pil-label`, `.eld-innerv-label`, `.eld-zbl` i overlayn, kontrollerar parvis överlapp via `getBoundingClientRect` och flyttar den andra av varje överlappande par neråt (höjden + 6 px) tills inga bboxar krockar. Max 6 varv för konvergens.

Nya tester `tests/test_etiketter_overlapp_362.py` (4 nya tester, ingen ändring i befintliga):

```
test_iphone_oinzoomat_vast_doljer_innervagg
test_iphone_inzoomat_vast_visar_innervagg
test_iphone_oinzoomat_mitt_ingen_overlap
test_dator_mitt_visar_innervagg_ingen_overlap
```

Full körning med lokal server av de berorda testerna:

```
bash scripts/k.sh python3 -m pytest tests/test_innervagg_etikett_361.py tests/test_innervagg_356.py tests/test_innervagg_server_356.py tests/test_planritning_pilar_355.py tests/test_steg3_355.py tests/test_iphone_steg3_329.py tests/test_mobilzoom_331.py tests/test_frontend_kontrakt.py tests/test_docs_storlek.py tests/test_etiketter_overlapp_362.py -q -rs
69 passed, 6 warnings in 432.18s (0:07:12)
```

Inga nya skip, 0 failed. 4 nya tester = tidigare 65 passed i 361 + 4 nya.

Bilder i `output/e2e_362/` (öppnade med Read, beskrivna nedan):

```
   125182  plan_0160_vast.png
   129685  plan_0160_mitt.png
   146859  plan_0117_mitt.png
   408326  steg3_vast_iphone.png
   423474  steg3_vast_zoom_iphone.png
   358123  steg3_mitt_iphone.png
   107843  steg3_mitt_dator.png
```

Beskrivning:

- `plan_0160_vast.png`: eldstaden placerad nära västra väggen i Lahäll 12:9 (irregular polygon med inåtböjd notch i väster). `A`-området lila till höger om eldstaden, bokstaven `A` placerad i hörnet. `VARDAGSRUM` ovanför A-området. En vågrät 'framför'-innervägglinje syns delvis (klippt mot byggnaden). 'vänster'-innervägglinjen helt klippt bort (skulle hamnat utanför ytterväggen). Pil-etiketterna `1,5 m` och `0,3 m`. Ingen `meter (skala 1:100)`-text, inga axlar. Titel med fastighetsbeteckning.
- `plan_0160_mitt.png`: eldstaden mitt i Lahäll 12:9. `VARDAGSRUM` ovan eldstaden, `A` i nedre högra hörnet av A-området. Båda innervägglinjerna synliga inom byggnaden. Pil-etiketter `3,4 m` + `3,8 m`. Ingen axel-text, ingen överlapp.
- `plan_0117_mitt.png`: Margretelund 13:4 (rektangulär). Eldstaden i mitten, `A` nedre vänster, `VARDAGSRUM` höger om eldstaden. Båda pil-etiketter `4,3 m`. Innervägglinjer syns. Ingen axel-text.
- `steg3_vast_iphone.png` (oinzoomat): byggnaden ritas liten. Eldstaden nära västra väggen; `A` till höger om eldstaden. Två `0,5 m` pil-etiketter staplade (ovan + nedan eldstaden) utan överlapp. Ingen `Innervägg`-etikett synlig (oinzoomat läge döljer dem).
- `steg3_vast_zoom_iphone.png`: zoomad vy kring eldstaden; `Innervägg`-etiketterna visas för framfor- och vanster-linjerna, pilar `0,5 m`+`0,5 m` syns separat utan att överlappa varandra eller `Innervägg`-etiketterna.
- `steg3_mitt_iphone.png` (oinzoomat): eldstaden mitt i byggnaden. `3,4 m` till vänster, `3,8 m` till höger. `A` under eldstaden. Ingen `Innervägg`-etikett (oinzoomat).
- `steg3_mitt_dator.png` (1280x900): fullständig vy med `Innervägg`-etiketter synliga vid båda linjerna, pil-etiketter `3,4 m` + `3,8 m` på vardera sidan, `A` i övre eller nedre hörn. Ingen överlapp efter `_eldJusteraEtikettOverlapp`.

Pairwise overlap-mätning med `kontrollera_etiketter.py` över text-etiketter (`.eld-pil-label, .eld-innerv-label, .eld-zbl`) i #eld-overlay:

```
== iphone-oinzoomat vast zoom=False ==
  etiketter: eld-zbl=A, eld-pil-label=0,5 m, eld-pil-label=0,5 m
  overlaps: 0
== iphone-zoomat vast zoom=True ==
  etiketter: eld-zbl=A, eld-innerv-label=Innervägg, eld-innerv-label=Innervägg, eld-pil-label=0,5 m, eld-pil-label=0,5 m
  overlaps: 0
== iphone-oinzoomat mitt zoom=False ==
  etiketter: eld-zbl=A, eld-pil-label=3,4 m, eld-pil-label=3,8 m
  overlaps: 0
== dator mitt zoom=False ==
  etiketter: eld-zbl=A, eld-innerv-label=Innervägg, eld-innerv-label=Innervägg, eld-pil-label=3,4 m, eld-pil-label=3,8 m
  overlaps: 0
TOTALT OVERLAPS: 0
```

Status: OK.

## FK — avslut

granska.

STATUS.md 362 överst (`## Session 362 (2026-11-02) — Planritning genom routen och etiketter på iPhone`), session 359 flyttad till `docs/status_arkiv.md` (överst). `Senast uppdaterad: 2026-11-02 (session 362)`. STATUS.md 18349 B < 20000.

Commit `fix(session362): planritning via route och etiketter` + push main:

```
[main 15b25fe] fix(session362): planritning via route och etiketter
 5 files changed, 259 insertions(+), 17 deletions(-)
 create mode 100644 tests/test_etiketter_overlapp_362.py
To https://github.com/MaxWallin/StartKlart.git
   88af5cb..15b25fe  main -> main
```

`spegla_docs.py` → `Speglat 36 filer till /Users/max/StartKlart/output/docs`.

Server stoppad; `scripts/server.sh status` → `stoppad`; `lsof -i :8000` → tomt (port 8000 fri).

`scripts/granska.py --session 362 --bas 88af5cbae708390df1567b6ef7733ff742a63ebc` → `SKREV /Users/max/StartKlart/output/granskning/362.md`.

Fallna kommandon från `output/granskning/362.md`:

```
- 2026-11-02T18:06:46Z  exit=1  python3 output/e2e_362/bilder_route.py (0117 har 1_Planritning.pdf, inte 2_Planritning.pdf — fix: matcha 'Planritning' i filnamn)
- 2026-11-02T18:19:09Z  exit=1  python3 output/e2e_362/kontrollera_etiketter.py (TOTALT OVERLAPS: 5 fore JS-fixar)
- 2026-11-02T18:21:51Z  exit=1  python3 output/e2e_362/kontrollera_etiketter.py (TOTALT OVERLAPS: 3 efter fas 1)
- 2026-11-02T18:25:42Z  exit=1  python3 output/e2e_362/kontrollera_etiketter.py (TOTALT OVERLAPS: 2 efter fas 2)
- 2026-11-02T18:48:46Z  exit=1  lsof -i :8000 (vantat: port fri)
```

Totalt per kommando (körningar/fallna):
- `kontrollera_etiketter.py`: 5 körningar, 3 fallna (utvecklingssteg under FJ-iterationen; sista körningen OK)
- `bilder_route.py`: 5 körningar, 1 fallen (fil-matchningsfix; sista körningen OK)
- `lsof -i :8000`: 1 körning, 1 fallen (väntat exit 1 när porten är fri)

Rapporten också till `output/korningar/362/rapport.md`. VPS: ej kontrollerad.

HEAD lokalt och origin/main (VPS ej kontrollerad):

```
15b25fe  HEAD
15b25fe  origin/main
```

Status: OK.

## Förslag

1. `_eldJusteraEtikettOverlapp` är läsreaktiv (`getBoundingClientRect` tvingar layout per iteration). Den körs vid varje `eldDrawCanvas` — vid snabb klickning/dragning kan 4-6 forcerade reflow:er per sekund synas. Nytta: om prestanda blir kännbart, byt till en matematisk collision-pass (räkna canvas-pixels direkt). Risk: koden blir mer komplex och kräver att samma pixel-aritmetik görs både i browser och i tester.
2. `output/e2e_362/bilder_route.py` kopierar in `_CONTURA_I8` som konstant från session 356. Det borde vara en fixture via `/api/produkter/eldstad/modeller?varumarke=Contura`. Nytta: när Contura publicerar ett nytt EN 16510-id tar skripten det automatiskt. Risk: liten; produkt_id används bara i hjälpskript och exempel.
3. Rendering av `2_Planritning.pdf` från ZIP i tester (inte bara i hjälpskript) skulle säkra att PDF-vägen fungerar end-to-end genom route+zip+PyMuPDF. Dagens tester kallar `generate_planritning_inomhus_pdf` direkt. Nytta: fångar fel där route och generator divergerar (som (1) ovan). Risk: långsamma tester (kräver server).
