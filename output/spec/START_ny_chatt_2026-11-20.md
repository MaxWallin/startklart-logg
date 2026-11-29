StartKlart — startfil för ny chatt (skriven 2026-11-20 ca 21:20 av Claude, dagchatten 2026-11-20; ersätter START_ny_chatt_2026-11-19.md)

DU ÄR
Som i START_ny_chatt_2026-11-16.md (roll, regler, FÖRST I VARJE NY CHATT, LÄRDOMAR gäller oförändrat). Max 2026-11-15: spara tokens.

NATTEN (före dagchatten 2026-11-20)
- 569 KLAR (kodkartläggning 2380/2580/0163/0123/0186, inga commits). Redo att slå ihop: inget att slå ihop. 568 ersatt.
- natt/2026-11-19 (564, scripts/e2e_prod.py --befintlig-hojd): cherry-pick 570 gav konflikt -> STOPP, main orörd. Ligger i backlog prio 3 (manuell återinföring).

MINA BESLUT 2026-11-20 (alla i beslutsloggen med 'Ångras')
- Max 08:20: deploy 565j Godkänns -> PRODUKTION 573dfe9; kommunprofil-förslaget Godkänns; Luleå testfastighet ERSNÄS 18:22; varningstexter 2380/2580 med kommunens ordval Godkänns.
- 566/566b/566c: väderstreck var rätt med riktig polygon (felet var syntetisk testrektangel); A/B bort; 501q-testzon = nyckelplanens ruta (Max 12:35 Godkänns).
- 571: kommunprofiler steg 1 (startklart/data/kommuner/<kod>.json + startklart/kommuner/profil.py), baslinje identisk.
- Max 12:50: steg 2 Godkänns + deploy i dag Godkänns. Deploy 573 (566-566c + 571) -> PRODUKTION 832b109 (VPS docs ed078f4), svit 3994/0.
- 572 + 572b: Sollentuna 0163, Järfälla 0123, Lidingö 0186 in i piloten (8 kommuner), main 62ad37a, EJ deployat.
- Max 17:40 iPhone-test Täby: (1) '1,5 m över taktäckningen' = NVI fall 2 vid ~33°, varningen ska visa varför; (2) röd cirkel bort; (3) 'Innervägg' ut ur rutan; (4) luckans riktning BEHÅLLS; (5) genomföring i tak = förslag A: eget steg, eldstaden låst, dra genomföringen från eldstaden med avstånd+riktning live, 'Rakt ovanför'; (6) valt alternativ alltid synligt; (7) större Ja/Nej-knappar.
- 574 KLAR 3d72146 (cirkel bort i förhandsvisningen, 'Innervägg' utanför, planritning alltid PDF via auto_skala); 574b KLAR 314703b (rubrik med vald skala).

LÄGE 2026-11-20 21:20
- Produktion 832b109. main 314703b (+572, 572b, 574, 574b). Kön: tom. Deploy 575 skriven (prompt sha256 a0a4fd58...) UTAN DEPLOY_GODKAND/KOR. Nästa nummer 576, beteckning AOY.

OBESVARADE FRÅGOR TILL MAX
- Deploy 575 (572, 572b, 574, 574b: 8 pilotkommuner + planritningsrättningar): Godkänns? Sedan DEPLOY_GODKAND ('sha256: <ko/575/prompt.md>\ntid: <UTC>') + KOR i separat commit.
- Lidingö 'Produktinformation': vilken handling hör dit?
- Geotorget-scope för Östersund/Luleå (dl1 hela landet) — inte verifierat.

PIPELINE (öppet, prio)
1. [Max] Deploy 575 Godkänns -> [Claude] DEPLOY_GODKAND + KOR, granska.
2. [Claude, Max ser] Genomföring i tak: nytt steg enligt förslag A (+ punkt 6, 7). Spec + Playwright-tester.
3. [Claude] Fasadvarningen visar NVI-fall, lutning, avstånd (punkt 1).
4. [Claude] Kommunprofiler steg 3-4: Östersund 2380 (varning 'lägst upp till nock'), Luleå 2580 (Open ePlatform, ERSNÄS 18:22, varning 'bör', skala 1:100).
5. [Claude natt prio 3] 564 --befintlig-hojd manuellt på main; svit.sh PID-lås; DoP-parser.
6. [Max] Output-volym i docker-compose (återkommande AVVIKELSE); Stockholm-kartläggning; Mina ombud.

LÄRDOMAR 2026-11-20
- Bryggan: commit av SAMMA stagedPath en andra gång skriver den GAMLA uppladdningen. Ny katalog under /mnt/user-data/outputs/ för varje commit; kontrollera med stage efteråt.
- Spärrhooken släpper assert-ändringar bara när 'Tillåtna teständringar:' är kort (1-3 filer, mellanslag). Lång lista (23 filer) blockerade asserts.
- Kön sätter ibland AVBRUTEN ('processen finns inte') efter klar rapport — deploy-specar ska acceptera 'KLAR eller AVBRUTEN med SAMLAT: OK'.
- Ändras ett deployjobb efter Max godkännande (ny sha) krävs nytt Godkänns.
- pilotklart._kalla_api mockar Lantmäteridata -> tomma ritningar; riktiga bilder kräver /api/generate/eldstad mot lokal server.
- Varje deploy byter långsida efter skorstenens läge (Lahäll F-01 VÄSTER i prod, ÖSTER i 566-bilden) — båda rätt.
