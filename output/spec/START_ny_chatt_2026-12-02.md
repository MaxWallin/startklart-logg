StartKlart — startfil for ny chatt (skriven 2026-12-02 16:20 av Claude, dagchatten 2026-12-02; ersatter START_ny_chatt_2026-12-01.md)

DU AR
Som i START_ny_chatt_2026-11-16.md och 2026-11-25.md (roll, regler, PRIO = ordningen i backloggen). Spara tokens. Max vill bara ha STORA beslut. Testmandat (2026-11-27) galler. Inloggad kartlaggning: aldrig skicka in. PRODUKTBLAD- och DEPLOYPROMPT-regler i LAGE.md. ssh-jobb kraver DEPLOY_GODKAND + ordagranna kommandon + 'Deploy' i forsta raden.
NYTT: Regelexpert (CLAUDE.md 433) - spec som ror regler/kundtext/handlingar granskas av underagent (Agent, general-purpose, regelexpert-prompt) fore kon; fil output/granskning_regel/<NNN>.md. Hade fallit bort sedan 522, aterupptagen i 744/745.

NATTEN (2026-12-02)
- 737 Fas B diff + profilutkast, 738 rotorsak instabila (284/ag2), 739/740 backup OK. Inget att sla ihop.

MINA BESLUT 2026-12-02 (alla i beslutsloggen med 'Angras')
- MAX 1A: Fas B hogst upp. MAX 2 Godkanns: ordning 0184 -> 0380 -> 0183/0139/0187 -> 0191 -> 0114, deploy med Max efterat. MAX 3 Godkanns: forslag ko-server etapp 2 (output/spec/plan_ko_server_etapp2.md).
- 741/741b: 284 mockar varumarken, ag2 vantar pa eld-pilot-info (9487b52). ag2 foll anda igen i 746-sviten (gron vid omkorning).
- 742 0184+0380 (b1861ff), 743 0183/0139/0187 sokigo_medborgarservice (3d31e8a), 744 0191 Sigtuna Open ePlatform (ce7caf8), 745 0114 Upplands Vasby + bekraftelsemeningen bort i ALLA guider (35d528c), 746 pilotkontroll MATRIS 18 kommuner 11 PASS / 7 kand lucka (6b87438).
- Claudes beslut 0191: kontrollplan som egen fil (4_Kontrollplan.pdf) i Prestandadeklaration-faltet + text i Ovriga upplysningar.
- Macen ej nabar ca 08:38-11:06 UTC.

LAGE 2026-12-02 16:20
- PRODUKTION c56428e (deploy 730). main 6b87438. Ko tom. Nasta nummer 747, beteckning BMI.
- Fas B profiler klara men pilot=False -> inte valbara i produktionen och paketgenereringen ar oprovad for dem (API 422).
- Vantar Max: FRAGA 4 - deploy Fas B: A) deploy + de 7 valbara som pilot, B) deploy bara texter (bekraftelsemeningen bort i 0186/2580 m.fl.), C) vanta. Vid A: forst en session som satter pilot=True + kor pilotkontrollen pa riktigt (generering), sedan deployspec som 730 (env-rad med \$ som 701, (a)-(bg)+(bj) per kommun ur profilen).

PIPELINE (output/natt/backlog.md)
1. [Max] Fraga 4 Fas B deploy/valbarhet.
2. [Max + Claude] Ko-servern etapp 2 steg 1 (ssh-prompt for Godkanns; inloggningssatt beslutas).
3. [Max] Lidingo-firma pilot (Max ringde 12-02?).
4. [Claude] Mat fasadforhandsvisningens svarstid i produktion.
5. [Claude] ag2/iphone-instabila under last; pyproj PROJ_DATA-flaken.
6. [Claude] 0114 sektionsritning + gavelfasad (ritmotor, stor).
7. [Max] 290 i formularet: varningstext (avvaktar).

LARDOMAR 2026-12-02
- Kundtext far inte innehalla pastaenden utan stod i kartlaggningen (bekraftelsemejl) - regelgranskning fangar det.
- Utkast i output/kartlaggning_737/forslag_*.json innehaller pahittade 'citat' med URL - kopieras aldrig.
- Diagnostikskript (gen_guide.py) kan visa fel som inte finns i produktionen (744 inverterad arcname_map) - kontrollera produktionsvagen innan rattning.
- Ny ko-session nar en tidigare lamnat ostagade andringar: lagg en commit-session (741b) fore nasta, annars STOPP pa ren main.
