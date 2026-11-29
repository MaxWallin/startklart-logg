# 612 — Kontroll: vaderstreck pa fasadritningarna, LAHALL 12:9 (0160) med eldstad i sydost och genomforing i nordvast. Bara kontroll, ingen kodandring. Ingen deploy.

Dagsession 2026-11-23. Max: 'Testa att placera eldstaden pa syd-ostra sidan pa Lahall 12:9 och skorsten pa nordvastra och undersok om fasadritningarna visar ratt vaderstreck.' Lokal server med riktig Lantmateriklient (som 595b), INTE produktionen. Inga mejl. Inga kodandringar; fel redovisas och foreslas.

## AUD — Geometri och koordinater
1. Las hur placement och genomforing tolkas i /api/generate/eldstad och /api/eldstad/fasad_forhandsvisning (koordinatsystem, origo, axlar, enhet) och hur fasadernas vaderstreck raknas (funktion + fil:rad).
2. Hamta LAHALL 12:9:s huvudbyggnad (polygon i SWEREF 99 TM, norr = +N). Redovisa hornen, langsidornas riktning (azimut) och varje ytterväggs utatnormal (azimut i grader, 0 = norr) med vaderstreck i atta streck.
3. Valj placement = punkt inne i byggnaden 0,5 m fran vaggen narmast byggnadens sydostligaste horn, och genomforing = punkt inne i byggnaden 0,8 m fran nordvastligaste hornet. Redovisa bada i API-koordinater och i SWEREF. Avstand mellan dem i plan.

## AUE — Generera och kontrollera
1. Starta lokal server (bash scripts/server.sh start), POST /api/generate/eldstad 0160 LAHALL 12:9 med placement/genomforing ovan (ovriga falt som e2e (ab)). Spara zip i output/korningar/612/.
2. Rendera planritning och fasadritningens alla sidor 120 dpi till output/korningar/612/bilder/. Oppna VARJE bild med Read.
3. For varje fasad: rubrik ('FASAD MOT X'), vilken vagg den visar (jamfor med AUD 2), om eldstaden/rokkanalen syns pa ratt sida, var skorstenen ar ritad i forhallande till nock, nyckelplanens norrpil och markering. Planritning: norrpilens riktning mot polygonens nordriktning, eldstad i SO och genomforing i NV.
4. Upprepa 1-3 med omvant (eldstad NV, genomforing SO) som kontroll.
5. Tabell per fall: fasad / rubrik / forvantat vaderstreck (ur normalen) / ratt-fel / kommentar. Ett fel = forslag till rattning (fil:rad), ingen andring.
bash scripts/server.sh stop sist.

## AUF — Avslut
Rapport output/korningar/612/rapport.md med tabellerna, bildfilnamn, koordinater och forslag. Inga commits utom rapport/bilder om output/ ar git-ignorerat (kontrollera; committa inget i startklart/ eller tests/). Sist: HEAD main, git status, raden 'SAMLAT: OK' (kontroll gjord, oavsett om fel hittats) eller 'SAMLAT: STOPP' (kontrollen kunde inte goras).
