StartKlart — startfil for ny chatt (skriven 2026-11-24 ca 21:15 av Claude, dagchatten 2026-11-24; ersatter START_ny_chatt_2026-11-23.md)

DU AR
Som i START_ny_chatt_2026-11-16.md (roll, regler, LARDOMAR galler). Spara tokens. Attefallshus utanfor scope. NYTT 2026-11-24: Max vill bara ha STORA beslut (deploy, pengar, juridik, inloggning, nya kommuner) - resten tar Claude och loggar. Max jobbar mest i mobilen; mal 3 man = manga kommuner.

NATTEN (2026-11-24)
- 620 grundprofil + niva, 621/621b skordare-verktyg (kalibrering 2/11) - ihopslaget i 622, i produktion via 625.

MINA BESLUT 2026-11-24 (alla i beslutsloggen med 'Angras')
- Max: prio 1 Luleå/Åre-rattningar -> 623 -> deploy 625 Godkanns -> PRODUKTION fb207d8.
- Max: Lidingö mattskisser = produktblad + migration 006 Godkanns INTE (vanta). Utkasten Östersund/Åre skickar Max sjalv.
- Max: las-bara serverloggar Godkanns (gjordes i 625 AWT fore bygget; 624 AVVISAD - ssh bara i deploysession, kom inte runt sparren).
- Max: plan v2 Godkanns (output/spec/plan_skydd_moln_arbetssatt.md, aven i claude.ai-projektet): steg 0 backup (Macen gammal, INGEN backup) -> 1 tekniskt kopieringsskydd (inget avtal) -> 2 StartKlart OS v2 live-sida (byggstenar, pipeline, kommuner per niva, anvandning) -> 3 backlogstadning (Max godkanner listan) -> 4 GitHub-nav (CI, deploy-knapp, testserver <= 500 kr/man) -> 5 ko i molnet. Plan 290 gar parallellt.
- Max: GitHub-inloggning for chatten Godkanns (ej gjord an).

LAGE 2026-11-24 21:15
- Produktion fb207d8, VPS/main d9baa85. 626 (steg 0 backup-kartlaggning, las-bara) KOR. Nasta nummer 627, beteckning AWZ.
- Anvandning: accessloggen ser bara en inre nginx-IP - testare kan inte skiljas; inga tecken pa kopiering men ingen bevisning heller.

OBESVARADE FRAGOR TILL MAX
- Inga just nu. Nasta stora: testserver (kostnad), GitHub-inloggning (klick), deploy av steg 1-skydd.

PIPELINE (oppet, prio)
1. [Claude] 626 granska -> steg 0: privat backup-repo + nattlig push + Secrets (Max klick).
2. [Claude] Plan 290 steg 2: skillnadsprofiler 11 + datadrivna tester; skordare 3b (9/11).
3. [Claude] Steg 1 skydd: kommunkrav-API bara for vald kommun + tak, X-Forwarded-For/pilotkod-logg, logik fran eldstad.js till servern, kod-id i PDF.
4. [Claude] Steg 2 live-sida (Dashboard) + steg 3 backlogforslag till Max (backlog ~274 'oppna', halften egentligen klara).
5. [Claude natt] fastighetsnamn ur LM aven i rivning/fullmakt; teckenforklaring; planskiss-markering.

LARDOMAR 2026-11-24
- Macen kan sova/vara onabar i timmar: sessioner AVBRUTNA av omstart kan anda vara klara - las claude.jsonl innan omkorning (622).
- Sessioner andrar ibland filer utanfor listan nar andringen kraver det (623: byggr + fixture) - granska git diff per fil.
- Bevakaren slapper ssh bara i deploysessioner (forsta raden 'Deploy'); omskrivning for att komma runt nekas - gor las-bara serverlasning i en godkand deploy fore bygget.
- Loggarna forsvinner vid ombyggnad: las dem FORE docker compose up --build.
