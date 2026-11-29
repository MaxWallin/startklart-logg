# Session 488 — Skydd + verktyg: robots.txt (Disallow: /), CORS bara https://startklart.ai, sviten fas B kor test_samtidighet_476 seriellt. Dagtid pa main. Ingen deploy. Underlag: output/skydd_479/resultat.md (OBS: CORS-domanen ar https://startklart.ai, inte .se), backlog 'Hemlighalla sajten' rad 1-2 (Claude), 482 Forslag 1 (476 parallellt gor test_skorsten_nock_475 instabil).

Las om den har filen efter varje kontextsammanfattning. Rapportera under XE, XF, XG, exakt de och inga andra.

## Regler
- Som output/spec/480_innervagg_genom_yttervagg.md ## Regler (las den). Montorsflodet (KUNDFLODE=0) och kundflodet oforandrade i ovrigt. Inga befintliga tester andras, tas bort eller skippas. data/, data/regler, docs/regler, .claude/ rors inte.
- HELA SVITEN KORS INTE. Bara berorda testfiler + test_docs_storlek, och i XG svit.sh med SVIT_FILER begransad till fas B-listan.
- Tillatna testandringar: inga befintliga. Nya testfiler: tests/test_robots_cors_488.py.

## XE — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (211d60d eller senare, alla 40 tecken). Visa var CORS satts (grep CORSMiddleware, allow_origins, Access-Control) och om /robots.txt finns (route eller static). Visa hur scripts/svit.sh kor fas B (xdist) och listan scripts/svit_kundflode.txt. Skriv BASLINJE.
Nyckelord: BASLINJE.

## XF — robots.txt och CORS
1. GET /robots.txt svarar 200, text/plain, exakt 'User-agent: *\nDisallow: /\n'. Pilotsparren/pilotkoden far inte blockera /robots.txt.
2. CORS: allow_origins = ['https://startklart.ai', 'https://www.startklart.ai'] (las ur env CORS_ORIGINS om den finns, annars dessa). Inga wildcards. Lokalt (scripts/server.sh, tester) fungerar som forr: samma origin behover ingen CORS; om nagot test eller e2e anvander annan origin: redovisa och lagg till http://localhost:<port> bara i lokalt lage via env, inte i produktionens standard.
3. Ny test tests/test_robots_cors_488.py (TestClient): robots.txt innehall + content-type; preflight OPTIONS med Origin https://startklart.ai ger Access-Control-Allow-Origin https://startklart.ai; Origin https://evil.example ger ingen Access-Control-Allow-Origin; ingen '*'.
4. Kor test_robots_cors_488, test_frontend_kontrakt, test_dockerbild_422, test_docs_storlek och varje befintlig testfil som traffas av grep efter 'cors', 'CORS', 'robots', 'Access-Control' i tests/.
Nyckelord: robots.

## XG — fas B seriellt, avslut
1. scripts/svit.sh: i fas B kors test_samtidighet_476 for sig utan xdist (-p no:xdist eller -n 0) efter ovriga fas B-filer; resultatet summeras in i fas B och SVIT RESULTAT som forr. Inga tester andras.
2. Prov: SVIT_FILER=<filerna i scripts/svit_kundflode.txt> bash scripts/svit.sh 488 (nohup + disown + sleep i forgrunden) tva ganger i rad: krav 0 failed, 0 errors bada gangerna. Visa slutraderna.
3. Commit med STATUS.md i SAMMA commit ('## Session 488 (2026-11-11) — robots.txt, CORS, fas B seriell' overst, 'Senast uppdaterad: 2026-11-11 (session 488)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 488 --bas <HEAD fran XE, alla 40 tecken> sist; rapporten aven till output/korningar/488/rapport.md. Skriv ordet granska.
Nyckelord: granska.
