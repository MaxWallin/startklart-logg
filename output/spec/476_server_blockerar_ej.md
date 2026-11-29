# Session 476 — Rattning: servern blockerar alla anrop under generering. Dagtid pa main efter 475. Ingen deploy. Max 2026-11-10: 'eventuella andra fel' fore eftermiddagens samlade deploy; backlog 2026-11-08 (risk vid pilot med flera samtidiga).

Las om den har filen efter varje kontextsammanfattning. Rapportera under VP, VQ, VR, exakt de och inga andra.

## Regler
- Som output/spec/475_skorsten_over_nock.md ## Regler (las den). Ingen andring av vad som genereras: samma filer, samma innehall, samma payload och e-tjanstfalt. Inga nya beroenden (requirements.txt, Dockerfile, docker-compose.yml oforandrade). Inga befintliga tester andras.

## VP — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (475:s commit eller senare, alla 40 tecken). Lista alla route-funktioner som ar 'async def' men gor blockerande arbete (LM-/Neon-anrop med requests/psycopg, PDF/matplotlib, zip, fil-I/O) — minst /api/generate/eldstad, rivningens och slutbeskedets generate, fasad_forhandsvisning. Matt lokalt: starta servern, skicka en generering for 0160 LAHALL 12:9 och samtidigt /health var 0,2 s: hur lange svarar /health inte? Skriv BASLINJE.
Nyckelord: BASLINJE.

## VQ — rattning
Minsta andring: tungt arbete i trådpool (fastapi.concurrency.run_in_threadpool runt det synkrona, eller def i stallet for async def dar inga await finns). UploadFile lases (await) forst. Inga globala tillstand som blir otrygga i tradar — redovisa delade objekt (TokenManager, cache, DB-pool) och varfor de tal tradar; tal de inte: STOPP for den routen och redovisa.
Nyckelord: threadpool.

## VR — tester, avslut
Nytt tests/test_samtidighet_476.py: lokal server, en generering + /health parallellt: /health svarar under 1 s under hela genereringen; tva samtidiga genereringar ger bada 200 och samma zip-medlemmar som en ensam. Kor nya + test_frontend_kontrakt + test_etjanst + test_kundflode_falt + rivningens och slutbeskedets generate-testfiler (grep) + test_docs_storlek med lokal server (KUNDFLODE som i svit.sh): 0 failed, inga nya skipped. Visa baslinjens och rattningens /health-tider.
Commit med STATUS.md i SAMMA commit ('## Session 476 (2026-11-10) — Servern blockerar inte under generering' overst, 'Senast uppdaterad: 2026-11-10 (session 476)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 476 --bas <HEAD fran VP, alla 40 tecken> sist; rapporten aven till output/korningar/476/rapport.md. Skriv ordet granska.
Nyckelord: granska.
