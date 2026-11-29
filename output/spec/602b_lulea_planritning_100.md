# 602b — Lulea: planritningen i skala 1:100 (kommunens krav). Ingen deploy.

602 (c9d9427) renderade ERSNAS 18:22 med riktig Lantmateridata: planritning_inomhus.pdf blev 1:200 (A3), men Luleas e-tjanst kraver Planritning i skala 1:100 (output/spec/kartlaggning_2580_2026-11-19.md; profilen 2580.json skalor [100]). Fasaden ar redan 1:100 via fasad_skala (596). Byggnaden ar 28,5 m lang. Gren main. Startar efter 603. Ingen deploy, inga mejl, inget mot produktion/VPS; Neon bara SELECT. data/regler, docs/regler, startklart/data/byggr rors inte.

## ASM — Kartlagg
1. git status ren, git pull --ff-only. Redovisa i startklart/generators/planritning_inomhus.py hur skalan valjs (1:100/1:125/1:200), pappersformat och var 574b:s rubrik/namnruta far skalan.
2. Rakna for ERSNAS 18:22 (602:s indata): byggnadens storsta matt, ryms den i 1:100 pa A3 (inklusive marginal och namnruta)? Annars pa A2?

## ASN — Ratta
1. Nytt valfritt profilfalt plan_skala (heltal). Finns det: planritningen ritas i den skalan; ryms byggnaden inte pa A3 i den skalan, valj A2 om generatorn stoder det; annars STOPP for det fallet och redovisa (ingen tyst nedskalning). Rubrik och namnruta visar den valda skalan och formatet. Kommuner utan faltet: oforandrat.
2. 2580.json: plan_skala 100. Inga andra profiler andras.

## ASO — Tester och bilder
1. Ny tests/test_plan_skala_602b.py: (a) 2580 ERSNAS 18:22 (mockade matt fran 602 om natverk inte behovs) ger planritning 1:100, rubrik och namnruta '1:100'; (b) 0186 JARVEN 3 oforandrad (1:125, som 574b); (c) 0160 oforandrad.
2. Rendera ERSNAS 18:22 med riktig Lantmateriklient (lokal server MEJL_TRANSPORT=mock) till output/korningar/602b/planritning.png (150 dpi), oppna med Read och beskriv skala, format, namnruta och om byggnaden ryms.
3. Kor test_planritning_574, test_planritning_rubrik_574b, test_skala_pdf, test_kommunprofil_2580_596, test_kommunspecifika_handlingar_602 + den nya. Egen server bara om ingen lyssnar, stang den. HELA SVITEN KORS INTE.

## ASP — Avslut
Commit 'Lulea planritning 1:100 (602b)' + push main. granska.py --session 602b --bas <HEAD fore>. Rapport output/korningar/602b/rapport.md, Forslag sist, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
