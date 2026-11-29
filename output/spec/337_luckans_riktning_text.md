# Session 337 — Rattning: texten 'Luckan pekar ...' i steg 3 visar norr/soder omkastat. Dagtid pa main. Ingen deploy.

Claude granskade output/e2e_prod_335/extra/iphone_zoom_invid.png 2026-10-30 18:20: eldstaden star mot en yttervagg i nordvast med luckan (triangeln) mot sydost, men texten sager 'Luckan pekar norr'. Orsak (kodlasning): static/js/eldstad.js _eldRiktNamn(rg) anvander listan ['öster','söder','väster','norr'] som om y-axeln pekade nedat, men lokala koordinater har y uppat (eldToCanvas: eldBH - ym), sa 90 grader = norr. rg ar baksidans riktning; luckan = rg + 180. For rg = 90 (baksida mot norr) ska texten bli 'Luckan pekar söder'.

Las om den har filen efter varje kontextsammanfattning. Rapportera under CA, CB, exakt de och inga andra.

## Regler
Las CLAUDE.md och STATUS.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i JS med unicode-escapes, enkla citattecken. Inget befintligt test andras, tas bort eller skippas; laser ett befintligt test fast den felaktiga texten: STOPP efter CA, lista testet och raden. HELA SVITEN KORS INTE. Anvand aldrig ScheduleWakeup eller Monitor. Dod aldrig processer utanfor Playwrights egen Chromium. Ingen deploy, inga mejl, inga kommandon mot servern. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## CA — rattning
git switch main, git pull --ff-only, HEAD = origin/main (visa). Krav output/ko/336/KLAR (annars STOPP, bara CB). Baslinje enligt CLAUDE.md. Grep alla tester efter 'Luckan pekar' och _eldRiktNamn och visa raderna. Ratta _eldRiktNamn sa att luckans riktning (rg + 180) i lokala koordinater med y uppat ger ratt vaderstreck; anvand atta vaderstreck (norr, nordost, öster, sydost, söder, sydväst, väster, nordväst) med 45-graderssektorer. Kontrollera ocksa om planritningens PDF (startklart/generators/planritning_inomhus.py) eller fasadritningen anvander samma omvandling och lista det (andra inte utan att det ar samma fel; ar det samma fel: ratta och testa). Nytt test tests/test_luckans_riktning_337.py (Playwright, lokal server): for rg = 0, 45, 90, 135, 180, 225, 270, 315 ger texten luckan at motsatt hall (rg 90 -> 'Luckan pekar söder', rg 0 -> 'väster', rg 135 -> 'sydost'); plus ett fall med auto-riktning invid norra vaggen i en 10 x 14 m-byggnad -> 'söder'. Berorda tester: test_luckans_riktning_337.py, test_placering_zoner_ui_319.py, test_rattning_320.py, test_iphone_steg3_329.py, test_mobilzoom_331.py, test_ingen_fraga_vid_yttervagg_ui_332.py, test_frontend_kontrakt.py, test_docs_storlek.py -q -rs. Mal 0 failed, 0 skipped. Skriv BASLINJE.
Nyckelord: BASLINJE.

## CB — avslut
STATUS.md: '## Session 337 (2026-10-30) — Luckans riktning i steg 3' overst, 'Senast uppdaterad: 2026-10-30 (session 337)', under 20000 byte. Commit 'fix(session337): luckans riktning norr/soder' + push main. spegla_docs.py. Servern stoppad. granska.py --session 337 --bas <HEAD vid start> sist; rapporten aven till output/korningar/337/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
