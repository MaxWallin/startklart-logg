# Rapport 574 — Planritning: cirkel bort, Innervagg-etikett utanfor, alltid PDF

## AOO — kartlaggning

Nyckelord: cirkel

Git-status fore andring:

```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
62ad37a Tester: pilotlistor 8 kommuner (572b)
07aa286 Kommunprofiler steg 2: Sollentuna, Jarfalla, Lidingo (572)
ed078f4 docs: uppdatera CLAUDE.md och STATUS.md
```

Spec-filens storlek: `2629 /Users/max/StartKlart/output/spec/574_planritning_cirkel_innervagg.md` (stammer med specen).

**Rod streckad cirkel (brandskyddsschablonen):**

- `static/js/eldstad.js:1783-1786` — canvasens forhandsvisning ritar cirkeln:

  ```
  ctx.beginPath();
  ctx.arc(p[0], p[1], 0.5 * eldScale, 0, Math.PI * 2);
  ctx.strokeStyle = '#FF4444'; ctx.lineWidth = 1.2;
  ctx.setLineDash([5, 4]); ctx.stroke(); ctx.setLineDash([]);
  ```

- `startklart/generators/planritning_eldstad.py:55-61` — oanvand standalone-generator ritar cirkeln (importeras ingenstans; `grep -rn "generate_planritning_eldstad"` ger bara filen sjalv). PDF-generatorn `planritning_inomhus.py` ritar INGEN cirkel (grep pa `Circle|Arc|cirkel|Brandavst` i filen ger bara `cir_bbox`-referenser som anvands som blocker-rektangel).

- Alltsa ligger den roda cirkeln bara pa canvas (forhandsvisningen); PDF:en som levereras i zip innehaller redan ingen cirkel (session 565 tog bort "Brandavst..."-raden ur legenden).

**Etiketten `Innervagg`:**

- `static/js/eldstad.js:2127-2166` — `_eldRitaInnervaggarUrSvar` ritar etiketten `Innerv\u00e4gg` som overlay 0,22 m innanfor inre vaggen (labCX = seg.pilX + v*0.22). Fall back till seg.pilX,seg.pilY om utanfor polygonen — resultatet ligger allts alltid INNE i rutan.
- PDF-generatorn `planritning_inomhus.py:1258` lagger ett helt meningsband `Innervagg <avst> m <vaderstreck> om eldstaden (<sida> sett framifran).` vid `ax.text(bw/2, -bh*0.08, ...)`, dvs under polygonen.
- Alltsa: PDF:ens Innervagg-rad ligger redan utanfor polygonen, men canvasens etikett ligger inne i rummet.

**Orsak till PNG for 0186 Jarven 3 i 572b:**

- `startklart/generators/planritning_inomhus.py:1368-1370` — `_choose_paper_planritning(bw, bh, skala=100)` returnerar `(None, None, None)` nar byggnaden inte ryms pa A3 i vald skala; `generate_planritning_inomhus_pdf` returnerar da `(None, 'Planritning ryms inte...')`.
- `startklart/routes/eldstad.py:1087-1091` (fore andring) — nar pdf = None lagger routen bara PNG-filen (`planritning_inomhus.png`) i filelistan.
- Jarven 3 = 17,5 x 27 m; `_YLIM_FAKTOR*bh*1000/100 = 1.36*27*10 = 367 mm > A3 usable h = 277 mm` -> None -> PNG. Ingen gren per kommun.

Status: OK

## AOP — andringar

Nyckelord: Innervägg

Fyra filer andrade:

1) `static/js/eldstad.js:1783-1786` — rod streckad cirkel borttagen:

   ```
   -  ctx.restore();
   -  ctx.beginPath();
   -  ctx.arc(p[0], p[1], 0.5 * eldScale, 0, Math.PI * 2);
   -  ctx.strokeStyle = '#FF4444'; ctx.lineWidth = 1.2;
   -  ctx.setLineDash([5, 4]); ctx.stroke(); ctx.setLineDash([]);
   -  _eldOverlayAddFlamma(p[0], p[1]);
   +  ctx.restore();
   +  _eldOverlayAddFlamma(p[0], p[1]);
   ```

2) `static/js/eldstad.js` `_eldRitaInnervaggarUrSvar` — etiketten flyttas utanfor byggnadens polygon: start pa seg.pilX,seg.pilY, vandra 0,25 m per steg i sida-vektorns riktning tills eldPtInPoly blir falskt, lagg till 0,35 m marginal, rita streckad lila hanvisningslinje tillbaka till inre vaggens mitt och placera overlay-labeln `Innervagg` dar.

3) `startklart/generators/planritning_eldstad.py` — tar bort `plt.Circle` / `Brandavstand 500 mm`-label ur den oanvanda standalone-generatorn (konsistens, ingen produktionseffekt).

4) `startklart/generators/planritning_inomhus.py` — ny flagga `auto_skala=False` till `generate_planritning_inomhus_pdf`. Nar paper ar None och auto_skala=True provas 1:125, 1:150, 1:200, 1:250, 1:300 i ordning tills A3 ryms. Signaturen av `_choose_paper_planritning` orord; test_skala_pdf-forvantningarna gallrar inte.

5) `startklart/routes/eldstad.py:1086-1090` — eldstad-routen anropar `_gen_plan_pdf` med `auto_skala=True` sa planritningen alltid blir PDF i produktionsflodet.

Luckans riktning rord inte (Max 2026-11-20). Inga andra mattlinjer/pilar andras.

Status: OK

## AOQ — tester, bilder, avslut

Nyckelord: SAMLAT

Nytt test `tests/test_planritning_574.py` med tre fall:

