StartKlart — startfil for ny chatt (skriven 2026-12-01 19:55 av Claude, dagchatten 2026-12-01; ersatter START_ny_chatt_2026-11-30.md)

DU AR
Som i START_ny_chatt_2026-11-16.md och 2026-11-25.md (roll, regler, PRIO = ordningen i backloggen). Spara tokens. Max vill bara ha STORA beslut. Testmandat (2026-11-27) galler. Inloggad kartlaggning: aldrig skicka in. PRODUKTBLAD- och DEPLOYPROMPT-regler i LAGE.md. ssh-jobb (aven mot ko-servern) kraver DEPLOY_GODKAND (Max Godkanns) + alla kommandon ordagrant i prompten + 'Deploy' i forsta raden.

NATTEN (2026-12-01)
- 721 (720c-felen instabila), 722->725 skordarens pass2-precision (e07793a), 723/724 backup OK. Ihopslaget i 728 (merge 91ecfd6).

MINA BESLUT 2026-12-01 (alla i beslutsloggen med 'Angras')
- MAX 1A: dagens prio deploy + ihopslagning + server. Deploy 726 STOPP (mitt specfel: SAMLAT-krav for 721) -> 726b PRODUKTION 422daa2 (produktbladsregeln). 727 efterkontroll OK. 728 ihopslagning natt.
- 729/729b: kundguiden en sida - men kompaktpasset kortade e-tjanstens faltnamn (DoP, 'Vikt *'). MAX 3A: 729c exakta faltnamn (c56428e). MAX 4 Godkanns: deploy 730 PRODUKTION c56428e (en sida alla 10, exakta faltnamn), (bj) alla 10 OK.
- 729b hangde (vantade pa 'SVIT RESULTAT' i .fasA) -> OMSTART-fil (output/ko/OMSTART) stoppade den.
- Ko-servern: 731 (444/507 = saknade gitignorerade filer pa servern), 732 (MAX Godkanns; 4729/1), 734 (test 463 mockar renderingen - riktig rendering 1,3 s Mac, >5 s server; 2df5d6c), 736 (MAX Godkanns) SVIT GRON PA SERVERN 4735/0/25 pa 15 min (Mac ca 27 min). ETAPP 1 KLAR.
- 733 pilotkontroll + Lidingo; 735 pilotkontrollen laser etjanst_svar -> 11/11 (74a04cd).
- MAX 5: Lidingo stangd - utanpaliggande skorsten ar sparrad i formularet for alla kommuner; invandig = anmalan. MAX 6: pilot Taby/Norrtalje redan igang (enstaka anmalningar). Max ringer en Lidingo-firma 2026-12-02 (Lidingo klart for test; bara invandig/befintlig rokkanal; agaren lamnar in som Privatperson).
- Macen ej nabar 09:50-10:50 och 15:37-16:15 (Max startade om).

LAGE 2026-12-01 19:55
- PRODUKTION c56428e (deploy 730). main 74a04cd. Ko tom. Nasta nummer 737, beteckning BLI.

PIPELINE (output/natt/backlog.md)
1. [Max + Claude] Ko-servern etapp 2 (plan_ko_server.md): Claude Code pa servern (Max /login en gang), bevakaren som systemd, hur chatten lagger jobb (spegling via Macen nu, privat GitHub-repo senare - Max beslutar skrivratt). Forslag skrivs, Max Godkanns.
2. [Max] Lidingo-firma som pilot (ringer 12-02).
3. [Max + Claude] Inloggad kartlaggning fas B (0191, 0139, 0184, 0183, 0114, 0187, 0380) kvall med BankID; Are (2321) e-tjanst inloggat.
4. [Claude] Mat fasadforhandsvisningens svarstid i produktion (testet mockar nu).
5. [Claude natt] Instabila: test_ordning_steg3_284 (parallellism), test_ag2_pilotrutan; svit.sh STOPP-grans skipped>10 for lag (21 legitima).
6. [Claude] 0162 noten: skriv ut 'prestandadeklaration' i stallet for DoP; servern avvisar rokkanal=utanpaliggande.
7. [Max] 290 i formularet: varningstext (avvaktar).

LARDOMAR 2026-12-01
- Svit-vantan: grep pa '^SVIT RESULTAT' i huvudloggen /tmp/svit_NNN.log, aldrig .fasA, aldrig TaskOutput/run_in_background (729b hangde; vakten fangar inte TaskOutput-slingor). Hangd session: lagg tom fil output/ko/OMSTART.
- Deployspecens SAMLAT-krav bara for sessioner som committar kod (726).
- Strangkrav i (bj) maste vara per kommun ur profilen, inte generiska (730).
- Kompaktlaget far aldrig korta e-tjanstens faltnamn eller svar (729b -> 729c, test_kundguide_faltnamn_729c laser det).
- Omkorning av instabila tester med SVIT_FILER=<fil> bash scripts/svit.sh NNN (server + Playwright finns); seriell pytest ger bara 'skipped'.
- Testindata for sidantal ska vara samma for alla kommuner (729 andrade mock per kommun).
