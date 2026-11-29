# Session 358 — Rattning av fyra tester som foljer det gamla steg 1 (sok -> steg 2 direkt) efter 354 (sok -> karta -> byggnad + typ + vaningar -> 'Nästa'). Bara tester, ingen kod. Dagtid pa main. Ingen deploy.

Deploy 357 STOPP i sviten: 4 failed, 2975 passed, 5 skipped (kanda). Fallna, aven vid omkorning: tests/test_nummerfalt_347.py test_sok_lahall_12_9_hittar_fastighet och test_sok_menja_6_hittar_fastighet; tests/test_frontend_klick.py test_max_handlingar_tom_localstorage och test_handlingar_med_prefilled_localstorage. Alla vantar pa #eldp2 direkt efter klick pa #eld-btn-sok — i nya flodet (354, Max beslut 2026-11-01, teständringar Godkanns) stannar kunden i steg 1 med kartan. 354 korde inte dessa filer.

Las om den har filen efter varje kontextsammanfattning. Rapportera under EU, EV, EW, exakt de och inga andra.

## Regler
Las CLAUDE.md och STATUS.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. INGEN fil utanfor tests/ andras (utom STATUS.md/docs/status_arkiv.md). Tillatna testandringar: tests/test_nummerfalt_347.py, tests/test_frontend_klick.py — bara sa att testerna foljer nya steg 1 med samma avsikt (efter sok: vanta pa #eld-steg1-efter-sok, valj byggnad via kartans egen valfunktion som scripts/e2e_prod.py gor, valj typ och vaningar om de inte ar forvalda, klicka #eld-steg1-nasta, vanta pa #eldp2). Inga borttagna kontroller, inga nya skip, ingen andrad forvantan om fastighet/handlingar. Hela sviten kors INTE. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## EU — sok efter fler
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. grep -rn "eld-btn-sok\|eldSok(" tests/ (visa alla traffar). For varje testfil: vantar den pa #eldp2/eldp2.active (eller steg 2-falt) direkt efter soket utan att ga via #eld-steg1-nasta? Lista dem. Finns andra filer an de tva tillatna som gor det: STOPP efter EU (ingen andring), lista filerna med rad, och ga till EW.
Skriv SOK.
Nyckelord: SOK.

## EV — rattning
Andra de fyra testerna enligt Regler (en gemensam hjalpfunktion i varje fil ar ok). Kor med lokal server, -q -rs: tests/test_nummerfalt_347.py, tests/test_frontend_klick.py, tests/test_karta_steg1_354.py, tests/test_steg1_353.py, tests/test_frontend_kontrakt.py, tests/test_docs_storlek.py — alla filer som EU listade (aven de som redan passerar) en gang till. Mal 0 failed, 0 nya skip. Visa testdiffen (git diff tests/).
Skriv RATTAT.
Nyckelord: RATTAT.

## EW — avslut
STATUS.md: '## Session 358 (2026-11-01) — Fyra tester följer nya steg 1' overst, 'Senast uppdaterad: 2026-11-01 (session 358)', under 20000 byte. Commit 'test(session358): fyra tester foljer nya steg 1' + push main. spegla_docs.py. Servern stoppad. granska.py --session 358 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/358/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