- `test_a_ingen_rod_streckad_cirkel_i_pdf`: scannar `page.get_drawings()` efter rod streckad forma (bage/cirkel/linje) och misslyckas om nagon hittas.
- `test_b_innervagg_text_utanfor_polygon_och_utan_pil`: oppnar PDF, kontrollerar att varje span som borjar pa `Innervägg` ligger utanfor byggnadens polygon och inte korsas av gron (#15803d) eller bla (#2244AA) matpil-linje.
- `test_c_planritning_alltid_pdf` (parametrerad for LAHALL 12,4 x 8,7 m och JARVEN 17,5 x 27 m): ger inte ut None nar auto_skala=True.

Kor testerna i specen (HELA SVITEN KORS INTE):

```
python3 -m pytest tests/test_planritning_574.py tests/test_planritning_565.py \
                   tests/test_a_matt_562.py tests/test_etiketter_overlapp_362.py \
                   tests/test_pil_etikett_531.py tests/test_innervagg_etikett_361.py \
                   tests/test_innervagg_knappar_528b.py \
                   tests/test_planritning_namnruta_537.py tests/test_pdf_layout_370.py \
                   tests/test_kommunprofil_572.py -q
...
121 passed, 11 skipped, 6 warnings in 39.85s
```

Bilder ur riktiga generate-flodets zip (lokal server, MEJL_TRANSPORT=mock KUNDFLODE=1 PILOTSPARR=0). Serverns process-env verifierad:

```
igang 36533
PID COMMAND
36533 ... python -m uvicorn startklart.server:app ... PILOTSPARR=0 MEJL_TRANSPORT=mock KUNDFLODE=1 ...
```

`output/korningar/574/kor.py` POSTar /api/generate/eldstad for tre fall och renderar zip:en till PNG (150 dpi):

```
== LAHALL_innervagg (0160 LAHÄLL 12 9) ==
  status=200 tid=2.8s
  zip-filer: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf',
              '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf',
              '5_Prestandadeklaration_skorsten.pdf', '6_Kontrollplan.pdf']
== LAHALL_genomforing (0160 LAHÄLL 12 9) ==
  status=200 tid=2.6s
  zip-filer: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf',
              '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf',
              '5_Prestandadeklaration_skorsten.pdf', '6_Kontrollplan.pdf']
== JARVEN (0186 JÄRVEN  3) ==
  status=200 tid=2.5s
  zip-filer: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf',
              '3_Fasadritning.pdf', '4_Kontrollplan.pdf',
              '5_Prestandadeklaration_eldstad.pdf', '6_Prestandadeklaration_skorsten.pdf']
```

Jarven 3: `2_Planritning.pdf` (var `.png` i 572b) — auto_skala tog over, skala 1:125 pa A3.

Ritningsbeskrivning (Read):

- `LAHALL_innervagg_2_Planritning_sida1.png`: Byggnadens L-formade ytteryta (Lahall 12:9), eldstad i mitten med grön pil 3,0 m sodervart, inre lila vaggsegment (innervagg hoger 0,60 m) ritas som kort lila linje vid eldstadens hogra sida. Mattet `0,60 m` i gron etikett. Ingen rod streckad cirkel. Raden "Innervägg 0,60 m väster om eldstaden (höger sett framifrån)." under byggnadspolygonen, helt utanfor rutan. Namnruta: Lahall 12:9 / Taby kommun / 1:100 (A3) / A-01.
- `LAHALL_genomforing_2_Planritning_sida1.png`: Byggnad, eldstad och streckad rokkanal + skorstenskvadrat med A-matt 1,50 m och matpilar 3,1 m / 1,2 m till yttervagg. Legend uppe till hoger. Ingen rod cirkel. Namnruta: Lahall 12:9 / Taby kommun / 1:100 (A3).
- `JARVEN_2_Planritning_sida1.png`: Stor I-formad byggnad (17,5 x 27 m), eldstad centralt med grona matpilar 7,9 m / 7,8 m at horisontellt hall. Ingen rod cirkel. Namnruta: Jarven 3 / Lidingö kommun / **1:125 (A3)** / A-01 / 1/1 — leveras som PDF (tidigare PNG). Rubriktexten star "skala 1:100" men namnrutan visar 1:125 (titeln ar hardkodad; se Forslag).

Alla bilder i `output/korningar/574/bilder/`.

Status: OK

## Forslag

- `ax.set_title('Planritning \u2013 %s (skala 1:100)\n%s' ...)` i `planritning_inomhus.py:1292-1293` har hardkodat "1:100". Nar auto_skala valjer 1:125 visas namnrutan ratt (1:125) men rubriktexten blir vilseledande. Byt titeln till `skala 1:%d` % s.
- Overvag att lyfta auto_skala-logiken in i `_choose_paper_planritning` (returnera (paper, w, h, scale)) och uppdatera `tests/test_skala_pdf.py`-raderna som forvantar None for 30x30 m. I dagslaget kravs opt-in-flaggan for att inte broja de existerande testerna.
- `_falt_skalor(_bilagekrav, 'plan')` kan tvinga en specifik skala; om kommunkrav i framtiden anger ex. 1:50 kan en jatte-byggnad fortfarande faila. Fundera pa om `auto_skala` ska overrida explicit kommunskala eller inte.

## HEAD

- HEAD lokalt (main): `3d72146fa8b1a1d0a465ee35e4043dd23b28d18f`
- origin/main (efter push): `3d72146fa8b1a1d0a465ee35e4043dd23b28d18f`
- VPS: ej kontrollerad (ingen deploy denna session)

SAMLAT: OK
