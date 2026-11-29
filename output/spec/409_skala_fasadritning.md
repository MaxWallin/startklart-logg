# Session 409 — Skalfel i fasadritningen (horisontellt hoptryckt) + skalkontroll av alla ritningar. Dagtid pa main. Ingen deploy.

Max 2026-11-05 18:4x: 'dubbelkolla skalor. skorstenen ser fortfarande for hog ut.' Claude har hittat orsaken (provrakning i chatten): i startklart/generators/fasadritning.py ar varje vys axes langd*10 mm (resp. bredd*10 mm) bred men ax.set_xlim(-3.5, langd + 3.5) / ax.set_xlim(-3.5, bredd + 3.5) -> horisontell skala 1:155 (langsida 12,4 m ritas 79,3 mm) och 1:180 (gavel 8,7 m ritas 48,2 mm) medan vertikalen ar 1:100 (vagg 2,75 m = 27,5 mm). Alla fasadritningar sedan sessionerna 131-136 ar darfor hoptryckta i sidled: taket ser brantare och skorstenen hogre/smalare ut. Provat: med set_xlim(0, langd) / (0, bredd) blir 12,4 m = 124,0 mm och 8,7 m = 87,0 mm, men mattlinjer/texter till vanster/hoger (som ritas vid x < 0 och x > langd) hamnar da utanfor axes och kan krocka med grannvyn — det maste losas.

Las om den har filen efter varje kontextsammanfattning. Rapportera under LP, LQ, LR, LS, LT, exakt de och inga andra.

## Regler
Som session 406 ## Regler (las output/spec/406_regelregister_kontrollplan.md). Inga befintliga tester andras: laser ett befintligt test den felaktiga skalan (axes-bredd, xlim, koordinater i mm som bygger pa hoptryckningen): STOPP efter LQ-kartlaggningen med lista (fil:rad, vad det laser), inget mer an LT. Nya tester i tests/test_skala_ritningar_409.py.

## LP — baslinje
Krav output/ko/408/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken). Baslinje. Skriv BASLINJE.

## LQ — matning av alla ritningar (fore)
Skriv output/e2e_409/mat_skala.py som med PyMuPDF (get_drawings) mater langden i mm pa papperet for kanda matt och jamfor med angiven skala: fasadritning (langsida, gavel, vagghojd, nockhojd, skorstenens hojd, skalstocken 0-5 m, planskissen 1:200), planritning_inomhus (en kand vagglangd, skalstock), situationsplan (skalstock mot kand byggnadssida eller kant), takplansritning och rivningsplan om de har skala. Kor for Lahall 12:9 (langd 12,4, bredd 8,7, vagg 2,75, nock 4,92, sadeltak) via generatorerna direkt OCH via /api/generate/eldstad (lokal server, zip) for att se att samma skala hamnar i PDF:en. Tabell: ritning | matt | verklig langd | mm pa papper | skala | ratt (ja/nej). Visa ocksa fore-matningen av fasadritningen (forvantat 79,3 / 48,2 mm). grep i tests/ efter set_xlim, axes, langsida_mm, gavel_mm, 'mm' i fasadtesterna och lista tester som kan lasa skalan. Nyckelord: skala.

## LR — rattning
fasadritning.py: bada vyerna i exakt 1:100 i bada riktningarna (1 m = 10,0 mm ±0,2 mm). Mattlinjer och texter far plats utan overlapp: berakna vyernas placering och mellanrum med marginalerna inraknade (ca 35 mm per vy for matttexter); valj A3 om A4 inte racker (_valj_papper); planskiss, skalstock och titelruta far inte overlappa vyerna. Vertikala matt oforandrade. Ratta pa samma satt varje annan ritning som LQ visar fel skala. Nyckelord: 1:100.

## LS — tester
tests/test_skala_ritningar_409.py: for fasadritningen (sadeltak, pulpettak, valmat, platt; minst tva husstorlekar inkl. 15 x 10 m) — horisontell husbredd i mm = langd*10 resp. bredd*10 (±0,2), vagg och nock = *10, skalstocken 50 mm = 5 m; ingen textoverlapp (bbox) mellan vyerna, planskiss, skalstock och titelruta; inget utanfor papperet. Samma typ av test for varje ritning som LR rattade. Kor nya + alla fasad-/planritnings-/situationsplantester (grep) + test_fasad_nvi3000_408.py + test_frontend_kontrakt.py + test_docs_storlek, med lokal server: 0 failed, 0 skipped. Kontrollera ocksa (bara rapport, ingen andring): finns docs/ och data/regler/ med i Docker-bygget (.dockerignore, Dockerfile COPY)? regelregister.py kraver att docs/regler/*.md och *.jpg finns — saknas de i containern kraschar generering i produktion. Nyckelord: overlapp.

## LT — bilder och avslut
Bilder EFTER ur riktiga PDF:er via /api/generate/eldstad (Lahall 12:9 RATT byggnad 12,4 x 8,7 m, trakt 'LAHÄLL' med Ä, eldstaden nara nock, mitt och nara takfot) -> output/e2e_409/: fasadritning x3 (150 dpi) + en fore-bild. Oppna med Read och beskriv allt, aven det som ser fel ut; mat i bilderna att husets bredd stammer mot skalstocken. Commit med STATUS.md i SAMMA commit ('## Session 409 (2026-11-05) — Skalfel i fasadritningen rattat (1:100 i bada riktningar)' overst, 'Senast uppdaterad: 2026-11-05 (session 409)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 409 --bas <HEAD fran LP, alla 40 tecken> sist; rapporten aven till output/korningar/409/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
