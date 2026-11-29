# Session 342 — Varfor gav hela sviten i deploy 340 200 skipped? Rattning av scripts/svit.sh. Dagtid pa main. Ingen deploy.

Bakgrund: deploy 340 (2026-10-30 21:45) korde bash scripts/svit.sh 340 och fick '2710 passed, 200 skipped in 188.77s'. Deploy 338 samma kvall fick ca 2893 passed, 5 skipped, ca 14 min. UI-testerna (Playwright mot lokal server) kordes troligen inte. Deployspecen stoppade inte. Mal: hitta orsaken, gora svit.sh sakert (lokal server + stopp vid for manga skipped), utan att kora hela sviten (hela sviten slar ut Chrome pa Macen tills omstart).

Las om den har filen efter varje kontextsammanfattning. Rapportera under CR, CS, CT, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md och docs/ref/ko.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. Inget befintligt test andras, tas bort eller skippas. HELA SVITEN KORS INTE (inte heller pytest tests/ utan filurval). Anvand aldrig ScheduleWakeup eller Monitor; anvand aldrig run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Ingen deploy, inga mejl, inga kommandon mot servern startklart.ai, mot Neon bara SELECT. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## CR — utredning
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Las /tmp/svit_340.log och /tmp/svit_338.log om de finns (ls -la /tmp/svit_*.log; visa sista 30 raderna av varje). Kor INTE sviten for att fa skip-orsaker. I stallet: lista vilka testfiler som skippar utan lokal server (grep efter pytest.skip / skipif / pytest.importorskip / 'server' / 'localhost' / 'BASE_URL' i tests/), och kor EN sadan fil med -rs utan server och sedan med server (bash scripts/server.sh start), sa att skip-orsaken visas ordagrant. Jamfor med k.log/claude.jsonl i output/korningar/338/ och 340/: startade 338 lokal server fore svit.sh och 340 inte? Skriv orsaken i en mening med belagg (fil:rad eller loggrad). Skriv UTREDNING.
Nyckelord: UTREDNING.

## CS — rattning av svit.sh
Andra scripts/svit.sh sa att: (1) den kontrollerar att lokal server svarar (samma kontroll som testerna anvander) och annars startar den med bash scripts/server.sh start och vantar hogst 60 s; svarar den inte: skriv 'SVIT STOPP: lokal server' i loggen och avsluta med kod 2 utan att kora pytest; (2) pytest kors med -rs; (3) nar pytest ar klar skrivs en sista rad 'SVIT RESULTAT: passed=N failed=N skipped=N' och, om skipped > 10 eller failed > 0, raden 'SVIT STOPP: skipped=N failed=N' (nohup + disown behalls, loggen /tmp/svit_<NNN>.log behalls). Ingen andring av testerna. Uppdatera docs/ref/ko.md med tre rader om detta (deployspecen ska STOPPA vid raden 'SVIT STOPP'). Prov utan hel svit: gor en tillfallig kopia av logiken med en miljovariabel SVIT_FILER (standard tests/) och kor svit.sh 342prov med SVIT_FILER satt till tva Playwright-filer (t.ex. tests/test_faltordning_341.py tests/test_luckans_riktning_337.py) dels med server stoppad fore start (ska starta servern sjalv, 0 skipped), dels med en skip-fil ensam for att se att SVIT RESULTAT-raden blir ratt. Visa loggarna. Berorda tester: test_docs_storlek.py -q -rs. Servern stoppad efterat. Skriv SVIT.
Nyckelord: SVIT.

## CT — avslut
STATUS.md: '## Session 342 (2026-10-31) — Sviten: 200 skipped i 340, svit.sh startar lokal server och stoppar' overst, 'Senast uppdaterad: 2026-10-31 (session 342)', under 20000 byte. Commit 'fix(session342): svit.sh lokal server och stopp vid skipped' + push main. spegla_docs.py. Servern stoppad. granska.py --session 342 --bas <HEAD vid start> sist; rapporten aven till output/korningar/342/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
